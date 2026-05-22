# Research: sources/arch-packaging/aurweb/test/test_pkgbase_routes.py

## Purpose
Integration-heavy route test suite for package base and package actions in FastAPI (`/pkgbase/*`, `/packages` POST actions). It validates behavior, permissions, side effects, redirects, and rendered HTML around comments, co-maintainers, requests, flags, votes, notifications, disown/adopt, delete, merge, and keywords.

## Important symbols/config
- Helpers: `package_endpoint`, `create_package`, `create_package_dep`, `create_package_rel`, `create_user`.
- High-value fixtures: `client`, `user`, `maintainer`, `pm_user`, `package`, `pkgbase`, `target`, `pkgreq`, `comment`, mass fixtures `packages`/`requests`.
- Config usage: `max_chars_comment = config.getint("options", "max_chars_comment", 5000)`.
- Important constants/models: `DELETION_ID`, `MERGE_ID`, `ACCEPTED_ID`, `PROVIDES_ID`, `PackageRequest`, `PackageComment`, `PackageVote`, `PackageNotification`, `PackageComaintainer`.
- Test utilities: `Request` for auth cookie (`AURSID`), `parse_root/get_errors/get_successes`, `Email` capture.

## Dependencies
- ASGI app + FastAPI `TestClient` (`aurweb.asgi.app`).
- SQLAlchemy-backed `aurweb.db` model lifecycle.
- `aurweb.time` for deterministic timestamps.
- Mocked package action registry via `mock.patch.dict("aurweb.routers.packages.PACKAGE_ACTIONS", ...)`.

## Integration role
Acts as a broad acceptance suite for user-facing package-base workflows and PM moderation operations. It also guards cross-component effects: email notifications, database migrations of comments/votes/notifications during merge, and authorization boundaries across user roles.

## Risks and gaps
- Very large, stateful file; failures may be noisy and expensive to triage.
- Some assertions depend on exact UI text/messages, increasing brittleness for copy updates.
- Known TODO around deletion-with-existing-request behavior indicates incomplete branch coverage.
- Merge/delete/email count expectations are sensitive to business-rule changes.

## Study notes
- Good starting file to understand role matrix: regular user vs maintainer vs package maintainer.
- Follow `test_pkgbase_comments`, `test_pkgbase_merge_post`, and delete/disown/adopt tests for end-to-end business flow.
- Useful reference for expected redirect targets and error message strings.
