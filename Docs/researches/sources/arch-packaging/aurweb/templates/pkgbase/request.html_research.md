# Research: sources/arch-packaging/aurweb/templates/pkgbase/request.html

## Purpose
Renders the package request submission page for three workflows: `deletion`, `merge`, and `orphan`. It captures structured request type plus rationale comments.

## Important Symbols / Config
- `type` drives selected `<option>` and dynamic hints.
- Request types: `deletion`, `merge`, `orphan`.
- Hidden `next` for return flow.
- `merge_into` input appears in `#merge_section` (initially hidden).
- `comments` textarea bound to `max_chars_comment`, preserves previous value.
- Context-specific explanatory paragraphs:
  - `#deletion_hint`
  - `#merge_hint`
  - `#orphan_hint`
- JS dependency: `/static/js/typeahead-pkgbase-request.js` controls form visibility/behavior.
- Submit endpoint: `POST /pkgbase/{{ pkgbase.Name }}/request`.

## Dependencies
- Extends `partials/layout.html`.
- Depends on backend validation for request type, merge target requirements, and policy checks.
- Depends on client JS for best UX (but form still posts without it).

## Integration Role
Primary intake surface for package governance requests routed to Package Maintainers.

## Risks
- Without JS, hint/merge UX may be confusing though technically functional.
- Policy wording is embedded in template; policy drift requires template updates.
- No client-side guard preventing empty/low-quality comments.

## Study Notes
This template is policy-communication heavy and demonstrates progressive disclosure through IDs + JS toggling.
