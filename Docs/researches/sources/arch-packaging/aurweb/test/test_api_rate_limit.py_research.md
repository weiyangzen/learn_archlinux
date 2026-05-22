# Research: sources/arch-packaging/aurweb/test/test_api_rate_limit.py

## Purpose
Model-level tests for `ApiRateLimit` entity fields and nullability constraints.

## Important Symbols / Config
- Creates record with `IP`, `Requests`, `WindowStart` and verifies persistence.
- Checks default `IP` fallback to empty string when omitted.
- Negative tests expect `IntegrityError` on missing `Requests` or `WindowStart`.

## Dependencies
- `aurweb.db` create transaction helper.
- Model: `aurweb.models.api_rate_limit.ApiRateLimit`.

## Integration Role
Ensures data-layer correctness for API throttling state.

## Risks
- Does not verify increment/window rollover algorithms; only schema/field semantics.

## Study Notes
- Lightweight guardrail; complements higher-level rate-limit behavior tests elsewhere.
