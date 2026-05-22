# Research: `sources/base-system/bash/po/en@boldquot.header`

## Purpose
This header file documents the quotation-conversion semantics used by the `en@boldquot` translation catalog. It explains how ASCII quote placeholder characters are transformed into typographic Unicode quotes, and that quoted content should be displayed in bold using VT100/XTerm escape sequences.

## Important symbols/config
- Defines ASCII placeholder inputs used in msgids:
- `` ` `` (grave accent, `0x60`)
- `'` (apostrophe, `0x27`)
- `"` (double quote, `0x22`)
- Defines output quote mappings:
- Single quotes map to U+2018 / U+2019.
- Double-quote pairs map to U+201C / U+201D.
- Documents rendering fallbacks by terminal encoding:
- UTF-8: typographic quotes render as intended.
- ISO-8859-1 / ASCII: transliteration fallback behavior.
- Adds style contract: text inside quotation marks is shown in bold (VT100/XTerm escape assumption).
- External reference included for quote conventions: `http://www.cl.cam.ac.uk/~mgk25/ucs/quotes.html`.

## Dependencies
- Conceptually coupled to gettext catalog content for `en@boldquot`.
- Depends on terminal emulator behavior and charset conversion (`iconv`/glibc/libiconv) for fallback output.
- Used in the PO build/customization process with neighboring scripts/assets in `po/`.

## Integration role
- Acts as a human-readable spec/commentary layer for how the `en@boldquot` locale behaves.
- Supports maintainers generating or validating `en@boldquot.po`/`.gmo` so quote styling stays consistent.
- Helps explain why this locale variant differs from plain `en@quot` and default English outputs.

## Risks
- Behavior assumptions are terminal-era specific (VT100/XTerm); modern terminals usually comply but not guaranteed.
- If tooling or translators ignore this guidance, quote style or bolding behavior can silently regress.
- Contains reference to HTTP documentation; external link availability is not guaranteed long-term.

## Study notes
Treat this file as normative design intent for the `en@boldquot` variant. Any changes to quote-processing scripts/catalog entries should be validated against the mappings and fallback behavior described here.
