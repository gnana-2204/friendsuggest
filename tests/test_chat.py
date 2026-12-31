import pytest
from fastapi.testclient import TestClient

from backend.main import app


@pytest.mark.parametrize(
    ("language", "message", "expected_text"),
    [
        ("en", "what are mutal freinds?", "Mutual friends"),
        ("te", "మ్యూచువల్ ఫ్రెండ్స్ గురించి చెప్పు", "మ్యూచువల్ ఫ్రెండ్స్"),
        ("hi", "आपसी मित्र क्या हैं?", "आपसी मित्र"),
        ("ta", "பொதுவான நண்பர்கள் யார்?", "பொதுவான நண்பர்கள்"),
        ("kn", "ಸಾಮಾನ್ಯ ಸ್ನೇಹಿತರು ಯಾರು?", "ಸಾಮಾನ್ಯ ಸ್ನೇಹಿತರು"),
    ],
)
def test_chat_api_answers_in_selected_language(language, message, expected_text, monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    response = TestClient(app).post(
        "/chat",
        json={"message": message, "language": language},
    )

    assert response.status_code == 200
    assert expected_text in response.json()["reply"]
