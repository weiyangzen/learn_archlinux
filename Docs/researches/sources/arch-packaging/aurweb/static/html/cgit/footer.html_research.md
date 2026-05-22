# Research: sources/arch-packaging/aurweb/static/html/cgit/footer.html

## Purpose
Static cgit footer fragment for aurweb pages. It renders the legal/disclaimer block shown at the bottom of the AUR-integrated cgit UI.

## Important Symbols / Config
- `div#footer`: container hook for site CSS layout/styling.
- Copyright string: `2004-2026 aurweb Development Team`.
- Strong warning text: AUR packages are user-produced and used at user risk.
- HTML entity usage: `&copy;` and `&ndash;` for typographic output.

## Dependencies
- Depends on aurweb/cgit template composition that includes this fragment in final HTML.
- Depends on CSS rules targeting `#footer` (outside this file) for visual presentation.

## Integration Role
- Provides compliance and risk communication at page bottom.
- Works as shared static partial, likely reused across multiple cgit-rendered views in aurweb.

## Risks
- Year is hard-coded (`2026`), so it can become stale if not updated.
- Any wording change can have legal/communication implications.
- If include order or wrapping DOM changes upstream, footer styling may regress.

## Study Notes
- File is intentionally minimal (207 bytes) and content-only; no scripts or dynamic placeholders.
- Tight coupling is mostly semantic (policy text) rather than technical logic.
