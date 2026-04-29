import pytest

from app.domain.policies.title_policy import normalize_title


def test_normalize_title_strips_extra_spaces() -> None:
    assert normalize_title("  Hello   World  ") == "Hello World"


def test_normalize_title_rejects_empty() -> None:
    with pytest.raises(ValueError):
        normalize_title("   ")
