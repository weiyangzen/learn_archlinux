## CHUNK: `sources/desktop/gnome-control-center/po/uz.po` (bytes 0–262144)

### Purpose
This is the Uzbek (`uz`) gettext catalog for GNOME Control Center. It maps English UI/source strings (`msgid`) to Uzbek translations (`msgstr`) used across many settings panels (Apps, Network, Privacy, Power, Users, etc.).

### Important symbols and configuration
- PO header defines localization metadata and behavior:
  - `Language: uz`
  - `POT-Creation-Date: 2025-10-08`
  - `PO-Revision-Date: 2025-10-13`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Core gettext constructs present:
  - `msgid` / `msgstr`
  - `msgid_plural` with `msgstr[0]` / `msgstr[1]`
  - `msgctxt` for disambiguation
  - `#, c-format` for printf-style placeholders
  - `#, fuzzy` markers (translation needs review)
- Source references (`#:`) point to GNOME UI and C sources (`.blp`, `.ui`, `.c`), showing where each string is consumed.
- UI mnemonic markers (`_`) and escaped markup/entities (`<a>`, `<b>`, `&amp;`) are part of translatable content and must stay structurally valid.

### Dependencies
- Depends on GNU gettext tooling and GNOME i18n integration in build/runtime.
- Tied to upstream source strings in GNOME Control Center panels; any source-string change invalidates or obsoletes matching entries.
- Formatting/runtime safety depends on correct preservation of placeholders and markup in translations.

### Integration role
- Provides Uzbek UI text for a very broad swath of Settings functionality.
- Acts as a cross-module localization layer: one file centralizes text for many independent panels and dialogs.
- Directly affects UX quality, clarity, and accessibility for Uzbek-speaking users.

### Risks observed in this chunk
- Some untranslated entries remain (`msgstr ""`), e.g. strings like “System Bus”, “Session Bus”.
- Multiple `fuzzy` entries indicate incomplete/low-confidence translations.
- Apparent mistranslations/garbled text exist in several lines, including:
  - Semantic drift (text meaning diverges from original).
  - Placeholder-sensitive strings that could break if `%` tokens/order are altered.
  - Potential mnemonic conflicts or awkward `_` usage.
  - Markup/entity handling risk in strings with HTML-like tags and `&amp;`.
- Inconsistent terminology across repeated concepts (security/network/UI actions) may reduce UX consistency.

### Study notes
- Prioritize QA on:
  - `fuzzy` entries
  - empty `msgstr`
  - all `c-format` and reordered placeholders (`%1$s`, `%d`, etc.)
  - strings with markup (`<a>`, `<b>`) and mnemonics (`_`)
- Run automated checks (`msgfmt --check`) plus in-app UI review for truncation, accelerator collisions, and context accuracy.
- This is chunk `1/2`; final quality assessment should be completed after reviewing the remaining portion of the same file.
