# Research: `actions.html`

## Purpose
Renders the package details page action panel (`Package Actions`) for a `pkgbase`, combining read-only links and stateful user actions (vote, notify, flag, requests, adopt/disown, admin actions).

## Important Symbols / Config
- Required context: `pkgbase.Name`; state booleans like `out_of_date`, `voted`, `notified`; `requests` count.
- Permission gates: `request.user.has_credential(...)` with `creds` keys such as `PKGBASE_UNFLAG`, `PKGBASE_DELETE`, `PKGBASE_MERGE`, `PKGBASE_DISOWN`, `PKGBASE_EDIT_COMAINTAINERS`, `PKREQ_LIST`.
- URI config keys: `source_file_uri`, `log_uri`, `snapshot_uri` via `config.get('options', ...)`.
- i18n/pluralization filters: `tr`, `tn`; formatting helpers: `format`, `urlencode`, `date_strftime`.

## Dependencies
- Backend must provide user auth/credential model and approval lists (`unflaggers`, `comaintainers`).
- Routes used by POST/GET actions: `/pkgbase/<name>/{vote|unvote|notify|unnotify|flag|unflag|adopt|disown|merge|delete|request|comaintainers}`.
- External integration: Arch Wiki search URL.

## Integration Role
Acts as the primary command surface on pkgbase pages; orchestrates lifecycle workflows (maintenance, moderation, subscription) based on package state and RBAC.

## Risks
- Many state-dependent branches increase regression risk when permissions or route names change.
- Mixed tabs/spaces in one block can cause style/lint inconsistency.
- CSRF protection is not visible in template (likely middleware/form helper dependent); missing global protection would impact all POST forms here.

## Study Notes
- Good example of progressive disclosure: anonymous users see static links; authenticated/privileged users see mutating actions.
- `approved=[pkgbase.Maintainer] + comaintainers` pattern is core to delegated ownership semantics.
