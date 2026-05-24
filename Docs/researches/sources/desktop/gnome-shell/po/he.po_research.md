# Research: sources/desktop/gnome-shell/po/he.po

Source group: `group-010267-d220fcf1cda4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/he.po`

- **Purpose**
  - Hebrew (`he`) gettext catalog for GNOME Shell and related subprojects (core shell UI, GDM login, quick settings, screenshots, extensions app/tool, etc.).
  - Maps source `msgid` strings to Hebrew `msgstr` values used at runtime.

- **Important symbols / configuration**
  - Standard PO metadata header includes:
    - `Project-Id-Version: gnome-shell master`
    - `POT-Creation-Date: 2026-01-29`
    - `PO-Revision-Date: 2026-01-30`
    - `Language: he`
    - `Plural-Forms: nplurals=4; plural=(n==1 ? 0 : n==2 ? 1 : n>10 && n%10==0 ? 2 : 3);`
  - Uses gettext constructs heavily:
    - `msgctxt` for disambiguation (e.g., menu/search contexts)
    - `msgid_plural` + `msgstr[0..3]` for Hebrew plural handling
    - format flags like `javascript-format`, `c-format`, `no-c-format`
  - Contains many cross-file source references (`#:`) into `js/`, `src/`, `data/*.xml`, `gschema`, and subprojects.

- **Dependencies**
  - GNU gettext toolchain (`xgettext/msgfmt`) and GNOME i18n pipeline.
  - Runtime consumers across GNOME Shell JS/C components and extensions subprojects.
  - Correct interpolation contracts for `%s`, `%d`, time/date format tokens (`%H:%M`, `%OB`, etc.).

- **Integration role**
  - Central locale resource enabling Hebrew UX across shell flows:
    - system actions, auth/login dialogs, network/bluetooth, power/session dialogs, accessibility, screenshots/screencast, calendar/date/time, extensions management.
  - Also localizes CLI/help output for `subprojects/extensions-tool`.

- **Risks / quality concerns**
  - Mixed localization completeness: multiple entries remain untranslated (English copied into `msgstr`), especially technical schema/help text.
  - High placeholder risk surface: many formatted strings and plural forms can break UX if specifiers diverge from `msgid`.
  - Terminology consistency risk across modules (same concept translated differently in different areas).
  - Obsolete `#~` entries are large; safe for runtime but increase maintenance noise and review burden.

- **Study notes**
  - Prioritize audit of untranslated `msgstr` entries in schema/tooling sections.
  - Validate all format-bearing strings with `msgfmt --check-format`.
  - Spot-check Hebrew plural/dual correctness in time/count strings.
  - Review RTL punctuation and typography consistency (quotes, dashes, spacing around placeholders).

