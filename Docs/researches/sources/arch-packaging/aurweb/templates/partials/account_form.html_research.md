# Research: `sources/arch-packaging/aurweb/templates/partials/account_form.html`

## Purpose
Renders the full account create/update form used by aurweb. A single template handles both flows through `form_type` (notably `"UpdateAccount"` vs new-account behavior).

## Important Symbols And Config
- Form-level inputs: `Action`, `U`, `T`, `S`, `J`, `E`, `H`, `BE`, `R`, `HP`, `I`, `K`, `L`, `TZ`, `HDC`, `P`, `C`, `PK`, `CN`, `UN`, `ON`, `passwd`, `captcha`, `captcha_salt`.
- Access control checks:
- `request.user.has_credential(creds.ACCOUNT_CHANGE_TYPE)` gates account type/suspension controls.
- `request.user.has_credential(creds.ACCOUNT_EDIT, approved=[user])` gates inactive toggle.
- Dynamic collections: `account_types`, `languages`, `timezones`, `ssh_pks`.
- Translation/render helpers: `tr`, `trans`, `format`, `safe`, `captcha_cmdline`.

## Dependencies
- Backend must provide all expected context variables (`form_type`, `user`, field values, `captcha_salt`, etc.).
- Credential constants from `creds` and authenticated `request.user` methods.
- Jinja filter ecosystem (`tr`, `captcha_cmdline`) and autoescaping behavior.

## Integration Role
Acts as the authoritative UI contract for account persistence endpoints. The backend parser depends on short field keys and branch-specific requirements:
- Update flow requests current password confirmation and optional password change.
- New-account flow requires command-based CAPTCHA response.
- Notification and AUR submission metadata are co-located with identity settings.

## Risks
- Tight coupling to legacy short POST field names increases maintenance risk during backend refactors.
- `safe` output is used in formatted translation strings; safety depends on trusted translation/catalog content.
- Duplicate `id` attribute appears on current-password input (`name="passwd"` block), which is invalid HTML and can confuse tooling.
- Large template surface area mixes authorization/UI/business wording, making regressions easier during edits.

## Study Notes
- Template comments explicitly document required variables and update/new assumptions.
- Credential checks are enforced at render time only; backend must still enforce authorization on submit.
- CAPTCHA guidance uses computed command text (`captcha_cmdline`), indicating anti-bot strategy is shell-output based rather than image-based.
