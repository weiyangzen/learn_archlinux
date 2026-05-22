# Research: sources/arch-packaging/aurweb/test/test_requests.py

## Purpose
Extensive integration suite for package request lifecycle routes and request utilities: open/create, auto-accept/auto-close logic, list filtering/pagination, and close actions.

## Important symbols/config
- Helpers/fixtures: `create_user`, `create_pkgbase`, `create_request`, `create_notification`, authenticated fixtures (`auser`, `pm_user`).
- Core constants: `DELETION_ID`, `MERGE_ID`, `ORPHAN_ID`, `PENDING_ID`, `ACCEPTED_ID`, `REJECTED_ID`.
- Config-driven logic tested: `auto_delete_age`, `auto_orphan_age`, `request_idle_time`.
- Utility coverage: `ClosureFactory` invalid reqtype handling, `get_pkgreq_by_id` not found behavior.
- UI list route tests include filters (`status`, `maintainer requests`, package-name filter), permissions, and close flows.

## Dependencies
- FastAPI `TestClient` with `aurweb.asgi.app`.
- Models: `PackageRequest`, `PackageBase`, `Package`, `PackageComaintainer`, `PackageNotification`, `User`.
- Email capture harness (`aurweb.testing.email.Email`).
- HTML parse helpers for error inspection.

## Integration role
Primary contract for request workflow policy and moderation semantics, spanning both API-like effects (status transitions) and user-visible listing behavior.

## Risks and gaps
- Very stateful and long; subtle fixture coupling can mask regression sources.
- Email subject/body assertions are strict and couple tests to templates/messages.
- `test_merge_autorequest` contains an apparent local variable reference inconsistency (`pkgreq` not fixture arg), worth extra scrutiny if failures arise.

## Study notes
- Read in sequence: request creation tests -> auto-accept paths -> close/list filter tests for full lifecycle mental model.
