# Research: sources/arch-packaging/aurweb/test/test_accounts_routes.py

## Purpose
Extensive integration test suite for account-related web routes: password reset, registration, account edit/view, account search/filtering, terms acceptance, and account deletion.

## Important Symbols / Config
- Key fixtures/helpers:
  - `client()` with `TestClient(app)` and forged-login referer header.
  - `user()` and `pm_user()` account fixtures.
  - Helpers: `create_user`, `make_ssh_pubkey`, `make_resetkey`, `post_register`, HTML parsing helpers.
- Major route surfaces covered:
  - `/passreset` multi-step reset and validation errors.
  - `/register` validation of captcha, username/email/password/homepage/PGP/SSH/language/timezone uniqueness and spoof checks.
  - `/account/<user>/edit` permission gates and account-type transitions.
  - `/account/<user>`, `/accounts` search/filter/sort/pagination behavior.
  - `/tos` terms display/acceptance.
  - `/account/<user>/delete` self-delete and PM-admin deletion rules.
- Uses account type constants (`USER_ID`, `PACKAGE_MAINTAINER_ID`, `DEVELOPER_ID`, etc.).

## Dependencies
- FastAPI test client, lxml HTML parsing, subprocess `ssh-keygen` for generated pubkeys.
- Models: `User`, `Session`, `Term`, `AcceptedTerm`, `Ban`, `SSHPubKey`.
- Modules: `captcha`, `time`, `aur_logging`, request helper wrappers.

## Integration Role
Primary behavior contract for account-management UI/API routes and permission model interactions.

## Risks
- Very large file (2k+ lines) with high coupling to template text and exact redirect/error behavior.
- External binary dependency (`ssh-keygen`) can cause environment-specific failures.
- Broad scope means single failure can hide neighboring regressions until rerun.

## Study Notes
- Test set is scenario-rich and role-aware; useful map for account subsystem requirements.
- Candidate future refactor: split by route family (`passreset`, `register`, `edit`, `list`, `delete`) for maintainability.
