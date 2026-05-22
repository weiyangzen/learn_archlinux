# Research: sources/arch-packaging/aurweb/aurweb/users/validate.py

## Purpose
Central validator layer for account registration and account-edit form inputs. Functions raise `ValidationError` with user-facing messages on invalid state and otherwise return silently.

## Important Symbols / Config
- Required-field and identity checks: `invalid_fields`, `invalid_username`, `username_in_use`, `email_in_use`.
- Credential/security checks: `invalid_password`, `invalid_user_password`, `invalid_suspend_permission`, `invalid_account_type`.
- Contact/profile format checks: `invalid_email`, `invalid_backup_email`, `invalid_homepage`, `invalid_pgp_key`.
- SSH key checks: `invalid_ssh_pubkey` parses keys and enforces fingerprint uniqueness across different users.
- Locale/time checks: `invalid_language`, `invalid_timezone`.
- Abuse gate: `is_banned` blocks registration based on client IP in `Ban` table.
- Human verification: `invalid_captcha` checks salt freshness and answer correctness.
- Constants/integration points:
  - `ACCOUNT_TYPE_NAME` for account-type mapping.
  - `creds.ACCOUNT_CHANGE_TYPE` authorization credential.
  - `l10n.SUPPORTED_LANGUAGES`, `time.SUPPORTED_TIMEZONES`.
  - `config` values like username/password minimums.

## Dependencies
- Internal modules: `aur_logging`, `config`, `db`, `l10n`, `models`, `time`, `util`, `aurweb.auth.creds`, `aurweb.captcha` helpers.
- ORM helper: `sqlalchemy.and_`.
- Framework type: `fastapi.Request`.
- Exception contract: `aurweb.exceptions.ValidationError`.

## Integration Role
- Serves as policy gate before mutation functions in `users/update.py`.
- Concentrates authorization, format validation, uniqueness constraints, anti-spam controls, and i18n-capable messaging in one module.
- Used by registration/edit endpoints that pass form kwargs into validator pipelines.

## Risks
- Mutable defaults (`str()` and some `None`-optional values are safe; no dict defaults here) are mostly benign, but heavy kwargs signatures can hide missing/renamed inputs.
- Validation order in callers matters; e.g., permission checks should run before dangerous write actions.
- `invalid_captcha` compares plaintext answer directly; if caller normalization differs (whitespace/case), false negatives may occur.
- `is_banned` depends on accurate client IP extraction (`util.get_client_ip`), which can be proxy-sensitive.

## Study Notes
- Module design favors composable, single-purpose validators that can be chained.
- Messages mix plain strings and translated templates (`_`), suggesting UI templates must handle structured error payloads.
- `invalid_account_type` includes security-critical privilege ceiling logic (`T > request.user.AccountTypeID`).
