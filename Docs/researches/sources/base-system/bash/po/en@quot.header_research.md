# Research: sources/base-system/bash/po/en@quot.header

## Purpose
`en@quot.header` documents the intended behavior of the `en@quot` catalog: it defines how ASCII placeholder quote characters should be mapped to Unicode typographic quotation marks in translated output.

## Important Symbols / Config
- Size: `1203` bytes.
- Plain ASCII explanatory header (comment-style text).
- Key mappings described:
  - `` ` `` (0x60) and `'` (0x27) map to left/right single quotation marks (`U+2018` / `U+2019`).
  - Paired `"` (0x22) maps to left/right double quotation marks (`U+201C` / `U+201D`).
- Notes reference display/transliteration behavior across UTF-8, ISO-8859-1, and ASCII terminals.

## Dependencies
- Depends conceptually on gettext PO/MO generation flow (header comments usually prepend PO content).
- Depends on terminal encoding and iconv implementation details for final rendered glyphs.
- References external quote-shape rationale URL in comments (informational, not runtime dependency).

## Integration Role
- Serves as human-readable specification/context for translators and maintainers of the `en@quot` locale.
- Explains why ASCII-safe msgids are used and how quote substitution should appear after localization.
- Provides guardrails for maintaining consistency between source translation intent and compiled catalog behavior.

## Risks
- If maintainers edit catalog content without preserving these rules, quote rendering can regress or become inconsistent across locales.
- Terminal transcoding differences can still produce fallback glyphs, potentially surprising users despite correct catalog data.
- Header is documentation-only; no enforcement mechanism exists unless covered by tests/tooling.

## Study Notes
- The file is concise but critical: it captures design intent behind `en@quot` rather than executable logic.
- It should be read together with the compiled catalog and any source `.po` to validate quote behavior end-to-end.
- Useful as a localization review checklist when auditing punctuation/typography in shell diagnostics.
