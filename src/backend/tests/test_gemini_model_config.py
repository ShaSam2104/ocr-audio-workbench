from unittest.mock import patch

from app.services.gemini_service import GeminiService


def test_lower_tier_does_not_escalate_to_expensive_models():
    assert GeminiService._get_models_to_try("lower") == ["gemini-3.5-flash-lite"]


def test_higher_tier_keeps_pro_with_lite_fallback():
    assert GeminiService._get_models_to_try("higher") == [
        "gemini-3.1-pro-preview", "gemini-3.5-flash-lite",
    ]


def test_client_explicitly_selects_beta_and_preserves_retries():
    with patch("app.services.gemini_service.genai.Client") as client:
        GeminiService(api_key="test-key", max_retries=5)
    options = client.call_args.kwargs["http_options"]
    assert options.api_version == "v1beta"
    assert options.retry_options.attempts == 6
