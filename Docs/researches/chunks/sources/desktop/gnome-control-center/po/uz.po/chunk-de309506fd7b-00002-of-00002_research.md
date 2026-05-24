## [sources/desktop/gnome-control-center/po/uz.po](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/po/uz.po) (chunk `de309506fd7b-00002-of-00002`)

**Purpose**
- Uzbek (`uz`) gettext catalog entries for GNOME Control Center UI, errors, accessibility text, desktop metadata, and shell strings.
- This chunk is the later portion of the file and includes active strings plus many obsolete (`#~`) historical translations.

**Important symbols/configuration**
- Core gettext constructs: `msgid`, `msgstr`, `msgctxt`, `msgid_plural` + `msgstr[n]`, `#, c-format`, `#, fuzzy`, source refs (`#:`), translator comments.
- Search keyword entries in `.desktop.in` explicitly require semicolon-delimited term lists ending with `;` (critical for Settings search discoverability).
- Multiple domain-specific contexts appear:
  - Users/password policy hints (`panels/system/users/*`)
  - Universal Access (`cc-ua-*`)
  - Wacom tablet/stylus UI
  - Wellbeing/screen-time labels and accessibility descriptions
  - WWAN modem/SIM/network mode and error taxonomy
  - Shell/app metadata and CLI option descriptions
  - GVC mixer labels (`subprojects/gvc/*`)

**Dependencies**
- Gettext/i18n pipeline in GNOME build/runtime.
- String consumers across GTK/libadwaita UI definitions (`.blp`), C sources, desktop metadata (`.desktop.in`), GSettings schema (`.gschema.xml`), and policy files.
- Formatting correctness depends on placeholders and plural forms matching upstream source strings.

**Integration role**
- Directly drives end-user language experience in GNOME Settings for Uzbek locale.
- Supports critical flows: authentication/password changes, accessibility options, hardware setup (Wacom/WWAN), and wellbeing controls.
- Also impacts search indexing in Settings panels via translated keyword lists.

**Risks observed in this chunk**
- `#, fuzzy` entries indicate potentially unreviewed translations.
- Potential semantic/quality issues visible in-place (examples): awkward or inconsistent wording, duplicated terms, and at least one likely mistranslation (`"No Data"` mapped to a long unrelated phrase).
- Search-term strings show possible token quality issues (misspacing/typos like split words), which can degrade panel search behavior.
- Placeholder/plural safety risk in any edited `c-format` or `msgid_plural` entries if token counts/order diverge from source.
- Obsolete `#~` block is large; not runtime-active but increases maintenance noise and review overhead.

**Study notes**
- Prioritize QA pass on:
  - All `fuzzy` entries.
  - `.desktop` keyword term lists (semicolon discipline + meaningful Uzbek search terms).
  - High-impact auth/network/error strings (users + WWAN).
  - Accessibility and wellbeing phrasing for clarity and consistency.
- Validate placeholder fidelity (`%s`, `%d`, `%u`, positional forms like `%1$u`) and plural handling before shipping locale updates.

