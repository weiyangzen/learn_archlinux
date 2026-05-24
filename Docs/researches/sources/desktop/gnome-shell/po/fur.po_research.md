# Research: sources/desktop/gnome-shell/po/fur.po

Source group: `group-010264-bb4b14c88b8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/fr.po`

- **Purpose**: French gettext catalog for GNOME Shell and related subprojects (core shell UI, GDM/login UX, extensions app/tool, gvc).
- **Important symbols/config**: Standard PO header fields (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: fr`, `Plural-Forms: nplurals=2; plural=(n > 1);`), plus many `msgctxt` entries (e.g., `search-result`, `window-menu`, `calendar heading`) to disambiguate identical English strings.
- **Formatting-sensitive entries**: Heavy use of `#, javascript-format`, `#, c-format`, `#, no-c-format`, `#, no-javascript-format`, and plural pairs (`msgid_plural` + `msgstr[0/1]`) for `%s/%d/%u` and date/time templates (`%H:%M`, `%B %-d`).
- **Dependencies**: Bound to strings extracted from `data/*.xml`, `data/*.gschema.xml.in`, `js/**/*.js`, `src/*.c`, and `subprojects/extensions-*`/`gvc`; relies on gettext + GNOME i18n pipeline.
- **Integration role**: Provides runtime French text across shell controls, notifications, power/session flows, accessibility, networking, screenshots, and extension management CLI/UI.
- **Risks**: Placeholder or plural mismatch can break UI or produce runtime format issues; context collisions if `msgctxt` is ignored; stale translations where source behavior changed; inconsistent terminology across shell vs extensions tooling.
- **Notable maintenance signal**: Contains many obsolete `#~` entries, indicating churn and historical string evolution; useful for migration history but potential noise during review.
- **Study notes**: Prioritize checks on format-flagged strings, keybinding/screenshot/system-action terminology consistency, and date/time locale correctness.

## `sources/desktop/gnome-shell/po/fur.po`

- **Purpose**: Friulian gettext catalog for the same GNOME Shell surface area (core shell + GDM + extensions + tooling), localized for `fur`.
- **Important symbols/config**: Header includes `Language: fur`, `Plural-Forms: nplurals=2; plural=(n != 1);`, and generator/editor metadata; frequent `msgctxt` usage mirrors GNOME disambiguation patterns.
- **Formatting-sensitive entries**: Same critical format categories (`javascript-format`, `c-format`, `no-c-format`) and plural handling; many date/time format strings and parameterized notifications.
- **Dependencies**: Same extraction sources (`data`, `js`, `src`, `subprojects`) and gettext merge/update flow as other GNOME locale catalogs.
- **Integration role**: Supplies Friulian UI text for shell menus, auth/session dialogs, accessibility, network/power controls, screenshot/screencast UX, and extension workflows.
- **Risks**: Header/project metadata appears inconsistent (`Project-Id-Version: video-subtitles master`), suggesting copy-over artifacts; potential localization drift/typos and semantic inconsistencies in long technical strings; same placeholder/plural failure risk as other locales.
- **Version alignment risk**: `POT-Creation-Date` is older than the French file shown, so this locale may lag newer msgids or changed wording, increasing fallback-to-English risk.
- **Study notes**: Validate metadata hygiene first, then run strict checks for format placeholders, plural branches, and terminology consistency across repeated concepts (`Log Out`, `Power Off`, `Extensions`, `Screen Lock`).

