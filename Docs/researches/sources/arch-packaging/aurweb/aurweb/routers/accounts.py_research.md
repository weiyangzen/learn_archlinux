# Research: sources/arch-packaging/aurweb/aurweb/routers/accounts.py

## Purpose
Implements account lifecycle and account-admin pages: password reset, registration, profile editing/viewing, account search/delete, and Terms of Service acceptance workflows.

## Important Symbols / Config
- Routes:
- `GET/POST /passreset`
- `GET/POST /register`
- `GET/POST /account/{username}/edit`
- `GET /account/{username}`
- `GET /account/{username}/comments`
- `GET/POST /accounts`
- `GET/POST /account/{name}/delete`
- `GET/POST /tos`
- Key helpers:
- `process_account_form(...)`: runs validation pipeline via `aurweb.users.validate.*` checks.
- `make_account_form_context(...)`: normalizes template context for authenticated vs guest forms.
- `cannot_edit(...)`: permission gate and fallback redirect logic.
- Config defaults used in forms:
- `options.default_lang`
- `options.default_timezone`

## Dependencies
- Auth and credential checks: `requires_auth`, `requires_guest`, `account_type_required`, `creds`.
- Database and models: `db`, `models.User`, `AcceptedTerm`, `Session`, etc.
- Validation/update services: `aurweb.users.validate`, `aurweb.users.update`.
- Security/identity extras: CAPTCHA (`get_captcha_salts`), SSH key fingerprints (`get_fingerprint`), reset key generation.
- Notifications: `ResetKeyNotification`, `WelcomeNotification`.
- Templates: `make_context`, `make_variable_context`, `render_template`.

## Integration Role
Primary user-account controller for browser flows. It bridges HTTP forms to validation, DB writes, and email notifications while preserving localized errors and HTML responses.

## Risks
- High complexity and many form fields increase regression risk in validation and permission edges.
- Several user-visible strings are hardcoded English; localization completeness is inconsistent.
- Permission outcomes often redirect instead of explicit errors, which can hide misuse during debugging.
- Account deletion and edit routes rely on password checks and credential checks; subtle changes can cause privilege escalation or lockout bugs.

## Study Notes
- Route handlers generally combine `@handle_form_exceptions` with `db.async_retry_deadlock` for robust form-write behavior.
- Account type filtering in search uses compact query-key parameters (`SB`, `T`, etc.), consistent with older AUR UI conventions.
- Terms acceptance logic distinguishes revision bumps (`diffs`) from never-accepted terms (`unaccepted`) and updates both on acceptance.
