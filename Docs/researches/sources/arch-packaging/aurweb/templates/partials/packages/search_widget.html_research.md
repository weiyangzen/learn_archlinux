# Research: `search_widget.html`

## Purpose
Provides compact sidebar/header package search widget for quick keyword searches.

## Important Symbols / Config
- GET form to `/packages` with hidden `O=0` offset reset.
- Single query field `K` (`maxlength=35`, `autocomplete=off`).

## Dependencies
- Translation filter `tr`.
- Backend query parser compatible with same `K` and `O` parameters as advanced search.

## Integration Role
Lightweight entry point into package search, likely used across non-search pages.

## Risks
- No explicit submit button; relies on Enter key, which may reduce discoverability on some devices/accessibility contexts.

## Study Notes
- Kept intentionally minimal; complements full `search.html` instead of replacing it.
