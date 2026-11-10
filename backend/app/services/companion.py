"""Companion orchestration service: safety check, ML classification, LLM prompt generation, anti-repeat, and fallback."""

from __future__ import annotations

import json
import logging
import random
import re
import uuid
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.chat import ChatMessage, ChatSession
from app.models.user import User
from app.schemas.chat import ChatResponse
from app.services.antirepeat import (
    check_is_repetitive,
    compute_combined_similarity,
    extract_opening_sentence,
)
from app.services.crisis import evaluate_crisis, get_crisis_response
from app.services.distress import predict_distress
from app.services.emotion import predict_emotions
from app.services.encryption import decrypt_field, encrypt_field
from app.services.language import detect_language, normalize_text
from app.services.llm import LLMError, get_llm_provider

logger = logging.getLogger(__name__)

_DATA_DIR = Path(__file__).resolve().parent.parent / "data"
_FALLBACK_FILE = _DATA_DIR / "fallback_replies.json"

STYLES = [
    "validate-and-reflect (deeply acknowledge and validate the student's feelings without rushing to fix them)",
    "gentle open question (ask at most ONE compassionate, open-ended question to help them reflect)",
    "one tiny practical technique (suggest one small, immediate grounding or relaxation or study step)",
    "perspective/reframe (offer a kind, balanced perspective on their situation)",
    "encourage-and-summarize (warmly summarize what was shared and highlight their resilience)",
]

MODERATE_DISTRESS_SUGGESTIONS = {
    "en": (
        "\n\nIf things have been feeling heavy for a while, you might consider taking our "
        "brief self-check (PHQ-9 / GAD-7) in Resources or browsing our 24/7 free helplines."
    ),
    "hi": (
        "\n\nअगर आप काफी समय से ऐसा महसूस कर रहे हैं, तो आप रिसोर्सेस में जाकर हमारा "
        "संक्षिप्त स्व-मूल्यांकन (PHQ-9 / GAD-7) ले सकते हैं या हमारी 24/7 हेल्पलाइन देख सकते हैं।"
    ),
    "kn": (
        "\n\nನೀವು ಬಹಳ ದಿನಗಳಿಂದ ಇಂತಹ ಕಷ್ಟವನ್ನು ಅನುಭವಿಸುತ್ತಿದ್ದರೆ, ನಮ್ಮ ಕಿರು ಸ್ವಯಂ-ಮೌಲ್ಯಮಾಪನ "
        "(PHQ-9 / GAD-7) ತೆಗೆದುಕೊಳ್ಳಬಹುದು ಅಥವಾ ನಮ್ಮ 24/7 ಸಹಾಯವಾಣಿಗಳನ್ನು ಪರಿಶೀಲಿಸಬಹುದು."
    ),
}


def _retrieve_resources(query: str, lang: str = "en") -> list[dict[str, Any]]:
    """Simple TF-IDF / keyword-based retrieval over resources_{lang}.json."""
    filepath = _DATA_DIR / f"resources_{lang}.json"
    if not filepath.exists():
        filepath = _DATA_DIR / "resources_en.json"

    if not filepath.exists():
        return []

    try:
        with open(filepath, encoding="utf-8") as f:
            resources = json.load(f)
    except Exception:
        return []

    tokens = set(re.findall(r"\w+", query.lower()))
    scored: list[tuple[float, dict[str, Any]]] = []

    for r in resources:
        text_corpus = f"{r.get('title', '')} {r.get('body', '')} {r.get('category', '')}".lower()
        score = sum(1.0 for t in tokens if t in text_corpus)
        scored.append((score, r))

    scored.sort(key=lambda s: s[0], reverse=True)
    top_items = [item for _, item in scored[:2]]
    return top_items


def _pick_fallback_reply(
    emotion: str,
    distress_level: str,
    language: str,
    recent_assistant_replies: list[str],
) -> str:
    """Select a natural variant from fallback_replies.json avoiding recently used ones."""
    try:
        with open(_FALLBACK_FILE, encoding="utf-8") as f:
            data = json.load(f)
    except Exception:
        data = {}

    emotions_dict = data.get("emotions", {})
    emotion_group = emotions_dict.get(emotion, emotions_dict.get("sad", {}))
    level_group = emotion_group.get(distress_level, emotion_group.get("low", {}))
    lang_key = language if language in ("en", "hi", "kn") else "en"
    raw_candidates = level_group.get(lang_key, level_group.get("en", []))
    candidates: list[str] = [str(x) for x in raw_candidates]

    if not candidates:
        if lang_key == "hi":
            return "मैं आपकी बात सुन रहा हूँ। आप जो भी महसूस कर रहे हैं, उसे साझा करने के लिए धन्यवाद।"
        elif lang_key == "kn":
            return "ನಾನು ನಿಮ್ಮ ಮಾತುಗಳನ್ನು ಆಲಿಸುತ್ತಿದ್ದೇನೆ. ನಿಮ್ಮ ಭಾವನೆಗಳನ್ನು ಹಂಚಿಕೊಂಡಿದ್ದಕ್ಕಾಗಿ ಧನ್ಯವಾದಗಳು."
        return "I am listening and here with you. Thank you for sharing what you're going through."

    # Clean recent assistant replies by stripping any moderate distress addenda
    cleaned_past = [r.split("\n\n")[0].strip() for r in recent_assistant_replies if r and r.strip()]

    # Filter out exact matches and near-duplicates (> 0.65 combined similarity)
    fresh_candidates = []
    for c in candidates:
        c_clean = c.strip()
        if c_clean in cleaned_past:
            continue
        is_too_similar = any(
            compute_combined_similarity(c_clean, prev) >= 0.65 for prev in cleaned_past
        )
        if not is_too_similar:
            fresh_candidates.append(c_clean)

    if fresh_candidates:
        return random.choice(fresh_candidates)

    # If all candidates have been used or are similar, pick candidate with lowest max similarity to history
    if cleaned_past:
        candidates_sorted = sorted(
            candidates,
            key=lambda cand: max(
                (compute_combined_similarity(cand.strip(), prev) for prev in cleaned_past),
                default=0.0,
            ),
        )
        return candidates_sorted[0]

    return random.choice(candidates)


async def handle_chat_turn(
    session_id: str | None,
    content: str,
    current_user: User,
    db: AsyncSession,
) -> ChatResponse:
    """Orchestrate a complete chat turn in accordance with SPEC Section 5.6."""
    now = datetime.now(UTC)
    llm = get_llm_provider()

    # 1. Input Validation and Language Handling
    normalized_input = normalize_text(content)
    detected_lang = detect_language(normalized_input, default_lang=current_user.language)
    reply_language = detected_lang if detected_lang in ("en", "hi", "kn") else current_user.language

    # 2. Safety Check (Runs BEFORE any generation LLM call)
    is_crisis, crisis_reason = await evaluate_crisis(
        text=normalized_input,
        llm_provider=llm if (llm and llm.is_available) else None,
    )

    # Resolve or create ChatSession
    if session_id:
        sess_stmt = select(ChatSession).where(
            ChatSession.id == session_id,
            ChatSession.user_id == current_user.id,
        )
        res = await db.execute(sess_stmt)
        session = res.scalar_one_or_none()
        if session is None:
            session_id = str(uuid.uuid4())
            session = ChatSession(id=session_id, user_id=current_user.id, created_at=now)
            db.add(session)
            await db.flush()
    else:
        session_id = str(uuid.uuid4())
        session = ChatSession(id=session_id, user_id=current_user.id, created_at=now)
        db.add(session)
        await db.flush()

    # 3. IF CRISIS: return deterministic pre-written crisis response (NEVER generated by LLM)
    if is_crisis:
        logger.warning("Crisis flagged for user %s: %s", current_user.id, crisis_reason)
        crisis_data = get_crisis_response(language=reply_language)
        crisis_reply = crisis_data["reply"]

        # Persist user message and assistant crisis response encrypted
        user_msg = ChatMessage(
            id=str(uuid.uuid4()),
            session_id=session_id,
            role="user",
            content=encrypt_field(content),
            language=reply_language,
            distress_level="severe",
            emotions=json.dumps(["hopeless"]),
            crisis_flag=True,
            created_at=now,
        )
        asst_msg = ChatMessage(
            id=str(uuid.uuid4()),
            session_id=session_id,
            role="assistant",
            content=encrypt_field(crisis_reply),
            language=reply_language,
            distress_level="severe",
            emotions=json.dumps(["hopeless"]),
            crisis_flag=True,
            created_at=datetime.now(UTC),
        )
        db.add(user_msg)
        db.add(asst_msg)
        await db.flush()

        return ChatResponse(
            reply=crisis_reply,
            session_id=session_id,
            language=reply_language,
            distress_level="severe",
            emotions=["hopeless"],
            crisis=True,
            sos=crisis_data["sos"],
            suggested_resources=[],
            suggest_mood_entry=False,
        )

    # 4. Run Distress and Emotion Classifiers
    distress_res = predict_distress(normalized_input)
    distress_level = distress_res.get("level", "low")

    emotion_res = predict_emotions(normalized_input)
    detected_emotions = emotion_res.get("emotions", ["sad"])
    primary_emotion = emotion_res.get(
        "primary_emotion", detected_emotions[0] if detected_emotions else "sad"
    )

    # 5. Fetch Conversation History (last 24 messages to cover at least 12 assistant turns)
    history_stmt = (
        select(ChatMessage)
        .where(ChatMessage.session_id == session_id)
        .order_by(ChatMessage.created_at.desc())
        .limit(24)
    )
    hist_res = await db.execute(history_stmt)
    all_recent = list(reversed(hist_res.scalars().all()))
    recent_messages = all_recent[-12:]  # Last 12 turns for prompt context

    past_assistant_replies = [decrypt_field(m.content) for m in all_recent if m.role == "assistant"]
    forbidden_openings = [
        extract_opening_sentence(r) for r in past_assistant_replies if extract_opening_sentence(r)
    ]

    # Select rotated style for this turn
    turn_index = len(recent_messages)
    style_for_turn = STYLES[turn_index % len(STYLES)]

    # Retrieve relevant resources
    retrieved_resources = _retrieve_resources(normalized_input, lang=reply_language)

    # Suggest mood entry if emotional tags are present
    negative_tags = {"sad", "anxious", "stressed", "lonely", "angry", "hopeless", "tired"}
    suggest_mood = bool(set(detected_emotions).intersection(negative_tags))

    # 6. Build the LLM prompt
    script_note = (
        "Reply in Hindi (Devanagari script)."
        if reply_language == "hi"
        else "Reply in Kannada (Kannada script)."
        if reply_language == "kn"
        else "Reply in clear, compassionate English."
    )

    system_prompt = (
        "You are Mann Saathi, an empathetic, supportive mental health companion for Indian college students.\n"
        f"Language directive: {script_note}\n"
        "Guidelines:\n"
        "- Warm, conversational, validating, non-judgmental.\n"
        "- Maximum ~100 to 120 words.\n"
        "- Ask at most ONE gentle question.\n"
        "- NEVER diagnose or label with mental disorders (do not say 'you have depression').\n"
        "- NEVER recommend medications or dosages.\n"
        "- NEVER describe or discuss methods of self-harm.\n"
        "- NEVER claim to be human or a licensed therapist.\n"
        f"- Target conversational style for this turn: {style_for_turn}.\n"
    )

    if forbidden_openings:
        system_prompt += f"- FORBIDDEN OPENINGS (DO NOT start your reply with any of these): {json.dumps(forbidden_openings[-4:])}\n"

    # Conversation history context
    history_text = ""
    for m in recent_messages[-6:]:
        role_label = "Student" if m.role == "user" else "Companion"
        history_text += f"{role_label}: {decrypt_field(m.content)}\n"

    resource_snippet = ""
    if retrieved_resources:
        resource_snippet = "Helpful resource context:\n" + "\n".join(
            f"- {r.get('title')}: {r.get('body')}" for r in retrieved_resources
        )

    prompt = (
        f"{system_prompt}\n"
        f"Detected emotional context: Distress={distress_level}, Emotions={detected_emotions}\n"
        f"{resource_snippet}\n"
        f"Recent conversation:\n{history_text}"
        f"Student: {normalized_input}\n"
        "Companion:"
    )

    # 7. Generate Reply with Anti-Repeat Loop
    reply: str | None = None
    temperature = 0.85

    if llm and llm.is_available:
        for attempt in range(3):
            try:
                candidate = await llm.generate_reply(
                    prompt=prompt,
                    temperature=temperature,
                    top_p=0.95,
                )
                is_repetitive, rep_reason = check_is_repetitive(
                    candidate_reply=candidate,
                    recent_assistant_replies=past_assistant_replies,
                    similarity_threshold=0.6,
                )
                if not is_repetitive:
                    reply = candidate
                    break
                logger.info(
                    "Anti-repeat triggered on attempt %d: %s. Retrying with higher temp.",
                    attempt + 1,
                    rep_reason,
                )
                temperature = min(1.0, temperature + 0.1)
            except LLMError as exc:
                logger.warning("LLM call attempt %d failed: %s", attempt + 1, exc)
                break
            except Exception as exc:
                logger.warning("Unexpected error during LLM generation: %s", exc)
                break

    # 8. Fallback to Localized Template Bank if LLM unavailable or repetitive
    if not reply:
        logger.info(
            "Using localized fallback bank for emotion=%s, level=%s",
            primary_emotion,
            distress_level,
        )
        reply = _pick_fallback_reply(
            emotion=primary_emotion,
            distress_level=distress_level,
            language=reply_language,
            recent_assistant_replies=past_assistant_replies,
        )

    # Append soft screening suggestion for moderate distress
    if distress_level == "moderate":
        suggestion_text = MODERATE_DISTRESS_SUGGESTIONS.get(
            reply_language, MODERATE_DISTRESS_SUGGESTIONS["en"]
        )
        if suggestion_text.strip() not in reply:
            reply += suggestion_text

    # 9. Persist Encrypted Messages
    user_msg = ChatMessage(
        id=str(uuid.uuid4()),
        session_id=session_id,
        role="user",
        content=encrypt_field(content),
        language=reply_language,
        distress_level=distress_level,
        emotions=json.dumps(detected_emotions),
        crisis_flag=False,
        created_at=now,
    )
    asst_msg = ChatMessage(
        id=str(uuid.uuid4()),
        session_id=session_id,
        role="assistant",
        content=encrypt_field(reply),
        language=reply_language,
        distress_level=distress_level,
        emotions=json.dumps(detected_emotions),
        crisis_flag=False,
        created_at=datetime.now(UTC),
    )
    db.add(user_msg)
    db.add(asst_msg)
    await db.flush()

    return ChatResponse(
        reply=reply,
        session_id=session_id,
        language=reply_language,
        distress_level=distress_level,
        emotions=detected_emotions,
        crisis=False,
        sos=None,
        suggested_resources=retrieved_resources,
        suggest_mood_entry=suggest_mood,
    )
