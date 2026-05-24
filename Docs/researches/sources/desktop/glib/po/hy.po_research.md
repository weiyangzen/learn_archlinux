# Research: sources/desktop/glib/po/hy.po

Source group: `group-009946-4f52c440d6aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/hy.po`

- **Purpose**: Armenian (`hy`) gettext catalog for GLib/GIO user-facing strings (errors, CLI help, diagnostics, date/time labels). It localizes `msgid` English strings into Armenian `msgstr`.
- **Important symbols/configuration**:
  - PO header metadata: `Project-Id-Version`, bug-report URL, revision/translator fields, charset UTF-8.
  - `Language: hy` and `Plural-Forms: nplurals=2; plural=n > 1;` drive plural selection.
  - Standard gettext constructs appear throughout: `msgid`, `msgstr`, `msgctxt`, `msgid_plural`, `msgstr[0/1]`.
  - Flags like `#, c-format` indicate printf-style placeholder constraints.
  - `#, fuzzy` marks uncertain/outdated translations; `#~` marks obsolete entries.
- **Dependencies**:
  - GNU gettext toolchain/runtime locale loading (`.po` -> compiled `.mo`).
  - GLib/GIO source string keys referenced by comments (e.g., `../glib/gfileutils.c`, `../gio/gdbusmessage.c`), requiring exact msgid matching.
- **Integration role**:
  - Provides Armenian localization for a broad cross-section of GLib subsystems: file I/O, encoding, regex, markup parsing, process spawning, D-Bus, sockets, GSettings tools, etc.
  - Influences both library-emitted errors and command-line utility output (e.g., `gdbus-tool`, `gsettings-tool`, `glib-compile-schemas`).
- **Risks / quality concerns**:
  - Many untranslated strings remain (`msgstr ""`), especially newer or context-heavy entries.
  - `fuzzy` entries may be semantically outdated.
  - Placeholder integrity risk in translated `c-format` strings (`%s`, `%d`, `%lu`) can cause runtime formatting issues if mismatched.
  - Terminology/style inconsistency likely due to mixed translation ages (header dates around 2010–2011) and partial updates.
- **Study notes**:
  - Prioritize QA on `c-format` and pluralized entries first (high breakage impact).
  - Audit empty/fuzzy entries by subsystem priority (CLI tools and high-frequency GLib errors first).
  - Validate locale output paths for `msgctxt` date/time strings (`AM/PM`, format patterns), since some are untranslated or customized.

