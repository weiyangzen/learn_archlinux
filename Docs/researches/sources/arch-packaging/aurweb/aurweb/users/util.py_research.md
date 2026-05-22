# Research: sources/arch-packaging/aurweb/aurweb/users/util.py

## Purpose
Provides a focused user lookup helper by username with HTTP-oriented error behavior.

## Important Symbols / Config
- `get_user_by_name(username: str) -> User`
  - Queries `User` by `User.Username`.
  - Raises `fastapi.HTTPException(404)` when not found.
  - Returns `db.refresh(user)` result for a refreshed ORM object.

## Dependencies
- Internal: `aurweb.db`, `aurweb.models.User`.
- Standard lib: `http.HTTPStatus`.
- Framework: `fastapi.HTTPException`.

## Integration Role
- Shared retrieval primitive for routes/services that need canonical user fetch + 404 semantics.
- Encapsulates not-found handling so callers avoid repetitive query/exception logic.

## Risks
- Returning `db.refresh(user)` relies on `db.refresh` return contract; if it returns `None` (SQLAlchemy default behavior for raw `Session.refresh`), callers could break unless wrapper returns object.
- Username lookup is exact-match; if case-normalization policies differ elsewhere, behavior may feel inconsistent.

## Study Notes
- Small module but important for API consistency because it translates model absence into HTTP status behavior directly.
