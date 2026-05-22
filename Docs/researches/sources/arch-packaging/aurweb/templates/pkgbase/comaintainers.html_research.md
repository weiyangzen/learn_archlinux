# Research: sources/arch-packaging/aurweb/templates/pkgbase/comaintainers.html

## Purpose
Renders the package-base co-maintainer management page. It provides a single textarea-based editor for the owner to maintain the co-maintainer username list in bulk (one username per line).

## Important Symbols / Config
- `errors`: optional list rendered as translated error messages.
- `pkgbase.Name`: used in title text and POST endpoint path.
- `comaintainers`: joined with `"\n"` to prefill textarea contents.
- Form target: `POST /pkgbase/{{ pkgbase.Name }}/comaintainers`.
- i18n: heavily uses `tr`, plus `format(... ) | safe` for inline HTML emphasis.

## Dependencies
- Template inheritance: `partials/layout.html`.
- Backend must provide validation and updated co-maintainer list serialization.
- Trust boundary at user list parsing (server-side parsing/permission checks implied).

## Integration Role
Acts as a thin UI shell for co-maintainer ACL changes on a pkgbase. It is part of account/package governance workflows alongside disown/delete/request views.

## Risks
- `|safe` on formatted strings relies on controlled markup only.
- No client-side guardrails for malformed usernames; all robustness is server-dependent.
- Bulk editing can accidentally drop entries if users overwrite list contents.

## Study Notes
This template favors minimal UI and pushes logic to backend authorization and parser layers. Useful reference for AUR’s low-JS administrative form style.
