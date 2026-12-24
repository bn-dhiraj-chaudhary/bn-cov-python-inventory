# bn-cov-python-inventory

Flask + SQLAlchemy inventory management service (products, categories, warehouses, suppliers,
customers, orders, shipments, stock movements, reporting and integrations).

**This repository intentionally contains security and quality defects for Coverity (On-Prem) and
Polaris scan validation. Do not deploy it.**

## Layout
- `app/models` - SQLAlchemy models
- `app/services` - business logic
- `app/routes` - Flask blueprints
- `app/utils` - security, files, shell, http, serialization helpers
- `app/tasks` - background jobs
- `scripts/` - seeding and maintenance
- `tests/` - pytest suite
- `polaris.yml` - Polaris CLI configuration
- `.github/workflows/pipeline.yml` - GitHub Actions scan pipeline (target: cop | polaris)

## Seeded findings
Search the code for `# SEEDED:` markers. Categories:

| Category | Where |
|---|---|
| SQLI | `app/services/auth_service.py`, `report_service.py`, `product_service.py`, `warehouse_service.py`, `supplier_service.py`... (every 3rd entity `search_raw`) |
| OS_CMD_INJECTION | `app/utils/shell.py`, `report_service.py`, `scripts/db_maintenance.py` |
| HARDCODED_CREDENTIALS | `app/config.py`, `auth_service.py`, `notification_service.py`, `scripts/db_maintenance.py` |
| PATH_TRAVERSAL | `app/utils/files.py`, `*_routes.py` export endpoints |
| XSS (reflected) | `auth_routes.py`, `report_routes.py`, several `*_routes.py` search endpoints |
| INSECURE_RANDOM | `app/utils/security.py` |
| WEAK_HASH (MD5/SHA1) | `app/utils/security.py` |
| UNSAFE_DESERIALIZATION (pickle/yaml.load) | `app/utils/serialization.py` |
| CODE_INJECTION (eval/exec) | `app/utils/serialization.py` |
| SSRF | `app/utils/http_client.py`, `integration_service.py` |
| SSL_VERIFY_DISABLED | `app/utils/http_client.py` |
| FLASK_DEBUG | `wsgi.py`, `config.py` |
| RESOURCE_LEAK | `app/utils/files.py`, `report_service.py`, `notification_service.py`, `export_csv` in services |
| DEADCODE | `validate()` in every service, `formatting.py`, `tasks/reorder.py` |
| UNUSED_VALUE | `stats()` in every service, `inventory_service.py`, `validators.py` |
| OPEN_REDIRECT / INSECURE_COOKIE / INFO_EXPOSURE / EMPTY_CATCH / INSECURE_TEMP_FILE | auth_routes, errors.py, integration_service, files.py |
| SCA (vulnerable dependencies) | `requirements.txt`: Flask 0.12.2, requests 2.19.0, PyYAML 5.1, Jinja2 2.10, urllib3 1.24.1, Werkzeug 0.14.1, gunicorn 19.7.1, SQLAlchemy 1.2.0 |

## Running scans
Push to `main` or trigger the workflow manually (`workflow_dispatch`). Set repository variable
`POLARIS_SERVER_URL` and secret `POLARIS_ACCESS_TOKEN`.
