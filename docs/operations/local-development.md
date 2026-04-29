# Local Development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python scripts/env_check.py
python -m app
pytest
```
