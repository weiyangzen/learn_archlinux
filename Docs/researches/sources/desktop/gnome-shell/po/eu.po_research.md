# Research: sources/desktop/gnome-shell/po/eu.po

Source group: `group-010261-3b3f028dcd2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/eu.po`

- **Purpose**
  - Basque (`eu`) gettext catalog for GNOME Shell and related subprojects.
  - Maps English `msgid` UI/runtime strings to Basque `msgstr` across shell UI, login/auth flows, settings schemas, notifications, extensions app/tool, and audio control.

- **Important symbols/configuration**
  - Header metadata is current to early 2026 (`POT-Creation-Date: 2026-02-04`, `PO-Revision-Date: 2026-02-16`), with active translator history.
  - `Plural-Forms: nplurals=2; plural=(n != 1);` controls all pluralized entries.
  - Uses context and format flags heavily:
    - `msgctxt` for disambiguation (for example `search-result`, `title`, `button`, calendar contexts).
    - `#, javascript-format`, `#, c-format`, `#, no-c-format`, `#, no-javascript-format` for placeholder handling.
    - `msgid_plural`/`msgstr[0..1]` for quantity-sensitive strings.
  - Source references span many domains:
    - `data/*.xml`, `org.gnome.shell.gschema.xml.in` (keybindings/settings text).
    - `js/ui/*`, `js/gdm/*`, `js/misc/*` (core shell JS UI).
    - `src/*.c`, `src/st/*.c` (C-side shell/runtime messages).
    - `subprojects/extensions-app`, `subprojects/extensions-tool`, `subprojects/gvc`.
  - Contains obsolete historical entries (`#~`) preserved for translation history.

- **Dependencies**
  - GNU gettext toolchain/runtime for loading and resolving translations.
  - String extraction/update pipeline from GNOME Shell JS/C/XML/schema sources.
  - Correct runtime interpolation by GLib/printf/strftime-style formatters.

- **Integration role**
  - User-facing localization layer for Basque across almost all shell surfaces:
    - Session/login/authentication, network, power, accessibility, screenshots/screencasts, calendar/time, notifications.
    - Extensions management UI and CLI (`extensions-app` + `extensions-tool`).
  - Also localizes help/labels for configuration schemas, so this affects both UI copy and settings descriptions shown by tooling.

- **Risks**
  - Format-token mismatches can break rendering or cause runtime warnings (`%s`, `%d`, `%H:%M`, etc.).
  - Context-sensitive words may regress if `msgctxt` is lost or changed upstream.
  - Large cross-module scope increases churn risk when upstream strings change.
  - Visible quality issues/typos in some entries suggest potential QA debt (for example inconsistent wording or spelling anomalies), which can reduce UX clarity.
  - Obsolete (`#~`) entries can hide drift if maintainers assume they are still active.

- **Study notes**
  - High-value verification path: strict format checks (`msgfmt -c`) and placeholder parity review.
  - Prioritize QA on security/authentication prompts, power/session actions, and extension-management warnings (high impact strings).
  - Track schema/keybinding strings carefully; they are easy to miss in functional testing but heavily user-visible in settings/help surfaces.

