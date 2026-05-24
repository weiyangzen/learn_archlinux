## CHUNK Notes — `sources/desktop/gnome-control-center/po/ca.po` (bytes `262144-331775`)

### Purpose
This chunk is Catalan (`ca`) localization data for GNOME Control Center, covering strings for multiple panels: **Users**, **Universal Access**, **Wacom**, **Wellbeing**, **WWAN/Mobile Network**, **Shell**, and some **gvc** audio strings.  
It maps English `msgid` UI text to Catalan `msgstr`, including runtime errors, labels, help text, search keywords, and accessibility descriptions.

### Important symbols/configuration
- `msgid` / `msgstr`: source string to translated string mapping.
- `msgctxt`: disambiguation for same English text in different UI contexts (for example password mode, cursor size, shortcuts dialog).
- `msgid_plural` + `msgstr[0]` / `msgstr[1]`: plural handling (critical in counts like tries, pixels, inputs/outputs).
- `#, c-format`: format placeholders (`%s`, `%d`, `%u`, `%ld`) must remain compatible with caller code.
- Source references (`#:`) point to `.c`, `.blp`, `.desktop.in`, `.gschema.xml`, policy files, etc., showing where each string is consumed.
- Obsolete entries (`#~`) at end indicate removed/legacy strings retained for translation history.

### Dependencies
- GNU gettext toolchain and runtime i18n loading in GNOME.
- Caller-side format expectations in C code (GLib/GNOME stack).
- UI definition files (`.blp`) and desktop metadata/search keywords (`.desktop.in`) depend on these translations for discoverability and UX.

### Integration role
- Provides user-facing Catalan text across major settings workflows:
  - Account/domain join/login/password validation.
  - Accessibility toggles and detailed assistive controls.
  - Graphics tablet mapping/calibration/stylus actions.
  - Screen time and wellbeing reminders/statistics.
  - Cellular/SIM/APN/network mode management.
  - Shell app labels, warnings, CLI options, and shortcuts.
- Also localizes search-term synonym lists in desktop entries, affecting Settings panel search results.

### Risks
- Placeholder integrity risk: any `%` token mismatch can break runtime formatting or show incorrect messages.
- Accelerator-key risk: translated mnemonics (`_`, sometimes in compound labels) can collide within the same dialog.
- Plural correctness risk: Catalan plural branches must align with expected numeric behavior.
- Markup/semantic risk: strings containing markup-like text (`<b>Error:</b>`) and punctuation/ellipsis need exact preservation.
- Search-term quality risk: poor keyword translation reduces panel discoverability.
- Cross-panel consistency risk: repeated terms (e.g., unlock, network mode, zoom) may drift stylistically.

### Study notes
- This chunk is translation-heavy but also reveals feature surface area and error paths in corresponding modules.
- The most fragile entries are `c-format` and pluralized strings; these are high-priority for translation QA.
- Obsolete `#~` messages suggest recent UI evolution (for example older accessibility/network wording), useful for change-history tracing but not active at runtime.
