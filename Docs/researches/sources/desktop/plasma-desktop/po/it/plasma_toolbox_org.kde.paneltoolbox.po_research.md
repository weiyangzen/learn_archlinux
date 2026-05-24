# Research: sources/desktop/plasma-desktop/po/it/plasma_toolbox_org.kde.paneltoolbox.po

Source group: `group-012110-d167a61bf2cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/it/plasma_shell_org.kde.plasma.desktop.po`

- **Purpose**: Italian localization catalog for the Plasma Desktop shell package (`plasma_shell_org.kde.plasma.desktop`), covering UI text across activity manager, widget explorer, panel configuration, lock screen, and edit mode QML.
- **Important symbols/configuration**:
  - PO header fields drive catalog behavior: `Language: it`, `Plural-Forms: nplurals=2; plural=(n != 1);`, `X-Generator: Lokalize 26.04.0`.
  - Heavy use of `msgctxt` (accessibility/tooltips/window titles) to disambiguate identical English strings like “Close”, “Top”, “About”.
  - Includes pluralized entries (`msgid_plural`) for widget counts and uninstall flows.
  - Contains many obsolete entries (`#~ ...`) and at least one historical `#, fuzzy` obsolete block, useful for translation history but not active runtime strings.
- **Dependencies**:
  - KDE/Qt i18n pipeline (`kde-format`), gettext PO tooling, and source string extraction from referenced QML files.
- **Integration role**:
  - Loaded by Plasma shell localization at runtime; maps source UI keys to Italian across core desktop interactions.
- **Risks**:
  - `PO-Revision-Date` (`2026-04-18`) is slightly older than `POT-Creation-Date` (`2026-04-29`), so newest upstream strings may be untranslated.
  - Terminology consistency risk across a very broad surface area (“widget/oggetto”, panel/layout phrasing, accessibility strings).
  - Long-lived obsolete backlog can hide drift and make maintenance harder.
- **Study notes**:
  - Prioritize checking untranslated/fuzzy-active entries (if any) and consistency of accessibility-specific `msgctxt` strings.
  - Compare with source QML around panel/lockscreen where interaction wording is user-critical.

---

### `sources/desktop/plasma-desktop/po/it/plasma_toolbox_org.kde.paneltoolbox.po`

- **Purpose**: Small Italian catalog for panel toolbox UI strings, currently focused on opening panel configuration.
- **Important symbols/configuration**:
  - Header is current-looking (`PO-Revision-Date: 2026-01-16`, `POT-Creation-Date: 2026-01-08`).
  - Two strings from `contents/ui/main.qml` with accessibility context (`@info:whatsthis` name/description).
- **Dependencies**:
  - Same KDE gettext localization toolchain; source extracted from panel toolbox QML.
- **Integration role**:
  - Supplies localized accessible label/description for “Configure Panel…” entry in panel toolbox.
- **Risks**:
  - Minimal file means low complexity, but accessibility phrasing quality has high UX impact despite small scope.
  - Ellipsis style (`...` vs unicode ellipsis) may diverge from other catalogs.
- **Study notes**:
  - Verify terminology aligns with main plasma shell catalog (“configurazione pannello/pannelli”).
  - Check if additional strings were added upstream after this POT snapshot.

---

### `sources/desktop/plasma-desktop/po/it/plasmaactivitymanager.po`

- **Purpose**: Italian translations for Plasma Activity Manager backend/user-facing time-relative activity labels and activity switch actions.
- **Important symbols/configuration**:
  - Strings come from C++ sources (`sortedactivitiesmodel.cpp`, `switcherbackend.cpp`), not QML.
  - Uses plural forms and context tags like `msgctxt "amount in months/days/hours/minutes"` for relative-time grammar.
  - Header appears stale: `PO-Revision-Date: 2016-04-22` vs `POT-Creation-Date: 2025-11-17`.
- **Dependencies**:
  - KDE i18n runtime for C++ (`i18n`/gettext domain resolution), PO plural rules for Italian.
- **Integration role**:
  - Feeds translated activity-recency labels and activity switcher action names in Activity Manager UI flows.
- **Risks**:
  - High staleness risk: likely missing newer messages or outdated wording conventions.
  - Potential grammar inconsistency in pluralized Italian forms (example: mix of “Utilizzata/Utilizzato” across related entries).
- **Study notes**:
  - First audit target should be update coverage against current POT and normalization of gender/verb agreement in relative-time strings.
  - Validate runtime display in activity switcher where concise wording matters most.

