## `sources/desktop/gnome-control-center/po/nl.po` (chunk `00002-of-00002`)

### Purpose
Dutch (`nl`) localization catalog for GNOME Control Center, covering active UI strings and many obsolete (`#~`) legacy strings. This chunk is the latter half of the file and spans panels like **Users**, **Universal Access**, **Wacom**, **Wellbeing**, **WWAN**, and **shell/app metadata**.

### Important symbols / configuration
- `msgid` / `msgstr`: source English to Dutch translations.
- `msgctxt`: disambiguation for same English text in different contexts (for example password mode, cursor size, network mode, shortcut dialog context).
- `msgid_plural` with `msgstr[0]/msgstr[1]`: plural handling (for tries left, pixel(s), inputs/outputs).
- Source references (`#: panels/...`) map each string to code or UI blueprint origin (`.c`, `.blp`, `.desktop.in`, `.gschema.xml`, `.policy.in`).
- Translator rule-bearing strings appear (for example desktop search keywords requiring semicolon format and mandatory trailing `;`).
- Obsolete translations are preserved as `#~` entries, indicating removed/renamed upstream strings retained for translation history.

### Dependencies
- GNU gettext tooling and PO-format parsing.
- GNOME build/i18n pipeline that extracts strings from:
  - C sources
  - Blueprint UI files (`.blp`)
  - Desktop entries (`.desktop.in`)
  - GSettings schemas (`.gschema.xml`)
  - Policy/AppStream metadata

### Integration role
- Provides runtime Dutch UI text across multiple settings panels.
- Affects accessibility-critical messaging (password hints/errors, assistive tech labels, screen-time descriptions, SIM unlock flows).
- Supports search discoverability via localized keyword lists in desktop files.

### Risks / quality concerns visible in chunk
- High regression surface: one PO file spans many subsystems; accidental edits can break unrelated panel UX text.
- Format-sensitive entries must be preserved exactly:
  - printf placeholders (`%s`, `%u`, `%d`, positional `%1$u`)
  - strftime/date formats
  - punctuation/ellipsis and quote styles
  - semicolon-delimited search tokens
- Plural/context mismatches can produce incorrect or ambiguous UI text.
- Obsolete (`#~`) content may cause reviewer confusion if mixed with active translation updates.

### Study notes
- Treat this file as localization data, not logic; behavior is determined in referenced source files.
- For functional investigations, follow `#:` references to panel code paths (especially `users`, `universal-access`, `wwan`, `wellbeing`).
- For translation QA, prioritize:
  - placeholder parity checks
  - plural-form correctness
  - search keyword tokenization rules
  - consistency of accessibility/security terminology across panels.
