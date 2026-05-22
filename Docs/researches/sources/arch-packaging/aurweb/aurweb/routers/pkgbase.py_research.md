# Research: sources/arch-packaging/aurweb/aurweb/routers/pkgbase.py

## Purpose
Implements package-base centric workflows: view/redirect logic, comments lifecycle, votes/notifications, flag/unflag, adopt/disown, co-maintainer management, request submission, deletion, and merging.

## Important Symbols / Config
- Broad route surface including:
- `GET /pkgbase/{name}` and supporting subroutes for voters, flag/comment, comments CRUD-like operations, vote/unvote, notify/unnotify, disown/adopt, co-maintainers, request, delete, merge.
- Core helpers imported and reused:
- `actions.pkgbase_*_instance(...)`
- `validate.comment_raise_http_ex(...)`, `validate.request(...)`
- `update_closure_comment(...)`
- Config:
- `options.auto_orphan_age`
- `options.auto_delete_age`

## Dependencies
- Models: `PackageBase`, `PackageComment`, `PackageNotification`, `PackageVote`, `PackageRequest`, keywords, request-type/status constants.
- Credential checks across many capabilities (`COMMENT_*`, `PKGBASE_*`).
- Notification scripts and rendering updates:
- `notify.*`
- `update_comment_render_fastapi`
- `popupdate.run_single` for popularity recalculation.

## Integration Role
Largest package-maintenance controller, coordinating UI, authz, validation, DB updates, and side effects (notifications, popularity recomputation, request lifecycle).

## Risks
- High endpoint count and mixed responsibilities increase maintenance complexity.
- Auto-accept logic for orphan/deletion requests depends on timestamp math and may produce surprising behavior if config thresholds are mis-set.
- Some redirect defaults use template-like strings (`"/pkgbase/{name}"`) that rely on caller-provided `next`; worth confirming no literal-path leakage in edge paths.
- Comment moderation permissions are nuanced; regression can cause unauthorized pin/delete/undelete actions.

## Study Notes
- Comment deletion is soft-delete (`DelTS`, `Deleter`), not row removal.
- Merge workflow validates target exists and is different, then updates request closure comments before merge action.
- Many mutating routes use `@db.async_retry_deadlock` + `@handle_form_exceptions` for resilience.
