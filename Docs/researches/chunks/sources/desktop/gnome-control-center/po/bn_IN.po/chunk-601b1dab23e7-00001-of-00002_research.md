## File: `sources/desktop/gnome-control-center/po/bn_IN.po` (CHUNK `00001-of-00002`)

### Purpose
This is the Bengali (India) gettext catalog for GNOME Control Center UI text.  
It maps English `msgid` strings to Bengali `msgstr` translations used across many panels (Applications, Background, Bluetooth, Camera, Color, Date & Time, Network, Power, Printers, Region, Sharing, Sound, Thunderbolt, etc.).

### Important symbols / configuration
- PO header metadata:
  - `Language: bn_IN`
  - `Plural-Forms: nplurals=2; plural=(n != 1)`
  - `POT-Creation-Date: 2020-09-25`
  - `PO-Revision-Date: 2020-10-11`
  - `X-DamnedLies-Scope: partial`
- Location comments (`#: path:line`) bind each string to code/UI definitions.
- `#, c-format` entries require preserving placeholders like `%s`, `%d`, `%i`, `%:::z`.
- `msgctxt` disambiguates same English text in different contexts (e.g., security/type/status labels).
- Markup-bearing strings (`<a href=...>`, `<b>...</b>`) must keep valid markup.
- Mnemonic markers (`_` in labels like `_Cancel`, `_Add`) are part of accelerator behavior.

### Dependencies
- GNU gettext tooling and runtime localization loader.
- GNOME Control Center source/UI resources (`.c`, `.ui`, `.desktop.in.in`, policy files) referenced in comments.
- Correct runtime handling of GTK mnemonics, Pango markup, and plural resolution.

### Integration role
This file is the locale layer between core control-center logic and Bengali-speaking users.  
It localizes panel labels, dialog text, permissions wording, network/security states, printer errors, and policy prompts, directly affecting usability and safety comprehension.

### Risks in this chunk
- Mixed provenance (`auto translated`, copied TM strings) suggests terminology inconsistency risk.
- Placeholder/markup breakage risk in `c-format` and anchor-tag strings.
- Mnemonic collisions or misplaced `_` can break keyboard shortcuts.
- Some translations appear stylistically uneven; sensitive/security strings may lose precision.
- This is only chunk 1/2 and ends mid-entry (`"Dire..."`), so full-file consistency cannot be concluded yet.

### Study notes
- Prioritize review of:
  - `c-format` entries
  - pluralized `msgid/msgid_plural`
  - `msgctxt` variants
  - markup-containing strings
  - security/privacy/network/printer error wording
- Use source references in comments to validate UI context before changing terms.
- After chunk 2 review, run gettext checks (`msgfmt --check`) and accelerator conflict checks across the full PO.
