# Research: sources/arch-packaging/aurweb/static/js/typeahead-requests.js

## Purpose
Initializes package-base autocomplete for requests/todo filtering form.

## Important Symbols / Config
- `input`: `#id_filter_pkg_name`
- `form`: `#todolist_filter`
- `type`: `'suggest-pkgbase'`
- Calls `typeahead.init(type, input, form)` on DOMContentLoaded.

## Dependencies
- Global `typeahead` from `typeahead.js`.
- Filter form template with expected ids.

## Integration Role
Thin adapter that reuses shared autocomplete behavior for operational request filtering.

## Risks
- No checks for absent nodes.
- Defaults to auto-submit click behavior (`submit=true`), which may surprise users if they intended to continue editing before submit.

## Study Notes
- Mirrors `typeahead-home.js` structure; only ids and suggest type differ.
