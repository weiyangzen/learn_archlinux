## CHUNK Notes — `sources/desktop/gnome-control-center/po/ckb.po` (bytes 0–262144)

### Purpose
- Kurdish (Sorani, `ckb`) localization catalog for GNOME Control Center.
- Maps English `msgid` UI strings to Sorani `msgstr` across many panels (Applications, Network, Power, Privacy, Users, Printers, etc.).
- Includes metadata used by gettext tooling (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms`, `Language`).

### Important symbols/configuration
- `msgid` / `msgstr`: core translation pairs.
- `msgctxt`: disambiguates same English text in different contexts (for example status labels and keybinding/search contexts).
- `#, c-format`: indicates format placeholders must be preserved (`%s`, `%d`, `%i`, etc.).
- `Plural-Forms: nplurals=2; plural=n != 1;`: defines Sorani plural rule.
- Source references (`#: panels/...`) tie each string to C, UI XML, desktop entry, or policy files.
- Translator comments include critical constraints:
  - Do not translate icon names.
  - Preserve semicolon-delimited search keywords.
  - Preserve markup/links (`<a href=...>`) and accelerator underscores (`_`).

### Dependencies and integration role
- Consumed by gettext/i18n build pipeline (PO -> MO) and loaded at runtime by `gnome-control-center`.
- Depends on stable source `msgid`s from C/GTK UI files and `.desktop` metadata.
- Integration-sensitive with GTK/Pango markup, keyboard accelerators, and format placeholders.

### Risks observed in this chunk
- Multiple untranslated entries (`msgstr ""`) remain; UI will fall back to English for those strings.
- Some “do not translate icon name” entries appear translated (for example icon-name-like tokens), which can break icon lookup/search behavior.
- Inconsistency risk in technical terminology (network/security/power terms) across panels.
- High breakage risk if translators alter placeholders, HTML-like tags, `%` formats, or semicolon search-token structure.
- Chunk ends mid-entry (partial file view), so validation must be done on full file before conclusions about completeness.

### Study notes
- Prioritize QA checks for:
  - `msgfmt --check` format/placeholder validity.
  - Accelerator collisions (`_`) in same dialog.
  - Icon-name and keyword-list compliance comments.
  - Consistency for repeated core terms (`Network`, `Privacy`, `Settings`, security states).
- Because this is chunk `1/2`, cross-check continuation chunk for plural blocks and unfinished entries before final localization assessment.
