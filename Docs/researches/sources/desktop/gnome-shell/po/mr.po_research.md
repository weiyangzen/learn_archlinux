# Research: sources/desktop/gnome-shell/po/mr.po

Source group: `group-010280-69eca1f1521a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/mr.po` (Marathi)

- **Purpose**
  - Marathi localization catalog for GNOME Shell UI/system strings (login flow, notifications, network, power, calendar, extensions, dialogs).
  - Uses GNU gettext PO structure (`msgid`/`msgstr`) with metadata header.

- **Important symbols/configuration**
  - Header fields indicate age/scope: `POT-Creation-Date: 2014-09-15`, `PO-Revision-Date: 2014-09-16`, `Language: mr`.
  - Plural rule: `Plural-Forms: nplurals=2; plural=(n!=1);`.
  - Contains `msgctxt` variants (e.g., button/title/calendar contexts), pluralized entries (`msgid_plural` + `msgstr[0..]`), and many obsolete entries (`#~`) preserving historical strings.
  - References many schema/help strings tied to `org.gnome.shell.gschema.xml` keys (extensions, keybindings, workspace behavior, etc.).

- **Dependencies**
  - Gettext tooling/runtime for PO parsing and locale lookup.
  - GNOME Shell source modules referenced in comments (`js/ui/*`, `js/gdm/*`, `src/*`, `data/*.xml/.desktop/.gschema`), indicating where strings originate.

- **Integration role**
  - Provides locale-specific runtime text for GNOME Shell components and system dialogs when Marathi locale is active.
  - Acts as a mapping layer from upstream English msgids to Marathi translations across JS/C/UI schema domains.

- **Risks**
  - **Staleness risk**: translation base is from 2014; likely missing newer GNOME Shell strings/features.
  - Mixed/legacy punctuation and style (straight vs curly quotes; older phrasing) may reduce consistency with newer locales.
  - Obsolete (`#~`) backlog can complicate maintenance reviews and diff noise.

- **Study notes**
  - Prioritize coverage audit against current POT to measure missing/fuzzy/obsolete ratio.
  - Validate plural/context-sensitive entries first (high user-facing regression risk).
  - Track terminology consistency for core actions (lock/logout/power/network/authentication).

---

## `sources/desktop/gnome-shell/po/ms.po` (Malay)

- **Purpose**
  - Malay localization catalog for GNOME Shell, including core shell UI plus newer components (weather, world clocks, Thunderbolt, shortcuts inhibition, extensions tool CLI strings).

- **Important symbols/configuration**
  - Header indicates newer snapshot: `POT-Creation-Date: 2020-01-25`, `PO-Revision-Date: 2020-01-27`, `Language: ms`.
  - Plural rule: `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Rich use of `msgctxt`, plural forms, and formatting directives (`%d`, `%s`, `%OB`, `%-d`, `%H∶%M`).
  - Includes strings for `subprojects/extensions-tool/*` (command/help text), showing CLI localization scope beyond shell UI.
  - Has obsolete (`#~`) historical entries but fewer signs of very old schema terminology than `mr.po`.

- **Dependencies**
  - Gettext ecosystem and GNOME Shell translation pipeline.
  - Upstream source domains across `data/`, `js/`, `src/`, and `subprojects/` (notably `extensions-tool` and `gvc`).

- **Integration role**
  - Supplies Malay runtime/UI and CLI text for GNOME Shell and bundled tooling.
  - Supports localization of both graphical flows (GDM, dialogs, status menus) and extension management command outputs.

- **Risks**
  - Still potentially outdated versus modern GNOME releases (2020 baseline).
  - Format-string safety is critical (`javascript-format`, `c-format`, no-c-format comments); translation edits can break runtime if placeholders drift.
  - Terminology consistency risk across UI vs CLI domains (e.g., “enable/disable”, “settings/preferences”, “power off/shutdown”).

- **Study notes**
  - Run format-specifier validation as a first QA gate.
  - Compare active entries vs obsolete block to identify cleanup/refactor opportunities.
  - Review consistency of key GNOME concepts across modules (`overview`, `activities`, `extensions`, `network states`).

