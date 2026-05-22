# Research: `sources/arch-packaging/aurweb/templates/partials/layout.html`

## Purpose
Top-level HTML document wrapper for pages using aurweb partial composition.

## Important Symbols And Config
- Declares XHTML-style `<html>` attributes:
- `xml:lang="{{ language }}"`
- `lang="{{ language }}"`
- Conditional `dir="rtl"` when `rtl` is true.
- Includes `partials/head.html`.
- Includes `partials/navbar.html`.
- Extends `partials/body.html` inside `<body>`.

## Dependencies
- Context variables: `language`, `rtl`.
- Requires compatible inheritance usage with downstream templates and body block definitions.

## Integration Role
Defines global document shell and language directionality baseline for all composed pages.

## Risks
- Mixing `include navbar` with `extends body` is an uncommon pattern and can be fragile if inheritance assumptions change.
- XHTML namespace usage may surprise tooling expecting HTML5-only conventions.

## Study Notes
- Explicit RTL handling at document root ensures bidi layout support can be toggled centrally.
