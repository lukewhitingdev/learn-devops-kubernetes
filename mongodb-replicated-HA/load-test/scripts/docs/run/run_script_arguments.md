# Run Script Arguments

`scripts\run_loadtest.py` runs the mongolocust load-test using the venv created by `scripts\setup_locust.py`. It sets `CLUSTER_URL` and `DB_NAME` for you.

| Argument  | Description |
| ----- | ---- |
| `<clone-dir>` (positional, required) | The mongolocust clone dir passed to `setup_locust.py` (must contain its `venv`). |
| `-u, --users` (optional) | Concurrent locust users in headless mode. Default `20`. |
| `-r, --spawn-rate` (optional) | Users spawned per second. Default `2`. |
| `-t, --run-time` (optional) | Test duration, e.g. `30s`, `5m`, `1h`. Default `1m`. |
| `--web` (optional) | Launch the locust web UI at http://localhost:8089 instead of a headless run (`-u`/`-r`/`-t` are then set in the UI). |
| `--url <uri>` (optional) | `CLUSTER_URL` override. Defaults to the full-topology replica set URI from `native-run.md`. |
| `--db <name>` (optional) | `DB_NAME` override. Default `loadtest`. |

Examples:
```
python C:\mydir\loadtest\scripts\run_loadtest.py D:\Git\mongolocust -u 50 -r 5 -t 2m
python C:\mydir\loadtest\scripts\run_loadtest.py D:\Git\mongolocust --web
```
