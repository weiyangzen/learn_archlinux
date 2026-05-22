# Research: sources/arch-packaging/aurweb/static/css/aurweb.css

## Purpose
AUR-specific override/extension stylesheet layered on `archweb.css`. It adjusts branding, package/comment interaction styling, and several AUR workflow UI details without redefining the whole base theme.

## Important Symbols and Config
- Branding overrides: `#archnavbar.anb-aur ...` active nav highlight; `#archnavbarlogo` swapped to `archnavbar/aurlogo.png`.
- AUR list/detail tuning: `#pkg-updates` fixed table layout with truncation (`text-overflow: ellipsis`), `.pkglist-nav .page`, `#pkg-stats td.stat-desc`, `#pkgdepslist .broken`.
- Keyword/tag UX: `.keyword` pill styles with focus/hover behavior and RTL float handling.
- Link-like button patterns: `.text-button` and `form.link button` clone anchor visuals for form submissions.
- Comment system hooks: `.delete-comment-form`, `.undelete-comment-form`, `.pin-comment-form`, `.edit-comment`, `.comment-deleted`, `.edited`, `.comment-enable-notifications`, `.comments-*`.
- Feedback/status helpers: `.error`, `.success`, `p.important`, `span.hover-help`.

## Dependencies
- Requires base definitions from `archweb.css` (colors, typography, shared layout classes).
- Depends on AUR templates producing specific comment/actions markup and icon classes.
- Uses grayscale/opacity icon treatment for `.rss-icon` and comment action controls, expecting image/icon assets from templates.

## Integration Role
Provides the AUR identity and interaction polish while remaining compatible with the shared Arch site foundation. It is the targeted customization layer for AUR-only pages.

## Risks
- Heavy reliance on specific class names for comment actions can break if template partials change.
- Mixed old/new CSS patterns (floats plus flex in comments header/footer) may create edge-case layout inconsistencies.
- `form.link` style emulation can drift from actual anchor behavior/accessibility if reused inconsistently.

## Study Notes
- Consider this file an override patchset, not a standalone theme.
- Safe edits typically involve AUR-scoped selectors only; avoid changing base assumptions unless coordinated with `archweb.css`.
- When debugging AUR UI regressions, inspect template class output first, then this file’s targeted overrides.
