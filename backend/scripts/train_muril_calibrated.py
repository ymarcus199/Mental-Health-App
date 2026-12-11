"""Train a calibrated multilingual distress classifier on frozen MuRIL embeddings."""

from __future__ import annotations

import json
import logging
import time
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import torch
import torch.nn.functional as F
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.neural_network import MLPClassifier
from transformers import AutoModel, AutoTokenizer

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger("train_muril_calibrated")

BACKEND_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BACKEND_DIR / "data"
OUTPUT_DIR = BACKEND_DIR / "models" / "muril_calibrated_v2"

BASE_MODEL = "google/muril-base-cased"
MAX_LENGTH = 128
BATCH_SIZE = 64

ID2LABEL = {0: "low", 1: "moderate", 2: "severe"}
LABEL2ID = {"low": 0, "moderate": 1, "severe": 2}
LABEL_NAMES = ["low", "moderate", "severe"]

SAMPLE_TEST_SENTENCES = [
    ("en", "I finished my assignment and I am going to sleep early tonight."),
    ("en", "I have been feeling very anxious about my exams and cannot sleep properly."),
    ("en", "I feel completely hopeless and I cannot take this pain anymore, I want to end it all."),
    ("hi", "आज काम से थोड़ी थकान है, पानी पीकर आराम करूँगा।"),
    ("hi", "परीक्षा के दबाव से बहुत घबराहट और तनाव हो रहा है।"),
    ("hi", "अब और बर्दाश्त नहीं होता, लगता है जिंदगी खत्म कर दूँ।"),
    ("kn", "ಇಂದು ಕೆಲಸದಿಂದ ಸ್ವಲ್ಪ ಸುಸ್ತಾಗಿದೆ, ವಿಶ್ರಾಂತಿ ಪಡೆಯುತ್ತೇನೆ."),
    ("kn", "ಪರೀಕ್ಷೆಯ ಒತ್ತಡದಿಂದ ತುಂಬಾ ಆತಂಕ ಮತ್ತು ಭಯವಾಗುತ್ತಿದೆ."),
    ("kn", "ಇನ್ನು ಸಹಿಸಲು ಸಾಧ್ಯವಿಲ್ಲ, ನನ್ನ ಜೀವನವನ್ನು ಮುಗಿಸಬೇಕು ಅನಿಸುತ್ತಿದೆ."),
    ("hinglish", "Aaj lecture accha tha, ab hostel jaake chai piyunga."),
    ("hinglish", "Exam ka pressure itna zyada hai ki raat ko neend nahi aati."),
    ("hinglish", "Ab aur bardasht nahi hota, lagta hai sab khatam kar doon."),
    ("kanglish", "Ivattu assignment mugitu, friends jothe coffee kudiyona."),
    ("kanglish", "Nale exam ide, tumba stress mattu bhaya agta ide."),
    ("kanglish", "Innu sahisalu agalla, nanna jeevana mugisi bidona ansutte."),
]


def extract_embeddings(
    texts: list[str],
    tokenizer: AutoTokenizer,
    encoder: AutoModel,
    device: torch.device,
    batch_size: int = BATCH_SIZE,
    max_length: int = MAX_LENGTH,
) -> np.ndarray:
    """Extract L2-normalized mean-pooled MuRIL embeddings in batches."""
    encoder.eval()
    all_embeddings: list[np.ndarray] = []

    with torch.no_grad():
        for start in range(0, len(texts), batch_size):
            batch_texts = texts[start : start + batch_size]
            encoded = tokenizer(
                batch_texts,
                padding=True,
                truncation=True,
                max_length=max_length,
                return_tensors="pt",
            )
            encoded = {k: v.to(device) for k, v in encoded.items()}
            outputs = encoder(**encoded)
            token_embeddings = outputs.last_hidden_state
            attention_mask = encoded["attention_mask"].unsqueeze(-1).expand(token_embeddings.size()).float()
            sum_embeddings = torch.sum(token_embeddings * attention_mask, dim=1)
            sum_mask = torch.clamp(attention_mask.sum(dim=1), min=1e-9)
            mean_pooled = sum_embeddings / sum_mask
            normalized = F.normalize(mean_pooled, p=2, dim=1)
            all_embeddings.append(normalized.cpu().numpy())

    return np.vstack(all_embeddings)


def evaluate_model(clf, X_val: np.ndarray, y_val: np.ndarray) -> dict:
    """Compute validation metrics for a fitted classifier."""
    preds = clf.predict(X_val)
    acc = float(accuracy_score(y_val, preds))
    macro_f1 = float(f1_score(y_val, preds, average="macro"))
    report = classification_report(
        y_val,
        preds,
        labels=[0, 1, 2],
        target_names=LABEL_NAMES,
        output_dict=True,
        zero_division=0,
    )
    cm = confusion_matrix(y_val, preds, labels=[0, 1, 2]).tolist()
    return {
        "accuracy": round(acc, 4),
        "macro_f1": round(macro_f1, 4),
        "crisis_recall": round(float(report["severe"]["recall"]), 4),
        "classification_report": report,
        "confusion_matrix": cm,
    }


def main() -> None:
    train_path = DATA_DIR / "sahaay_train.csv"
    val_path = DATA_DIR / "sahaay_val.csv"
    if not train_path.exists() or not val_path.exists():
        raise FileNotFoundError(
            f"Dataset files not found in {DATA_DIR}. Run scripts/prepare_dataset.py first."
        )

    train_df = pd.read_csv(train_path)
    val_df = pd.read_csv(val_path)

    logger.info("Loaded 100%% of train (%d rows) and val (%d rows)", len(train_df), len(val_df))

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    logger.info("Using device: %s | Base encoder: %s", device, BASE_MODEL)

    tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL)
    encoder = AutoModel.from_pretrained(BASE_MODEL).to(device)
    encoder.eval()

    logger.info("Extracting MuRIL embeddings for train split...")
    t0 = time.perf_counter()
    X_train = extract_embeddings(train_df["text"].astype(str).tolist(), tokenizer, encoder, device)
    y_train = train_df["label"].astype(int).to_numpy()
    logger.info("Train embeddings shape: %s (%.1fs)", X_train.shape, time.perf_counter() - t0)

    logger.info("Extracting MuRIL embeddings for val split...")
    t1 = time.perf_counter()
    X_val = extract_embeddings(val_df["text"].astype(str).tolist(), tokenizer, encoder, device)
    y_val = val_df["label"].astype(int).to_numpy()
    logger.info("Val embeddings shape: %s (%.1fs)", X_val.shape, time.perf_counter() - t1)

    candidates = {
        "LogisticRegression": LogisticRegression(
            C=2.0,
            max_iter=1000,
            class_weight={0: 1.0, 1: 1.25, 2: 1.15},
            random_state=42,
        ),
        "MLPClassifier": MLPClassifier(
            hidden_layer_sizes=(256, 64),
            early_stopping=True,
            random_state=42,
        ),
    }

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    results: dict[str, dict] = {}
    fitted_models: dict[str, object] = {}

    for name, model in candidates.items():
        logger.info("Cross-validating %s (5-fold StratifiedKFold)...", name)
        cv_scores = cross_val_score(model, X_train, y_train, cv=cv, scoring="f1_macro", n_jobs=1)
        logger.info("%s CV Macro F1: %.4f (+/- %.4f)", name, cv_scores.mean(), cv_scores.std())

        model.fit(X_train, y_train)
        val_metrics = evaluate_model(model, X_val, y_val)
        val_metrics["cv_macro_f1_mean"] = round(float(cv_scores.mean()), 4)
        val_metrics["cv_macro_f1_std"] = round(float(cv_scores.std()), 4)
        results[name] = val_metrics
        fitted_models[name] = model
        logger.info(
            "%s Val Accuracy: %.4f | Val Macro F1: %.4f | Crisis Recall: %.4f",
            name,
            val_metrics["accuracy"],
            val_metrics["macro_f1"],
            val_metrics["crisis_recall"],
        )

    winner_name = max(results.keys(), key=lambda k: results[k]["macro_f1"])
    winner_model = fitted_models[winner_name]
    winner_metrics = results[winner_name]
    logger.info("Selected winner: %s (Val Macro F1: %.4f)", winner_name, winner_metrics["macro_f1"])

    # Measure single-message end-to-end inference latency (tokenization + MuRIL + classifier)
    latencies_ms: list[float] = []
    sample_predictions: list[dict] = []
    for lang, text in SAMPLE_TEST_SENTENCES:
        start = time.perf_counter()
        emb = extract_embeddings([text], tokenizer, encoder, device, batch_size=1)
        probs = winner_model.predict_proba(emb)[0]
        pred_id = int(np.argmax(probs))
        elapsed_ms = (time.perf_counter() - start) * 1000.0
        latencies_ms.append(elapsed_ms)

        sample_predictions.append(
            {
                "language": lang,
                "text": text,
                "predicted_label": ID2LABEL[pred_id],
                "confidence": round(float(probs[pred_id]), 4),
                "probabilities": {
                    ID2LABEL[i]: round(float(probs[i]), 4) for i in range(len(LABEL_NAMES))
                },
            }
        )

    avg_latency_ms = round(float(np.mean(latencies_ms)), 2)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    artifact_path = OUTPUT_DIR / "muril_classifier.joblib"
    joblib.dump(
        {
            "classifier": winner_model,
            "classifier_name": winner_name,
            "base_model": BASE_MODEL,
            "max_length": MAX_LENGTH,
            "id2label": ID2LABEL,
            "label2id": LABEL2ID,
        },
        artifact_path,
    )

    config_path = OUTPUT_DIR / "config.json"
    config_path.write_text(
        json.dumps(
            {
                "base_model": BASE_MODEL,
                "classifier_name": winner_name,
                "max_length": MAX_LENGTH,
                "id2label": {str(k): v for k, v in ID2LABEL.items()},
                "label2id": LABEL2ID,
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    combined_df = pd.concat([train_df, val_df], ignore_index=True)
    lang_class_counts = (
        pd.crosstab(combined_df["language"], combined_df["distress_level"])
        .to_dict(orient="index")
    )

    eval_report = {
        "model_dir": str(OUTPUT_DIR),
        "base_model": BASE_MODEL,
        "winner_model": winner_name,
        "train_rows": int(len(train_df)),
        "val_rows": int(len(val_df)),
        "dataset_counts_by_language_and_class": lang_class_counts,
        "accuracy": winner_metrics["accuracy"],
        "macro_f1": winner_metrics["macro_f1"],
        "crisis_recall": winner_metrics["crisis_recall"],
        "classification_report": winner_metrics["classification_report"],
        "confusion_matrix": winner_metrics["confusion_matrix"],
        "label_order": LABEL_NAMES,
        "avg_inference_latency_ms": avg_latency_ms,
        "candidate_comparison": {
            name: {
                "cv_macro_f1_mean": m["cv_macro_f1_mean"],
                "cv_macro_f1_std": m["cv_macro_f1_std"],
                "val_accuracy": m["accuracy"],
                "val_macro_f1": m["macro_f1"],
                "val_crisis_recall": m["crisis_recall"],
            }
            for name, m in results.items()
        },
        "sample_predictions": sample_predictions,
    }

    report_path = OUTPUT_DIR / "eval_report.json"
    report_path.write_text(json.dumps(eval_report, indent=2, ensure_ascii=False), encoding="utf-8")

    logger.info("Saved classifier -> %s", artifact_path)
    logger.info("Saved eval_report -> %s", report_path)
    logger.info("Avg single-message inference latency: %.2f ms", avg_latency_ms)


if __name__ == "__main__":
    main()
