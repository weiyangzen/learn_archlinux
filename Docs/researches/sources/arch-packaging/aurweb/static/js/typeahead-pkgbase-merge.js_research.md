# Research: sources/arch-packaging/aurweb/static/js/typeahead-pkgbase-merge.js

## Purpose
Enables package-base autocomplete for merge target field in merge workflow.

## Important Symbols / Config
- `input`: `#merge_into`
- `form`: `#merge-form`
- `type`: `"suggest-pkgbase"`
- Calls `typeahead.init(type, input, form, false)`; explicitly disables auto-submit on item click.

## Dependencies
- Shared `typeahead` module and DOM ids defined in merge template.

## Integration Role
Specialized bootstrap for merge UX, allowing suggestion selection without immediate form submission.

## Risks
- Missing field/form ids will throw due lack of guards.
- Script assumes merge page always includes these elements when loaded.

## Study Notes
- `submit=false` is meaningful: user can pick suggestion then continue editing other form fields before explicit submit.
