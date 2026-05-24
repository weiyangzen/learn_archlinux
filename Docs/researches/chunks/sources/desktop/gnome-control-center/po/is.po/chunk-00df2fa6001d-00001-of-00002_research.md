## `sources/desktop/gnome-control-center/po/is.po` (chunk 1 of 2)

### Purpose
Icelandic (`is`) gettext catalog for **GNOME Control Center** UI strings.  
This chunk contains translated strings for many panels (Applications, Background, Bluetooth, Camera, Color, Date & Time, Network, Power, Printers, Users, etc.), plus localization metadata.

### Important symbols/configuration
- `msgid` / `msgstr`: source string to Icelandic translation mapping.
- Header metadata:
  - `Language: is`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date`, `PO-Revision-Date`, translator/team fields.
- Plurals: `msgid_plural` with `msgstr[0]` / `msgstr[1]`.
- Context disambiguation: `msgctxt` (same English word, different UI meaning).
- Format safety markers: `#, c-format` (must preserve `%s`, `%d`, etc.).
- UI semantics embedded in strings:
  - Mnemonics via `_` (keyboard accelerators).
  - Markup via `<b>`, `<a href=...>`, `&amp;`.

### Dependencies and integration role
- Consumed by gettext/libintl at build/runtime of `gnome-control-center`.
- References like `#: panels/...` map each translation to C/GTK UI sources.
- Integrates directly into panel UX; translation quality impacts system settings usability and trust (especially security/privacy/power/network panels).

### Risks observed in this chunk
- Untranslated entries exist (`msgstr ""`) in security-related text (notably firmware/secure-boot sections), causing English fallback or inconsistent locale UX.
- `#, fuzzy` markers appear on multiple strings, indicating uncertain/outdated translations.
- Header contains likely typo key `PPlural-Forms` plus valid `Plural-Forms`; unknown keys are ignored, but this suggests catalog hygiene issues.
- Potential semantic mismatch spotted: `"20 minutes"` translated as `"40 mínútur"` in automatic suspend options.
- Placeholder/markup/mnemonic integrity must be preserved; any mismatch can break rendering, accelerators, or runtime formatting.
- Chunk is partial (file continues), so completeness and consistency must be validated against the full PO.

### Study notes
- Treat this file as a high-impact UX/security localization artifact, not just copy text.
- Prioritize checks for:
  - `fuzzy` and empty `msgstr`.
  - `%` placeholder parity.
  - mnemonic collisions (`_`).
  - markup validity.
- Validate with gettext tooling (`msgfmt --check --check-format`) and compare against current POT to catch drift.
