# Research: sources/desktop/gnome-shell/po/fo.po

Source group: `group-010263-ae0d2ed55085`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/fi.po`

- **Purpose**: Finnish gettext catalog for GNOME Shell UI/runtime strings across core shell, GDM login flow, quick settings, notifications, screenshot/screencast UI, accessibility, networking, and extensions app/tool subprojects.
- **Important symbols/configuration**:
  - Header shows active maintenance and recent sync: `POT-Creation-Date: 2026-02-17`, `PO-Revision-Date: 2026-02-18`.
  - Locale rules: `Language: fi`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Uses gettext features heavily: `msgctxt`, plural pairs (`msgid_plural` + `msgstr[0/1]`), and format flags (`javascript-format`, `c-format`, `no-c-format`).
  - Contains `#, fuzzy` entries and some empty `msgstr ""` values, signaling untranslated or review-needed strings.
  - Includes many `#~` obsolete entries (historical strings retained by gettext tooling).
- **Dependencies**:
  - Bound directly to source references in `data/*.xml`, `data/*.gschema.xml.in`, `js/ui/*.js`, `js/gdm/*.js`, `src/*.c`, and `subprojects/extensions-*`, `subprojects/gvc/*`.
  - Depends on gettext/msgfmt validation and GNOME i18n extraction/update workflow.
- **Integration role**:
  - Runtime localization layer for Finnish users; if keys match, shell components render Finnish text, otherwise fallback to English originals.
  - Also localizes extension-management UX and CLI messages (`extensions-tool`).
- **Risks**:
  - Fuzzy/untranslated strings can cause mixed-language UX.
  - Placeholder-sensitive strings (`%s`, `%d`, `%H:%M`, `%OB`) can break at runtime if altered incorrectly.
  - Some plural translations still contain English in `msgstr[1]` (e.g., break-related messages), indicating incomplete QA.
- **Study notes**:
  - Prioritize QA on `#, fuzzy` + empty `msgstr`.
  - Run `msgfmt --check` and placeholder-focused review for `javascript-format`/`c-format`.
  - Verify date/time format choices and typography consistency (e.g., `:` vs `∶`) against GNOME locale expectations.

## FILE: `sources/desktop/gnome-shell/po/fo.po`

- **Purpose**: Faroese gettext catalog for GNOME Shell; appears early-stage/partial translation set for a GNOME 46-era template.
- **Important symbols/configuration**:
  - Header indicates older template baseline: `POT-Creation-Date: 2024-09-19`, with many untranslated entries.
  - Locale rules: `Language: fo`, `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Same gettext mechanics as other GNOME catalogs (`msgctxt`, plural blocks, format flags), but coverage is sparse.
  - Large number of `msgstr ""` entries; a few translated strings exist (e.g., `System`, some app-switch and date strings).
  - Contains `#, fuzzy` marker and translator notes/comments, including non-Faroese comment text, suggesting mixed provenance/review status.
- **Dependencies**:
  - Same GNOME Shell source domains as `fi.po`: schemas, JS UI, C core, and extensions subprojects.
  - Tied to gettext extraction/merge and GNOME translation platform workflows.
- **Integration role**:
  - Provides Faroese UI text where available; otherwise shell falls back to English.
  - Current state likely yields heavily mixed-language interface.
- **Risks**:
  - Incomplete translations across critical flows (auth, shutdown dialogs, networking prompts) can reduce usability and trust.
  - Fuzzy/out-of-language candidate strings can introduce incorrect wording.
  - Placeholder-bearing untranslated strings risk late-stage translation errors if bulk-filled without format checks.
  - Potential branch/version drift versus newer shell POTs (given 2024 template vs newer catalogs).
- **Study notes**:
  - Treat as “bootstrap” locale: first pass should target high-frequency/system-critical dialogs.
  - Enforce automated checks (`msgfmt --check`, plural completeness, format placeholders).
  - Review fuzzy and suspicious borrowed text before release-grade integration.

