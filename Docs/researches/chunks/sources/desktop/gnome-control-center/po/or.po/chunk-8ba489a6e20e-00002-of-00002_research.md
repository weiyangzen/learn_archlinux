## `sources/desktop/gnome-control-center/po/or.po` (chunk 2/2)

### Purpose
- Odia (`or`) localization catalog for GNOME Control Center UI text.
- This chunk is the latter half of the file, covering:
  - Active strings for Wacom/tablet panels and shell/app UI.
  - A large block of obsolete historical translations (`#~`), kept for translator history/reference.

### Important symbols/configuration
- `msgid` / `msgstr`: source string to translated string mapping.
- `msgctxt`: disambiguation for identical English strings in different UI contexts (e.g., Wacom action/category labels).
- `#, c-format`: format-string entries requiring placeholder fidelity (`%d`, `%s`).
- `msgid_plural` + `msgstr[0]`, `msgstr[1]`: plural handling entries appear in obsolete section.
- Source references (`#:`) map strings to code/UI files (e.g., `panels/wacom/*`, `shell/cc-application.c`).
- `#~`: obsolete/deprecated entries no longer in current template.
- `#, fuzzy`: uncertain/outdated translation markers in obsolete entries.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgfmt`, merge/update workflow).
- GNOME Control Center modules referenced in comments (Wacom panel, shell, desktop metadata).
- Runtime locale loading in GNOME/GLib stack.

### Integration role
- Provides localized labels, actions, and CLI help text shown by GNOME Settings when locale is Odia.
- Wacom-related translations here integrate directly with tablet mapping/calibration/button assignment UI.
- Shell/app strings integrate with panel listing, categories, and command-line help.

### Risks
- Placeholder or formatting mismatch in `c-format` entries can cause runtime formatting issues.
- Context-sensitive terms (button names, gestures, “Backspace”, monitor mapping) can become semantically inconsistent if edited without `msgctxt` awareness.
- Obsolete (`#~`) entries can mislead maintainers if mistaken for active strings.
- Mixed historical terminology/style in old entries may reduce consistency if reintroduced manually.

### Study notes
- Treat this as a **partial view**: header metadata (plural rules, charset, translator info) is likely in chunk 1 and should be checked before validation work.
- For QA, prioritize:
  - Active non-`#~` entries with `c-format`.
  - UI-critical Wacom actions and shell CLI/help text.
  - Preservation of punctuation/ellipsis/shortcut semantics used by GTK/GNOME UI.
