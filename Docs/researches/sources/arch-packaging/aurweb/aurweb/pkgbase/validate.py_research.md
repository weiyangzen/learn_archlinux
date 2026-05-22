# Research: `sources/arch-packaging/aurweb/aurweb/pkgbase/validate.py`

## Purpose
Holds validation routines for pkgbase request submission inputs, primarily request comments and merge-target checks, and provides an HTTPException adapter for API endpoints.

## Important Symbols / Config
- `request(pkgbase, type, comments, merge_into, context)`: validates:
  - comment non-empty and max-length,
  - merge-specific conditions (`merge_into` required, target exists, target not self).
- `comment(comment: str)`: enforces presence and `max_chars_comment` limit from config (`options.max_chars_comment`, default `5000`).
- `comment_raise_http_ex(comments: str)`: wraps `comment()` and rethrows first validation message as `HTTP 400`.
- `context` argument in `request()` is currently unused, suggesting compatibility with shared validator signature or future extension point.

## Dependencies
- Standard library: `http.HTTPStatus`.
- FastAPI: `HTTPException`.
- AUR internals: `config`, `db`, `ValidationError`, `PackageBase`.

## Integration Role
- Sits on input-boundary path before mutating pkgbase actions.
- Normalizes business-rule failures into `ValidationError` for internal handling and into `HTTPException` for API response path where needed.
- Protects merge logic from invalid target references and self-merge corruption.

## Risks
- Several error messages are hard-coded English with TODO translation notes, causing localization inconsistency.
- `request(..., context)` signature may mislead maintainers because `context` is ignored.
- `comment_raise_http_ex` exposes only first error (`err.data[0]`), so multi-error feedback is truncated.

## Study Notes
- Validation coverage is intentionally narrow and assumes higher-level authorization checks occur elsewhere.
- Use of config-backed max length allows operational tuning without code changes.
