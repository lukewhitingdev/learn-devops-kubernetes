# Setup Script Arguments

`scripts\setup_locust.py` clones mongolocust, creates its venv and installs its requirements. Safe to re-run: an existing clone is reused, and venv creation / pip install are idempotent.

| Argument  | Description |
| ----- | ---- |
| `<clone-dir>` (positional, required) | Directory to clone https://github.com/sabyadi/mongolocust into. Must be nonexistent, empty, or an existing mongolocust clone (detected by `load_test.py`). |
| `--commit <sha>` (optional) | Upstream commit the clone is pinned to. Defaults to `ff26f3688df710cae26e84c1b46e8c6777f96701` - bump it to pick up upstream changes. |

Example (from `load-test/`):
```
python .\scripts\setup_locust.py D:\Git\mongolocust
```
