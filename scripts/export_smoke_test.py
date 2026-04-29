from app.application.dtos.item_dto import ItemDTO
from app.reporting.markdown_report_renderer import MarkdownReportRenderer


def main() -> int:
    report = MarkdownReportRenderer().render_items(
        [
            ItemDTO(
                id="demo",
                title="Demo",
                notes="Smoke test",
                created_at_iso="2026-01-01T00:00:00+00:00",
            )
        ]
    )
    print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
