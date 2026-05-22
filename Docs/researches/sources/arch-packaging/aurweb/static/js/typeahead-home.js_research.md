# Research: sources/arch-packaging/aurweb/static/js/typeahead-home.js

## Purpose
Bootstraps home-page package search autocomplete by wiring home search field/form into shared `typeahead` module.

## Important Symbols / Config
- `input`: `#pkgsearch-field`
- `form`: `#pkgsearch-form`
- `type`: `'suggest'`
- Calls `typeahead.init(type, input, form)` on DOMContentLoaded.

## Dependencies
- Global `typeahead` object from `typeahead.js` must be loaded first.
- Matching DOM ids in the home template.

## Integration Role
Acts as page-specific adapter around reusable typeahead core; no autocomplete logic is duplicated here.

## Risks
- No null checks for missing input/form; runtime error if template changes.
- Depends on script load order and global namespace availability.

## Study Notes
- `'suggest'` maps to RPC type query parameter in core module.
- Submit behavior defaults to `true` through `typeahead.init` default argument.
