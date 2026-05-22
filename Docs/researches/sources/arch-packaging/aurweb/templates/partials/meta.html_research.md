# Research: `sources/arch-packaging/aurweb/templates/partials/meta.html`

## Purpose
Defines document character encoding metadata for rendered pages.

## Important Symbols And Config
- Single tag: `<meta http-equiv="Content-Type" content="text/html; charset=UTF-8">`.

## Dependencies
- Included by `partials/head.html`.

## Integration Role
Provides consistent UTF-8 declaration in all pages via shared head include.

## Risks
- Uses legacy `http-equiv` form; modern HTML often uses `<meta charset="utf-8">`. Functional risk is low, but modernization consistency may matter.

## Study Notes
- Extremely stable partial with minimal maintenance surface.
