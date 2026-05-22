# Research: sources/arch-packaging/aurweb/aurweb/requests/util.py

## Purpose
Defines a helper function to load a `PackageRequest` by numeric ID and convert missing records into an HTTP 404 error suitable for FastAPI request handling.

## Important Symbols / Config
- `get_pkgreq_by_id(id: int) -> PackageRequest`
  - Queries `PackageRequest` rows where `PackageRequest.ID == id`.
  - Raises `HTTPException(status_code=HTTPStatus.NOT_FOUND)` when no row exists.
  - Returns `db.refresh(pkgreq)` for an existing row.

## Dependencies
- Standard library: `http.HTTPStatus` (uses `HTTPStatus.NOT_FOUND`).
- Framework: `fastapi.HTTPException`.
- Internal modules:
  - `aurweb.db` for database query/refresh APIs.
  - `aurweb.models.PackageRequest` ORM model.

## Integration Role
- Centralizes ID-based retrieval plus 404 translation in one reusable function.
- Likely used by request endpoints/services under `aurweb.requests` to avoid repeating existence checks.

## Risks
- Uses parameter name `id`, shadowing Python built-in `id()` (low severity readability concern).
- Behavior of `db.refresh(pkgreq)` is assumed to return the refreshed object; if refresh semantics change, callers could receive unexpected values.
- Error payload is minimal (status only), so client diagnostics depend on higher-level handlers.

## Study Notes
- File is short and narrowly scoped (`367 bytes`, ASCII Python text).
- Pattern indicates explicit HTTP-layer error mapping at data-access boundary.
