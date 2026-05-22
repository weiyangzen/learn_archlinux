# Research: `form.html`

## Source
- Path: `sources/arch-packaging/aurweb/templates/partials/package-maintainer/proposal/form.html`
- Size: 562 bytes
- Type: HTML/Jinja2 template fragment

## Purpose
Provides the proposal voting action form with three explicit decisions (`Yes`, `No`, `Abstain`) submitted to the proposal endpoint.

## Important Symbols And Template Inputs
- `proposal`: proposal identifier interpolated into `action="/package-maintainer/{{ proposal }}"`.
- POST field `decision` with fixed values:
  - `Yes`
  - `No`
  - `Abstain`
- `tr` filter localizes button labels while preserving backend-expected value tokens.

## Rendering/Behavior Notes
- Single `<form class="action-form">` uses method `POST`.
- Uses three submit buttons sharing one field name (`decision`) so clicked button determines submitted value.
- Includes explicit inline comment documenting that visible text can be translated but submitted values must remain unchanged.

## Dependencies
- Backend handler at `/package-maintainer/<proposal>` that accepts `decision` and maps exact English tokens.
- CSRF/session protections likely injected globally (not present in this partial).
- i18n filter registry providing `tr`.

## Integration Role
Minimal decision-capture UI partial used in proposal pages to collect a member’s vote in a backend-compatible format.

## Risks / Observations
- Hard dependency on exact decision strings introduces coupling between template and server parser.
- No visible client-side disable/debounce protection against accidental double submissions.
- Missing explicit CSRF field in this fragment means correctness relies on outer layout or middleware behavior.

## Study Notes
- When modifying vote options, update backend validation and any historical reporting logic in lockstep.
- Keep `value` attributes stable even if translated label wording changes.
