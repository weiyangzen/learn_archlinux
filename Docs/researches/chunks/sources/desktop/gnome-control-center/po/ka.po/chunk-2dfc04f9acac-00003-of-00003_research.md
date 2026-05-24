### `sources/desktop/gnome-control-center/po/ka.po` (chunk `...00003-of-00003`)

- **Purpose**
  - Georgian (`ka`) gettext catalog content for GNOME Control Center ecosystem strings.
  - This chunk is dominated by `#~` **obsolete entries** (historical translations retained for reference, usually not emitted into active `.mo` output).

- **Important symbols/configuration seen**
  - Gettext primitives: `msgid`, `msgstr`, `msgctxt`, `msgid_plural`, `msgstr[0]`, and flags like `#, c-format`.
  - Obsolete marker: `#~` on almost every entry, indicating removed/retired upstream source strings.
  - UI accelerator markers in strings (`_Alt`, `_Meta`, etc.) and inline markup (`<b>`, `<i>`, `<span ...>`).
  - Format placeholders (`%s`, `%d`, `%u`, date/time formats) that must remain structurally correct in translation.

- **Dependencies and coupling**
  - Depends on GNU gettext/intltool localization pipeline.
  - Historically coupled to many GNOME panels/features: keyboard, mouse, proxy, sound, window behavior, themes, screensaver, font viewer, accessibility (AccessX/XKB), display (XRandR), and old config stack references (e.g., GConf-era strings).

- **Integration role**
  - Serves as localization data consumed by build-time i18n tooling; runtime UI text comes from compiled catalogs.
  - In this chunk specifically, entries mostly act as translation memory/history rather than active runtime strings due to obsolescence.

- **Risks**
  - Placeholder/markup drift risk if obsolete strings are ever restored without validation.
  - Accelerator conflicts or malformed mnemonic underscores can break keyboard navigation.
  - Technical staleness: references to deprecated components (GConf, old sound daemons, legacy GNOME apps) may confuse maintainers if reintroduced.
  - Quality inconsistencies visible in old text (typos/terminology variance) suggest legacy translation debt.

- **Study notes**
  - Treat this chunk as **historical tail content**, not a clean view of current live localization coverage.
  - For active-l10n assessment, inspect non-`#~` entries and compare against current POT.
  - Validate with `msgfmt --check` and run placeholder/mnemonic QA before any reactivation of retired strings.
