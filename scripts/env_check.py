from pathlib import Path


def main() -> int:
    required = ["README.md", "pyproject.toml", ".env.example", "app"]
    missing = [item for item in required if not Path(item).exists()]
    if missing:
        print("Missing:", ", ".join(missing))
        return 1
    print("Environment check OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
