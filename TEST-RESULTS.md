# Local verification performed during packaging

- `node --check apps/api/src/index.js` — passed.
- `node --check apps/api/src/api.test.js` — passed.
- `node --test` in `apps/api` — 2 tests passed.
- `python -m py_compile services/analytics/main.py services/analytics/test_main.py` — passed.
- `postman_collection.json` JSON parse — passed.
- TypeScript/TSX parser check — no syntax diagnostics; full type-check/build was blocked because Next.js/React dependencies were not installed in this environment.
- `docker compose up --build` was not run because Docker is not available in this packaging environment.

Run the complete dependency-backed build and integration suite on the target machine using the README commands before claiming a production-ready deployment.
