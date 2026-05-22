# Research: sources/arch-packaging/aurweb/templates/index.html

## Purpose
Defines the top-level AUR front page composition. It conditionally loads either the authenticated dashboard or public home content and always renders right-column discovery widgets.

## Important Symbols / Config
- Auth gate: `request.user.is_authenticated()` determines left-column include.
- Includes:
- Left: `dashboard.html` or `home.html`
- Right: `partials/packages/search_widget.html`, `partials/packages/updates.html`, `partials/packages/statistics.html`
- Extends shared frame: `partials/layout.html`.

## Dependencies
- Direct dependencies on both major content templates and three package-related sidebar partials.
- Requires request context user object implementing `is_authenticated()`.

## Integration Role
Acts as a high-level router within the template layer for `/` page behavior. It centralizes two-persona rendering (visitor vs logged-in user) while preserving shared surrounding layout and side widgets.

## Risks
- Tight coupling to `request.user.is_authenticated()` method semantics; changes to auth API signature would break rendering.
- Sidebar is unconditional, so missing data for updates/statistics must be gracefully handled by included partials.

## Study Notes
- This file is intentionally minimal and orchestration-focused; most business display logic is delegated to included templates.
