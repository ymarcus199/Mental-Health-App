"""Tests for companion orchestration, LLM failure fallback, and emotional suggestions."""

from __future__ import annotations

import pytest
from httpx import AsyncClient

from app.services.llm import LLMError, LLMProvider, set_llm_provider


class FailingMockLLM(LLMProvider):
    """An LLM provider that simulates API failure or network timeout."""

    @property
    def is_available(self) -> bool:
        return True

    async def generate_reply(
        self,
        prompt: str,
        system_instruction: str | None = None,
        temperature: float = 0.85,
        top_p: float = 0.95,
    ) -> str:
        raise LLMError("Simulated Gemini API 503 Service Unavailable / Timeout")


@pytest.mark.asyncio
async def test_companion_fallback_when_llm_fails(
    client: AsyncClient, registered_user: dict[str, str]
) -> None:
    """When the LLM raises an error or times out, the app picks from the fallback bank and does not crash."""
    failing_llm = FailingMockLLM()
    set_llm_provider(failing_llm)

    try:
        res = await client.post(
            "/api/chat/message",
            headers=registered_user["headers"],
            json={"content": "I am feeling so anxious and stressed about my viva exam tomorrow."},
        )

        assert res.status_code == 200
        data = res.json()
        assert data["reply"] is not None
        assert len(data["reply"]) > 10
        assert data["distress_level"] in ("moderate", "low")
        assert "anxious" in data["emotions"] or "stressed" in data["emotions"]
        assert data["suggest_mood_entry"] is True
    finally:
        set_llm_provider(None)


@pytest.mark.asyncio
async def test_companion_fallback_when_api_key_missing(
    client: AsyncClient, registered_user: dict[str, str]
) -> None:
    """When GEMINI_API_KEY is empty/unset, companion uses localized fallback templates seamlessly."""
    set_llm_provider(None)

    res = await client.post(
        "/api/chat/message",
        headers=registered_user["headers"],
        json={"content": "I feel lonely in my hostel room and nobody is talking to me."},
    )

    assert res.status_code == 200
    data = res.json()
    assert data["reply"] is not None
    assert "lonely" in data["emotions"] or "sad" in data["emotions"]
    assert data["suggest_mood_entry"] is True


@pytest.mark.asyncio
async def test_moderate_distress_appends_screening_suggestion(
    client: AsyncClient, registered_user: dict[str, str]
) -> None:
    """Moderate distress responses append soft recommendation for PHQ-9/GAD-7 and helplines."""
    set_llm_provider(None)

    res = await client.post(
        "/api/chat/message",
        headers=registered_user["headers"],
        json={
            "content": "I am overwhelmed with pressure, crying, and feeling depressed every day."
        },
    )

    assert res.status_code == 200
    data = res.json()
    assert data["distress_level"] == "moderate"
    # Verify soft suggestion is appended
    assert "PHQ-9" in data["reply"] or "helpline" in data["reply"].lower()
