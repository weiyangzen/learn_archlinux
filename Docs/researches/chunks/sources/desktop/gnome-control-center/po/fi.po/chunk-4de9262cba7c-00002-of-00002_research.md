## CHUNK Notes — `sources/desktop/gnome-control-center/po/fi.po` (bytes 262144–422808)

### Purpose
This chunk is Finnish (`fi`) localization data for GNOME Control Center, covering many panels and shell strings. It maps English `msgid` UI text to Finnish `msgstr`, including active strings and a large set of obsolete historical entries (`#~`).

### Important symbols/configuration
- `msgid` / `msgstr`: source-to-translation mapping.
- `msgctxt`: disambiguation for identical English strings used in different contexts (for example password hints, network mode labels).
- `msgid_plural` + indexed `msgstr[n]`: plural handling (critical for counts like tries, pixels, inputs/outputs).
- `#, c-format`: translated string must preserve format placeholders (`%s`, `%d`, `%u`, `%ld`, positional forms like `%1$u`).
- `#:` source references (for example `panels/...c`, `.blp`, `.desktop.in`, `.gschema.xml`) tie each string to code/UI schema origin.
- Translator instructions in comments:
  - Do not localize semicolons in search keyword lists.
  - Keep required trailing semicolon in desktop search terms.

### Dependencies
- GNU gettext/PO toolchain for extraction, merge, compile (`.po` -> `.mo`).
- GNOME Settings modules referenced in this chunk:
  - Users, Universal Access, Wacom, Wellbeing, WWAN, Shell, and GVC subproject audio strings.
- Build/runtime integration depends on matching source string keys and locale loading in GNOME Control Center.

### Integration role
This chunk provides runtime Finnish UI/UX text for:
- Security-sensitive flows (password change errors, SIM unlock, auth failures).
- Accessibility configuration (seeing/hearing/typing/zoom options).
- Hardware/network panels (Wacom mapping, WWAN mode/APN/SIM lock).
- App shell metadata/help/search discoverability (`.desktop` search terms, appdata, gschema descriptions).
- Week/time/statistics language in Wellbeing panel.

### Risks
- Placeholder integrity risk in `c-format` entries (wrong order/type breaks runtime messages).
- Plural correctness risk in Finnish if forms are mismatched.
- Search discoverability risk if keyword lists break required semicolon format.
- Context collision risk if `msgctxt` is dropped/changed.
- Quality drift risk from very large obsolete block (`#~`) masking active-string review focus.
- Terminology consistency risk across technical domains (WWAN/SIM/auth/accessibility wording).

### Study notes
- Treat this as a high-coverage locale surface: one file touches many subsystems, so translation QA here has broad UI impact.
- Prioritize validation of:
  - `c-format` strings,
  - plural entries,
  - security/auth wording clarity,
  - desktop search-term formatting constraints.
- Obsolete entries are useful for historical feature tracing, but should be excluded from active QA metrics unless reintroduced.
