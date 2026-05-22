# Research: sources/arch-packaging/aurweb/templates/home.html

## Purpose
Provides the anonymous-user landing content for AUR home, including onboarding guidance, policy reminders, disclaimer text, and support sidebar.

## Important Symbols / Config
- Translation usage: mixes `{% trans %}` blocks and `tr` filter with formatted links.
- Key external references:
- AUR user guidelines wiki page
- AUR submission guidelines wiki page
- Arch packaging standards wiki page
- General AUR information page
- Includes an inline script with CSP nonce: `nonce={{ request.user.nonce }}`.

## Dependencies
- Partial include: `partials/support.html`.
- JS asset: `/static/js/typeahead-home.js`.
- Request context dependency for nonce (`request.user.nonce`).

## Integration Role
Serves as the non-authenticated counterpart to `dashboard.html`, selected by `index.html`. It introduces community expectations and legal/safety caveats before users interact with package submission flows.

## Risks
- Inline script intentionally calls nonexistent function (`NONEXISTENT()`), likely for testing CSP/nonced inline JS; if shipped in production unexpectedly, it creates avoidable console errors.
- External links are hard-coded; if wiki URLs change, content stales until template update.

## Study Notes
- `format(... ) | safe` is used for translated strings containing anchor tags; translators and maintainers must avoid injecting unsafe HTML fragments.
- Emphasis on packaging standards indicates moderation/deletion policies are front-loaded in UX copy.
