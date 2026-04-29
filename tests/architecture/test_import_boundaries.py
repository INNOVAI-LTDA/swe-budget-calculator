from pathlib import Path


def test_domain_does_not_import_infrastructure_or_presentation() -> None:
    root = Path("app/domain")
    forbidden = ["infrastructure", "presentation", "textual", "sqlite3"]
    for file in root.rglob("*.py"):
        text = file.read_text(encoding="utf-8")
        for token in forbidden:
            assert token not in text, f"{file} imports or references {token}"


def test_application_depends_on_ports_not_infrastructure() -> None:
    root = Path("app/application")
    forbidden = ["infrastructure", "textual", "sqlite3"]
    for file in root.rglob("*.py"):
        text = file.read_text(encoding="utf-8")
        for token in forbidden:
            assert token not in text, f"{file} imports or references {token}"
