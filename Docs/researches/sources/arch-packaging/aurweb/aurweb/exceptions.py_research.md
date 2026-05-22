# Research: `sources/arch-packaging/aurweb/aurweb/exceptions.py`

## Purpose
Defines domain-specific exception hierarchy and form-exception helper decorator for FastAPI POST routes.

## Important Symbols / Config
- Base class: `AurwebException`.
- Domain exceptions: maintenance, ban, permission, invalid entities/reasons/comments/votes, RPC and validation/invariant errors.
- `ValidationError` stores extra `data` payload.
- `handle_form_exceptions(route)`: decorator that reads `await request.form()` and stores in `request.state.form_data` for downstream exception reporting.

## Dependencies
- `functools`, `fastapi`.

## Integration Role
Provides typed failure signaling across service layers and supports richer incident context used by `asgi.internal_server_error` for POST data reporting.

## Risks
- Storing full form data for error handling can include sensitive values if not filtered before external reporting.
- Exception messages may leak identifiers unless sanitized at presentation layer.

## Study Notes
Audit where each custom exception is raised and mapped to user-visible responses; ensure consistent HTTP status translation.
