"""Multi-label emotion classification service with rule-based fallback."""

from __future__ import annotations

import logging
import os
import re
from pathlib import Path
from typing import Any

from app.services.language import normalize_text

logger = logging.getLogger(__name__)

_MODEL_PATH = (
    Path(__file__).resolve().parent.parent.parent / "ml" / "models" / "emotion_model.joblib"
)
_trained_emotion_model: Any | None = None
_emotion_model_checked: bool = False

ALL_EMOTIONS = [
    "sad",
    "anxious",
    "stressed",
    "lonely",
    "angry",
    "hopeless",
    "tired",
    "happy/calm",
]

# Keywords mapping for each emotion across English, Hindi, and Kannada
EMOTION_KEYWORDS: dict[str, set[str]] = {
    "sad": {
        "sad",
        "crying",
        "tears",
        "unhappy",
        "heartbroken",
        "grief",
        "depressed",
        "उदास",
        "रो",
        "दुख",
        "दुखी",
        "दर्द",
        "udaas",
        "rona",
        "dukh",
        "dukhi",
        "ಬೇಸರ",
        "ದುಃಖ",
        "ಅಳು",
        "besara",
        "dukha",
    },
    "anxious": {
        "anxious",
        "anxiety",
        "worried",
        "worry",
        "nervous",
        "panic",
        "scared",
        "fear",
        "afraid",
        "चिंता",
        "घबराहट",
        "डर",
        "बेचैन",
        "chinta",
        "ghabrahat",
        "darr",
        "bechain",
        "ಆತಂಕ",
        "ಭಯ",
        "ಹೆದರಿಕೆ",
        "aathanka",
        "bhaya",
    },
    "stressed": {
        "stressed",
        "stress",
        "pressure",
        "overwhelmed",
        "exam",
        "deadline",
        "workload",
        "failing",
        "तनाव",
        "दबाव",
        "परेशान",
        "परीक्षा",
        "tanav",
        "pareshan",
        "pariksha",
        "ಒತ್ತಡ",
        "ಪರೀಕ್ಷೆ",
        "othada",
    },
    "lonely": {
        "lonely",
        "alone",
        "isolated",
        "abandoned",
        "nobody",
        "no friends",
        "left out",
        "अकेला",
        "अकेली",
        "अकेलापन",
        "कोई नहीं",
        "akela",
        "akeli",
        "akelapan",
        "koi nahi",
        "ಒಂಟಿ",
        "ಒಂಟಿತನ",
        "ಯಾರೂ ಇಲ್ಲ",
        "onti",
        "ontithana",
    },
    "angry": {
        "angry",
        "furious",
        "mad",
        "irritated",
        "frustrated",
        "annoyed",
        "rage",
        "hate",
        "गुस्सा",
        "नाराज",
        "क्रोध",
        "चिढ़",
        "gussa",
        "naraz",
        "krodh",
        "ಕೋಪ",
        "ಸಿಟ್ಟು",
        "ಅಸಮಾಧಾನ",
        "kopa",
        "sittu",
    },
    "hopeless": {
        "hopeless",
        "give up",
        "giving up",
        "useless",
        "worthless",
        "no future",
        "stuck",
        "निराश",
        "नाउम्मीद",
        "कोई उम्मीद नहीं",
        "व्यर्थ",
        "nirash",
        "naumeed",
        "vyarth",
        "ನಿರಾಶೆ",
        "ಭರವಸೆ ಇಲ್ಲ",
        "ಪ್ರಯೋಜನವಿಲ್ಲ",
        "nirashe",
    },
    "tired": {
        "tired",
        "exhausted",
        "sleepy",
        "fatigue",
        "drained",
        "burnout",
        "no energy",
        "थका",
        "थकी",
        "थकान",
        "नींद",
        "कमजोरी",
        "thaka",
        "thaki",
        "thakan",
        "neend",
        "ಸುಸ್ತು",
        "ಆಯಾಸ",
        "ನಿದ್ದೆ",
        "susthu",
        "aayasa",
    },
    "happy/calm": {
        "happy",
        "calm",
        "peaceful",
        "relaxed",
        "good",
        "great",
        "joy",
        "smiling",
        "content",
        "खुश",
        "शांत",
        "प्रसन्न",
        "सुकून",
        "बढ़िया",
        "khush",
        "shant",
        "sukoon",
        "badhiya",
        "ಸಂತೋಷ",
        "ಶಾಂತ",
        "ನೆಮ್ಮದಿ",
        "ಖುಷಿ",
        "santhosha",
        "shanta",
        "nemmadi",
    },
}


def _load_emotion_model() -> Any | None:
    """Lazy-load the multi-label emotion model if available."""
    global _trained_emotion_model, _emotion_model_checked
    if os.environ.get("TESTING") == "1" and _trained_emotion_model is None:
        return None
    if not _emotion_model_checked:
        _emotion_model_checked = True
        if _MODEL_PATH.exists():
            try:
                import joblib

                _trained_emotion_model = joblib.load(_MODEL_PATH)
                logger.info("Loaded trained emotion classifier from %s", _MODEL_PATH)
            except Exception as exc:
                logger.warning("Failed to load emotion model from %s: %s", _MODEL_PATH, exc)
                _trained_emotion_model = None
    return _trained_emotion_model


def set_emotion_model(model: Any | None) -> None:
    """Explicitly set or mock the emotion model (for testing)."""
    global _trained_emotion_model, _emotion_model_checked
    _trained_emotion_model = model
    _emotion_model_checked = True


def get_emotion_mode() -> str:
    """Return active emotion classification mode for /health."""
    model = _load_emotion_model()
    if model is not None:
        return f"trained-model ({getattr(model, 'model_name', 'sklearn')})"
    return "rule-based"


def classify_emotions_rule_based(text: str) -> dict[str, Any]:
    """Classify text into multi-label emotions using token matching and sentiment cues."""
    normalized = normalize_text(text).lower()
    tokens = set(re.findall(r"\w+", normalized))

    scores: dict[str, float] = {e: 0.0 for e in ALL_EMOTIONS}

    # Token and substring matching
    for emotion, keywords in EMOTION_KEYWORDS.items():
        for kw in keywords:
            if " " in kw and kw in normalized:
                scores[emotion] += 2.0
            elif kw in tokens:
                scores[emotion] += 1.5

    # Emoji emotional weights
    if "[crying]" in normalized or "[tearful]" in normalized:
        scores["sad"] += 2.0
    if "[heartbroken]" in normalized:
        scores["sad"] += 1.5
        scores["lonely"] += 1.5
    if "[worried]" in normalized or "[anxious]" in normalized:
        scores["anxious"] += 2.0
    if "[stressed]" in normalized:
        scores["stressed"] += 2.0
    if "[angry]" in normalized or "[irritated]" in normalized:
        scores["angry"] += 2.0
    if "[tired]" in normalized or "[weary]" in normalized:
        scores["tired"] += 2.0
    if "[smiling]" in normalized or "[content]" in normalized:
        scores["happy/calm"] += 2.0

    # Filter detected emotions above threshold
    detected = [e for e, s in scores.items() if s >= 1.0]
    if not detected:
        detected = (
            ["happy/calm"] if any(k in normalized for k in ["ok", "fine", "chilling"]) else ["sad"]
        )

    # Sort by score descending
    detected.sort(key=lambda e: scores[e], reverse=True)
    primary = detected[0]

    return {
        "emotions": detected,
        "primary_emotion": primary,
        "is_rule_based": True,
    }


def predict_emotions(text: str) -> dict[str, Any]:
    """Predict multi-label emotions using ML model if available, else rule-based."""
    model = _load_emotion_model()
    if model is not None:
        try:
            predictions = model.predict([text])[0]
            detected = [e for e, p in zip(ALL_EMOTIONS, predictions, strict=False) if p == 1]
            if not detected:
                detected = ["sad"]
            return {
                "emotions": detected,
                "primary_emotion": detected[0],
                "is_rule_based": False,
            }
        except Exception as exc:
            logger.warning("Emotion model prediction failed: %s. Falling back.", exc)

    return classify_emotions_rule_based(text)
