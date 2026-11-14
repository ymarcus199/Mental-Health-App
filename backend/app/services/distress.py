"""Distress classification service: IndicBERT / ML model with robust rule-based fallback."""

from __future__ import annotations

import logging
import os
import re
from pathlib import Path
from typing import Any

from app.services.language import normalize_text

logger = logging.getLogger(__name__)

_MODEL_PATH = (
    Path(__file__).resolve().parent.parent.parent / "ml" / "models" / "distress_model.joblib"
)
_trained_model: Any | None = None
_model_checked: bool = False

# Lexicons for rule-based distress classification
SEVERE_INDICATORS = {
    # English
    "unbearable",
    "can't take it",
    "cannot take it",
    "destroy myself",
    "end it all",
    "dying inside",
    "falling apart completely",
    "no point in living",
    "complete darkness",
    "excruciating pain",
    "suffocating",
    "want to disappear forever",
    "nobody cares",
    "hopeless completely",
    "mental torture",
    # Hindi
    "बर्दाश्त नहीं",
    "मरना चाहता",
    "मरना चाहती",
    "सब खत्म",
    "जिंदगी खत्म",
    "असहनीय",
    "टूट चुका",
    "टूट चुकी",
    "दम घुट रहा",
    "जिंदगी बर्बाद",
    "जीवन बर्बाद",
    "tabah",
    "sab khatam",
    "zindagi khatam",
    "seh nahi sakta",
    "seh nahi sakti",
    "bardasht nahi",
    # Kannada
    "ಸಹಿಸಲು ಸಾಧ್ಯವಿಲ್ಲ",
    "ಸಾಯಬೇಕು",
    "ಎಲ್ಲ ಮುಗಿದುಹೋಯಿತು",
    "ಜೀವನ ಮುಗಿದುಹೋಯಿತು",
    "ಉಸಿರುಗಟ್ಟುತ್ತಿದೆ",
    "sayabeku",
    "sahisalu agalla",
    "ella mugidu hoyithu",
    "jeevana mugidu hoyithu",
}

MODERATE_INDICATORS = {
    # English
    "stressed",
    "anxious",
    "anxiety",
    "depressed",
    "depression",
    "panicking",
    "panic",
    "crying",
    "cried",
    "lost",
    "exhausted",
    "failing",
    "failed",
    "overwhelmed",
    "terrible",
    "scared",
    "worried",
    "worry",
    "pressure",
    "breakdown",
    "insomnia",
    "lonely",
    "alone",
    "isolated",
    "torture",
    # Hindi
    "तनाव",
    "चिंता",
    "घबराहट",
    "रोना",
    "रो रहा",
    "रो रही",
    "परेशान",
    "डर",
    "थक गया",
    "थक गई",
    "फेल",
    "बर्बाद",
    "pareshan",
    "tanav",
    "chinta",
    "ghabrahat",
    "thak gaya",
    "darr",
    # Kannada
    "ಒತ್ತಡ",
    "ಆತಂಕ",
    "ಭಯ",
    "ಅಳು",
    "ಸುಸ್ತು",
    "ಸೋಲು",
    "othada",
    "aathanka",
    "bhaya",
    "susthu",
}

LOW_INDICATORS = {
    # English
    "fine",
    "good",
    "okay",
    "ok",
    "chilling",
    "relaxing",
    "relaxed",
    "happy",
    "calm",
    "peaceful",
    "normal",
    "studying",
    "curious",
    "neutral",
    "alright",
    # Hindi
    "ठीक",
    "अच्छा",
    "शांत",
    "खुश",
    "बढ़िया",
    "theek",
    "achha",
    "shant",
    "khush",
    "badhiya",
    # Kannada
    "ಚೆನ್ನಾಗಿದೆ",
    "ಆರಾಮ",
    "ಶಾಂತ",
    "ಖುಷಿ",
    "ನೆಮ್ಮದಿ",
    "ನೆಮ್ಮದಿಯಾಗಿ",
    "ಸಲ್ಲಿಕೆಯಾಗಿದೆ",
    "chennagide",
    "aarama",
    "shanta",
    "khushi",
    "sukoon",
    "nimmadhi",
}


def _load_model() -> Any | None:
    """Lazy-load the trained distress model if available on disk."""
    global _trained_model, _model_checked
    if os.environ.get("TESTING") == "1" and _trained_model is None:
        return None
    if not _model_checked:
        _model_checked = True
        if _MODEL_PATH.exists():
            try:
                import joblib

                _trained_model = joblib.load(_MODEL_PATH)
                logger.info("Loaded trained distress classifier from %s", _MODEL_PATH)
            except Exception as exc:
                logger.warning("Failed to load distress model from %s: %s", _MODEL_PATH, exc)
                _trained_model = None
    return _trained_model


def set_distress_model(model: Any | None) -> None:
    """Explicitly set or mock the distress model (for testing)."""
    global _trained_model, _model_checked
    _trained_model = model
    _model_checked = True


def get_distress_mode() -> str:
    """Return active distress classification mode for /health."""
    model = _load_model()
    if model is not None:
        return f"trained-model ({getattr(model, 'model_name', 'sklearn')})"
    return "rule-based"


def classify_distress_rule_based(text: str) -> dict[str, Any]:
    """Rule-based distress classification based on emotional cues and lexical markers."""
    normalized = normalize_text(text).lower()
    tokens = set(re.findall(r"\w+", normalized))

    severe_score: float = 0.0
    for indicator in SEVERE_INDICATORS:
        if indicator in normalized or indicator in tokens:
            severe_score += 2.0

    moderate_score: float = 0.0
    for indicator in MODERATE_INDICATORS:
        if indicator in normalized or indicator in tokens:
            moderate_score += 1.5

    low_score: float = 0.0
    for indicator in LOW_INDICATORS:
        if indicator in normalized or indicator in tokens:
            low_score += 1.0

    # Punctuation & emotional cues
    if "[crying]" in normalized or "[heartbroken]" in normalized:
        moderate_score += 1.5
    if "[pleading]" in normalized or "!!!" in text:
        moderate_score += 1.0
    if "[smiling]" in normalized or "[content]" in normalized:
        low_score += 1.5

    # Compute soft probabilities
    total_score = severe_score + moderate_score + low_score
    if total_score == 0:
        # Default mild/low prior
        p_low, p_mod, p_sev = 0.65, 0.25, 0.10
    else:
        raw_sev = severe_score / total_score
        raw_mod = moderate_score / total_score
        raw_low = low_score / total_score
        # Smooth with base prior
        p_sev = round(0.7 * raw_sev + 0.1, 3)
        p_mod = round(0.7 * raw_mod + 0.1, 3)
        p_low = round(0.7 * raw_low + 0.1, 3)
        sum_p = p_sev + p_mod + p_low
        p_sev = round(p_sev / sum_p, 3)
        p_mod = round(p_mod / sum_p, 3)
        p_low = round(1.0 - (p_sev + p_mod), 3)

    if p_sev >= 0.5:
        level = "severe"
    elif p_mod >= p_low:
        level = "moderate"
    else:
        level = "low"

    return {
        "level": level,
        "probabilities": {
            "low": p_low,
            "moderate": p_mod,
            "severe": p_sev,
        },
        "is_rule_based": True,
    }


def predict_distress(text: str) -> dict[str, Any]:
    """Classify user message distress level using ML model if present, or rule-based fallback."""
    normalized = normalize_text(text).lower()
    has_low = any(ind in normalized for ind in LOW_INDICATORS)
    has_severe = any(ind in normalized for ind in SEVERE_INDICATORS)

    model = _load_model()
    if model is not None:
        try:
            # Assumes model pipeline with predict_proba
            probs = model.predict_proba([text])[0]
            classes = model.classes_
            prob_dict = {str(c): float(p) for c, p in zip(classes, probs, strict=False)}
            best_level = max(prob_dict, key=lambda k: prob_dict[k])

            # Safety Sanity Check: If strong low-distress / relief cues exist and zero severe cues,
            # prevent out-of-vocabulary TF-IDF artifacts from falsely asserting severe crisis.
            if best_level == "severe" and has_low and not has_severe:
                return classify_distress_rule_based(text)

            return {
                "level": best_level,
                "probabilities": prob_dict,
                "is_rule_based": False,
            }
        except Exception as exc:
            logger.warning("Inference with trained distress model failed: %s. Falling back.", exc)

    return classify_distress_rule_based(text)
