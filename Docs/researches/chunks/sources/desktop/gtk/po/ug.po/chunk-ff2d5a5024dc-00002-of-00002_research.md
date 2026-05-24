## CHUNK Research Notes: `sources/desktop/gtk/po/ug.po` (chunk `00002/00002`)

### Purpose (observed in this chunk)
This tail chunk is a Uyghur GNU gettext PO catalog segment for GTK UI text, mostly **obsolete entries** (`#~`) covering legacy stock labels, parser/runtime errors, printing/file chooser strings, input method names, and bidi/typography control labels.

### Important symbols and configuration
- `#~ msgid` / `#~ msgstr`: obsolete translations retained for history/merge reference.
- `msgctxt`: disambiguates same English source text by domain (e.g., `"Stock label"`, `"switch"`, `"paper size"`, `"volume percentage"`).
- `#, c-format`: format-checked strings requiring placeholder fidelity (e.g., `%s`, `%d %%`).
- Mnemonic markers in UI labels: `_` in `msgid` and mirrored markers in `msgstr`.
- Includes technical UI domains:
  - Text markup/serialization diagnostics (`<%s>`, attributes, malformed serialized data).
  - Bidi control names (`LRE/RLE/LRO/RLO/PDF/ZWS/ZWJ/ZWNJ`).
  - Printing/status/messages, paper-size labels, path/file/image/icon load errors.

### Dependencies and integration role
- Consumed by GTK i18n pipeline (gettext/libintl) during locale build/runtime selection.
- Tied to GTK subsystems via source strings: text buffer markup parser, printing backend/UI, file chooser/completion, icon/theme loading, and generic stock-action labels.
- `c-format` entries implicitly depend on call sites passing correctly typed/ordered arguments.

### Risks and maintenance concerns
- High placeholder risk in translated diagnostics (`%s`, `%d`, escaped `%%`) if changed incorrectly.
- Mnemonic/accelerator collisions or broken mnemonics in RTL locale if underscore placement drifts.
- Because entries are obsolete, they may mask string churn history and create confusion during msgmerge reviews.
- Mixed technical tokens (`<tag>`, IDs, protocol/path text, control-code abbreviations) are error-prone for translators.

### Study notes
- Treat this chunk as historical/legacy-heavy due to pervasive `#~`; verify in the full file which strings are still active.
- For future QA, prioritize checks on:
  - `c-format` validation,
  - mnemonic uniqueness/usability,
  - XML/tag-like diagnostic string integrity,
  - bidi control term consistency across locales.
