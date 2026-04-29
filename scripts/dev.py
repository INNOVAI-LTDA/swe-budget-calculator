import subprocess
import sys


def main() -> int:
    return subprocess.call([sys.executable, "-m", "app"])


if __name__ == "__main__":
    raise SystemExit(main())
