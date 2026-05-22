# Research: sources/arch-packaging/aurweb/templates/account/show.html

## Purpose
Renders detailed account profile information, guarded by authentication and partially gated by fine-grained permissions for management links.

## Important Symbols and Config
- Extends `partials/layout.html`; primary content is in `pageContent`.
- Auth gate: if `not request.user.is_authenticated()`, shows login requirement message.
- Profile data table fields include `Username`, `AccountType`, `Email`, `RealName`, `Homepage`, `IRCNick`, `PGP Key Fingerprint`, status, optional registration date, optional last login.
- Email visibility branch controlled by `user.HideEmail`.
- Inactivity status uses timestamp pipeline: `user.InactivityTS | dt | as_timezone(timezone)` then `datetime_display(...)`.
- Registration and login dates use `date_display(...)`.
- Links section:
- Always: user package listing at `/packages/?K=<Username>&SeB=m`.
- Conditional: edit account link when `request.user.can_edit_user(user)`.
- Conditional: comments link when `request.user.has_credential(creds.ACCOUNT_LIST_COMMENTS, approved=[user])`.
- Uses both `{% trans %}` blocks and `| tr` filter, plus formatted safe anchor strings.
- Expected context: `request`, `user`, `timezone`, `pgp_key`, `login_ts`, `creds`.

## Dependencies
- Template dependency: `partials/layout.html`.
- Runtime helpers/filters: `trans`, `tr`, `format`, `safe`, `dt`, `as_timezone`, `datetime_display`, `date_display`.
- Authorization interfaces: `request.user` methods and credential constants in `creds`.

## Integration Role
Primary account profile viewer in AUR web UI, combining identity metadata presentation with permission-sensitive navigation to related account workflows.

## Risks
- `safe` + formatted anchors can become XSS vectors if escaping assumptions change.
- Displayed `user.Homepage` link accepts raw URL from profile data; sanitization and scheme validation must be enforced upstream.
- Permission checks are template-level visibility controls; backend must still enforce authorization on target routes.

## Study Notes
- Mix of translation styles (`trans` tag and `tr` filter) may reflect legacy evolution and can complicate i18n consistency.
- Status logic derives inactive text from timestamp presence rather than explicit boolean flags.
