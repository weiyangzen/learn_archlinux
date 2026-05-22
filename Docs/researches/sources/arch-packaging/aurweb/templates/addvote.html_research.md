# Research: sources/arch-packaging/aurweb/templates/addvote.html

## Purpose
Renders the Package Maintainer proposal submission page at `/addvote`. It provides a form for creating governance vote proposals (adding/removing maintainers or bylaw amendments), with server-provided defaults and error feedback.

## Important Symbols / Config
- Template inheritance: extends `partials/layout.html` and fills `pageContent`.
- Input context keys: `error`, `user`, `type`, `agenda`.
- Proposal type values: `add_pm`, `remove_pm`, `remove_inactive_pm`, `bylaws`.
- Localization: nearly all labels pass through `tr` translation filter.
- Escaping: `agenda` and `error` are escaped (`| e`), reducing XSS risk for echoed content.

## Dependencies
- Layout dependency: `partials/layout.html`.
- Back-end endpoint contract: submits POST form to `/addvote`.
- Translation plumbing: requires `tr` filter in Jinja environment.

## Integration Role
This is a privileged workflow UI in aurweb’s governance area. It serializes user-entered proposal metadata into predictable field names (`user`, `type`, `agenda`) consumed by server-side validation and vote creation logic.

## Risks
- Markup defect: error block has an extra closing `</p>` (`</p></p>`), which can produce invalid HTML and inconsistent rendering.
- Authorization is not visible in template; security depends fully on route guards.
- No inline client validation; malformed input handling is entirely server-side.

## Study Notes
- The `user` field is explicitly optional (“empty if not applicable”), so server logic must accept empty applicant values for non-person-targeted proposals (e.g., bylaws).
- The selected option pattern (`{% if ... %}selected{% endif %}`) shows standard sticky form behavior after validation failures.
