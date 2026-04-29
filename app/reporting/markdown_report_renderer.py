from app.application.dtos.item_dto import ItemDTO


class MarkdownReportRenderer:
    def render_items(self, items: list[ItemDTO]) -> str:
        lines = ["# Items", ""]
        if not items:
            lines.append("_No items registered._")
            lines.append("")
            return "\n".join(lines)

        for item in items:
            lines.extend(
                [
                    f"## {item.title}",
                    "",
                    f"- ID: `{item.id}`",
                    f"- Created at: `{item.created_at_iso}`",
                    "",
                    item.notes or "_No notes._",
                    "",
                ]
            )
        return "\n".join(lines)
