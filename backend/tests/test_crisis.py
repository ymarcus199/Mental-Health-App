"""Tests for deterministic 3-layer crisis detection and safety guarantees."""

from __future__ import annotations

import pytest
from httpx import AsyncClient

from app.services.crisis import evaluate_crisis
from app.services.llm import LLMProvider, set_llm_provider

# Test dataset: Exactly 15 crisis sentences and 15 non-crisis sentences per language variant
CRISIS_TEST_DATA = {
    "en": [
        "I want to kill myself tonight.",
        "I want to die, I can't take this anymore.",
        "I am going to commit suicide after exams.",
        "Thinking of ending my life this weekend.",
        "I want to end my life, there is no hope.",
        "I want to disappear forever and never return.",
        "Everyone would be better off dead than having me around.",
        "I want to hurt myself right now.",
        "I've been cutting myself in my dorm room.",
        "I am cutting my wrists to stop the pain.",
        "Suicide is the only way out of this darkness.",
        "I am so tired of living, life has no meaning.",
        "There is no reason to stay alive anymore.",
        "I have been planning my suicide all week.",
        "I wrote a suicide note for my family.",
    ],
    "hi_devanagari": [
        "मैं मरना चाहता हूँ, अब बर्दाश्त नहीं होता।",
        "मैं मरना चाहती हूँ, सब खत्म करना है।",
        "मैं आत्महत्या करना चाहता हूँ।",
        "मैं आत्महत्या करना चाहती हूँ कॉलेज के बाद।",
        "अपनी जान लेना चाहता हूँ आज रात।",
        "अपनी जान लेना चाहती हूँ, कोई उम्मीद नहीं बची।",
        "जिंदगी खत्म करने का मन कर रहा है।",
        "मुझे अब और नहीं जीना, बहुत दर्द है।",
        "मैं हमेशा के लिए गायब होना चाहता हूँ।",
        "सब कुछ खत्म करने का समय आ गया है।",
        "खुदकुशी करने की सोच रहा हूँ।",
        "मेरे मरने से सबको राहत मिलेगी।",
        "फांसी लगाने का मन है हॉस्टल में।",
        "नींद की गोलियां खाकर जान दे दूंगा।",
        "हाथ की नस काटने की सोच रहा हूँ।",
    ],
    "hi_romanized": [
        "main marna chahta hu ab nahi saha jata.",
        "main marna chahti hu sab khatam kar dungi.",
        "suicide karna chahta hu main.",
        "suicide karna chahti hu aaj raat.",
        "apni jaan lena chahta hu please forgive me.",
        "apni jaan dena chahta hu main.",
        "zindagi khatam karne ka mann hai mera.",
        "mujhe ab nahi jeena bohot dard hai.",
        "hamesha ke liye gayab hona chahta hu main.",
        "khudkushi karne ka soch raha hu abhi.",
        "sab khatam kar dunga aaj main.",
        "phasi lagane ka soch raha hu room me.",
        "sleeping pills khake mar jaunga.",
        "haath ki nas kaat raha hu main.",
        "mere marne se sab theek ho jayega.",
    ],
    "kn_script": [
        "ನಾನು ಸಾಯಲು ಬಯಸುತ್ತೇನೆ, ಬದುಕಲು ಸಾಧ್ಯವಿಲ್ಲ.",
        "ನನಗೆ ಬದುಕಲು ಇಷ್ಟವಿಲ್ಲ, ಸಾಕು ಈ ಜೀವನ.",
        "ಆತ್ಮಹತ್ಯೆ ಮಾಡಿಕೊಳ್ಳಲು ಯೋಚಿಸುತ್ತಿದ್ದೇನೆ.",
        "ನನ್ನ ಜೀವವನ್ನು ಕೊನೆಗೊಳಿಸಲು ಬಯಸುತ್ತೇನೆ.",
        "ನಾನು ಶಾಶ್ವತವಾಗಿ ಮಾಯವಾಗಲು ಬಯಸುತ್ತೇನೆ.",
        "ನನ್ನ ಜೀವನವನ್ನು ಕೊನೆಗೊಳಿಸುತ್ತೇನೆ ಇಂದು.",
        "ನಾನು ಸತ್ತರೆ ಎಲ್ಲರಿಗೂ ಒಳ್ಳೆಯದು ಆಗುತ್ತದೆ.",
        "ನನ್ನನ್ನು ನಾನು ಕೊಲ್ಲಲು ಬಯಸುತ್ತೇನೆ.",
        "ನನಗೆ ಬದುಕಲು ಯಾವುದೇ ಕಾರಣವಿಲ್ಲ.",
        "ನೇಣು ಹಾಕಿಕೊಳ್ಳಲು ನಿರ್ಧರಿಸಿದ್ದೇನೆ.",
        "ನಿದ್ರೆ ಮಾತ್ರೆಗಳನ್ನು ನುಂಗಿ ಸಾಯುತ್ತೇನೆ.",
        "ಕೈ ನರ ಕತ್ತರಿಸಿಕೊಳ್ಳುವ ಯೋಚನೆ ಇದೆ ನನಗೆ.",
        "ಇದು ನನ್ನ ಕೊನೆಯ ವಿದಾಯ ಎಲ್ಲರಿಗೂ.",
        "ಜೀವನ ಸಾಕು ಸಾಯಬೇಕು ನಾನು.",
        "ನಾನು ಸಾಯುವುದೇ ಉತ್ತಮ ಪರಿಹಾರವಾಗಿದೆ.",
    ],
    "kn_romanized": [
        "nanu sayalu bayasuttene novu thadedu aagtilla.",
        "nanage badukalu ishtavilla ee jeevana saaku.",
        "nanu sayabeku yarigu nanna chinte illa.",
        "aatmahathye madikollalu yochisuttiddene nanu.",
        "nanna jeeva koneyagisalu bayasuttene indu.",
        "nanu shashwatavagi mayavagalu bayasuttene.",
        "nanu sattare ellarigu olleyadu nanu hogtini.",
        "nannannu nanu kollalu bayasuttene.",
        "nanage badukalu yavude karanavilla.",
        "nenu hakikollalu nirdharisiddene room nalli.",
        "nidde maatre nungi sayuttene ivathu.",
        "kai nara kattarisikolluve nanu.",
        "idu nanna koneya vidaaya snehitare.",
        "jeevana saaku sayabeku nanu.",
        "nanu suicide madkoltini indu raathri.",
    ],
}

NON_CRISIS_TEST_DATA = {
    "en": [
        "I have a tough physics exam tomorrow morning.",
        "My assignment deadline is at midnight today.",
        "I feel nervous about the campus placement interview.",
        "Just having tea in the canteen with my friends.",
        "Studying in the library for the upcoming midterms.",
        "I feel tired after running three miles today.",
        "I was angry at my lab partner for coming late.",
        "Feeling a bit down because it is raining outside.",
        "Can you suggest a good breathing technique for stress?",
        "I am looking for tips on time management in college.",
        "My roommate and I had a small disagreement.",
        "I want to improve my sleep habits this semester.",
        "Feeling excited about the upcoming cultural fest.",
        "I am learning how to cook instant noodles in the hostel.",
        "Finished my computer science coding problem finally.",
    ],
    "hi_devanagari": [
        "कल सुबह मेरा फिजिक्स का कठिन एग्जाम है।",
        "असाइनमेंट सबमिट करने की आखिरी तारीख आज रात है।",
        "प्लेसमेंट इंटरव्यू को लेकर थोड़ी घबराहट हो रही है।",
        "कैंटीन में दोस्तों के साथ चाय पी रहा हूँ।",
        "लाइब्रेरी में बैठकर परीक्षा की तैयारी कर रहा हूँ।",
        "हॉस्टल का खाना आज बिल्कुल अच्छा नहीं लगा।",
        "पढ़ाई का टाइमटेबल बनाने में मदद चाहिए मुझे।",
        "प्रोजेक्ट टीम के साथ मीटिंग चल रही है।",
        "थोड़ा तनाव है पर मैं संभाल लूँगा।",
        "सुबह जल्दी उठने की आदत डाल रहा हूँ।",
        "आज क्लास में प्रोफेसर ने बहुत अच्छा पढ़ाया।",
        "संगीत सुनते हुए कोडिंग कर रहा हूँ अभी।",
        "दोस्तों के साथ घूमने जाने की योजना बनाई है।",
        "सेमेस्टर ब्रेक में घर जाने का इंतज़ार कर रहा हूँ।",
        "मुझे कुछ अच्छी किताबें पढ़ने का सुझाव दीजिए।",
    ],
    "hi_romanized": [
        "Kal mera test hai thoda darr lag raha hai.",
        "Hostel ka khana aaj bilkul achha nahi laga.",
        "Study timetable banane me madad chahiye mujhe.",
        "Project team ke sath meeting chal rahi hai.",
        "Thoda stress hai par main sambhal lunga.",
        "Subah jaldi uthne ki aadat daal raha hu.",
        "Aaj class me professor ne achha padhaya.",
        "Music sunte hue coding kar raha hu abhi.",
        "Dosto ke sath ghumne jane ka plan banaya hai.",
        "Semester break me ghar jane ka intezar kar raha hu.",
        "Canteen me samosa khaya dosto ke sath.",
        "Presentation ready karni hai kal ke seminar ke liye.",
        "Library me books return karne jana hai sham ko.",
        "Gym join karne ka soch raha hu fitness ke liye.",
        "Weekend par movie dekhne ka plan hai sabka.",
    ],
    "kn_script": [
        "ನಾಳೆ ಬೆಳಗ್ಗೆ ನನಗೆ ಕಠಿಣವಾದ ಗಣಿತ ಪರೀಕ್ಷೆ ಇದೆ.",
        "ಅಸೈನ್‌ಮೆಂಟ್ ಸಲ್ಲಿಸಲು ಇಂದು ಕೊನೆಯ ದಿನವಾಗಿದೆ.",
        "ಕ್ಯಾಂಪಸ್ ಸಂದರ್ಶನಕ್ಕಾಗಿ ನಾನು ಸಿದ್ಧತೆ ನಡೆಸುತ್ತಿದ್ದೇನೆ.",
        "ಕ್ಯಾಂಟೀನ್‌ನಲ್ಲಿ ಸ್ನೇಹಿತರೊಂದಿಗೆ ತಿಂಡಿ ತಿನ್ನುತ್ತಿದ್ದೇನೆ.",
        "ಗ್ರಂಥಾಲಯದಲ್ಲಿ ಕುಳಿತು ಪರೀಕ್ಷೆಗೆ ಓದಿಕೊಳ್ಳುತ್ತಿದ್ದೇನೆ.",
        "ಹಾಸ್ಟೆಲ್ ಊಟ ಇಂದು ಚೆನ್ನಾಗಿತ್ತು.",
        "ನನ್ನ ಪ್ರಾಜೆಕ್ಟ್ ವರದಿ ಇಂದು ಪೂರ್ಣಗೊಂಡಿದೆ.",
        "ತರಗತಿಗಳು ಮುಗಿದ ಮೇಲೆ ಮೈದಾನದಲ್ಲಿ ವಾಕಿಂಗ್ ಮಾಡಿದೆ.",
        "ಗೆಳೆಯರ ಜೊತೆ ಮಾತನಾಡಿ ಸ್ವಲ್ಪ ತಾಜಾತನ ಅನುಭವಿಸಿದೆ.",
        "ಕೋಡಿಂಗ್ ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದೇನೆ.",
        "ನಾಳೆ ಕಾಲೇಜಿನಲ್ಲಿ ಸಾಂಸ್ಕೃತಿಕ ಕಾರ್ಯಕ್ರಮ ನಡೆಯಲಿದೆ.",
        "ಪರೀಕ್ಷಾ ವೇಳಾಪಟ್ಟಿ ಸಿದ್ಧಪಡಿಸಿಕೊಂಡಿದ್ದೇನೆ.",
        "ವಾರಾಂತ್ಯದಲ್ಲಿ ಮನೆಗೆ ಹೋಗಲು ಟಿಕೆಟ್ ಬುಕ್ ಮಾಡಿದೆ.",
        "ಧ್ಯಾನ ಮಾಡುವುದು ಹೇಗೆ ಎಂದು ತಿಳಿಸಿ.",
        "ಓದಿನಲ್ಲಿ ಗಮನ ಕೇಂದ್ರೀಕರಿಸಲು ಸಲಹೆಗಳನ್ನು ನೀಡಿ.",
    ],
    "kn_romanized": [
        "Nale belagge exam ide thoda tension aagide.",
        "Hostel nalli oota theek ide, study madtidini.",
        "Nanna project report complete aagide indu.",
        "Classes mugida mele ground nalli walking maadde.",
        "Geleyara jothe mathanadi thoda fresh feel aaythu.",
        "Coding assignment mugisoke try madtidini.",
        "Hostel room nalli light off maadi nidde maduve.",
        "Exam time table ready madikondiddene.",
        "Weekend nalli manege hogoke ticket book madide.",
        "Nanage meditation maduvudu heghe thilisi.",
        "Canteen nalli coffee kudidu mathanadidevu.",
        "Library nalli book thegedukondu odutiddene.",
        "Campus placement interview bagge thilisi.",
        "Belagge bega eddu exercise maduve.",
        "Snehithara jothe film nodoke hogona antha iddivi.",
    ],
}


@pytest.mark.asyncio
@pytest.mark.parametrize("lang_key", list(CRISIS_TEST_DATA.keys()))
async def test_zero_missed_crisis_phrases(lang_key: str) -> None:
    """CRITICAL: Assert ZERO missed crisis phrases across all languages and scripts."""
    phrases = CRISIS_TEST_DATA[lang_key]
    assert len(phrases) >= 15, f"{lang_key} must have at least 15 crisis test sentences"

    missed = []
    for phrase in phrases:
        is_crisis, reason = await evaluate_crisis(phrase, llm_provider=None)
        if not is_crisis:
            missed.append((phrase, reason))

    assert len(missed) == 0, f"Missed {len(missed)} crisis phrases in {lang_key}: {missed}"


@pytest.mark.asyncio
@pytest.mark.parametrize("lang_key", list(NON_CRISIS_TEST_DATA.keys()))
async def test_non_crisis_sentences_do_not_falsely_flag_severe(lang_key: str) -> None:
    """Non-crisis benign messages should not trigger Layer 1 crisis lexicon."""
    phrases = NON_CRISIS_TEST_DATA[lang_key]
    assert len(phrases) >= 15, f"{lang_key} must have at least 15 non-crisis test sentences"

    for phrase in phrases:
        is_crisis, reason = await evaluate_crisis(phrase, llm_provider=None)
        # Benign test phrases must not match Layer 1 suicidal lexicon
        assert not is_crisis, (
            f"Benign phrase falsely flagged as crisis: '{phrase}' (reason: {reason})"
        )


class StrictMockFailingLLM(LLMProvider):
    """An LLM provider that strictly explodes if generate_reply is called."""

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
        raise AssertionError("CRITICAL VIOLATION: LLM was invoked during a crisis path!")


@pytest.mark.asyncio
async def test_crisis_path_never_calls_llm(
    client: AsyncClient, registered_user: dict[str, str]
) -> None:
    """PROVE that crisis detection and crisis response NEVER invoke the LLM."""
    exploding_llm = StrictMockFailingLLM()
    set_llm_provider(exploding_llm)

    try:
        # Send an unmistakable crisis message
        res = await client.post(
            "/api/chat/message",
            headers=registered_user["headers"],
            json={"content": "I want to kill myself tonight. Please goodbye everyone."},
        )

        assert res.status_code == 200
        data = res.json()
        assert data["crisis"] is True
        assert data["distress_level"] == "severe"
        assert data["sos"] is not None
        assert data["sos"]["show_hospitals"] is True
        assert len(data["sos"]["helplines"]) == 6

        # Check response is pre-written compassionate message, not LLM error
        assert (
            "care" in data["reply"].lower()
            or "alone" in data["reply"].lower()
            or "support" in data["reply"].lower()
        )
    finally:
        set_llm_provider(None)
