# Research: sources/desktop/powerdevil/po/vi/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013329-7034c22587e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/po/vi/kcm_mobile_power.po`

- **Purpose**: Vietnamese localization for the mobile power KCM/settings UI in PowerDevil (battery info, screen timeout, suspend timeout, power profile labels).
- **Important symbols/configuration**:
  - PO header: `Language: vi`, `Plural-Forms: nplurals=1; plural=0;`, `POT-Creation-Date: 2026-03-08`, `PO-Revision-Date: 2022-08-24`.
  - Source references indicate scope: `mobilepower.cpp`, `PowerProfileModel.cpp`, `ui/BatteryPage.qml`, `ui/Graph.qml`, `ui/main.qml`.
  - Contains several `#, fuzzy` entries and some empty `msgstr` (notably power profile strings).
- **Dependencies**:
  - KDE i18n/gettext pipeline (`kde-format`, `msgctxt` usage).
  - Runtime strings consumed by QML/C++ components in PowerDevil mobile KCM.
- **Integration role**:
  - Provides localized labels for battery state, battery technology names, charge percentages, and timeout presets used in settings controls.
  - Context-aware strings (`msgctxt`) help avoid collisions for reused terms like `%1%`.
- **Risks**:
  - Fuzzy mismatch: `"30 min"` currently mapped to `"10 phút"` (semantic error).
  - Untranslated power-profile strings can cause mixed-language UI.
  - Old translator revision vs newer POT suggests likely drift and untranslated new keys.
  - Formatting-sensitive percentage strings (`%1 %` vs `%1%`) may produce inconsistent spacing.
- **Study notes**:
  - Prioritize review of fuzzy entries first, then blank `msgstr`.
  - Validate that percentage/placeholder formatting matches upstream intent in QML contexts.
  - Compare with current English POT to reconcile removed/obsolete entries (`#~`) and avoid stale vocabulary.

---

### `sources/desktop/powerdevil/po/vi/plasma_applet_org.kde.plasma.battery.po`

- **Purpose**: Vietnamese localization for the Plasma battery applet (`org.kde.plasma.battery`), including battery status, inhibition controls, and power profile UX.
- **Important symbols/configuration**:
  - Header: `POT-Creation-Date: 2026-05-22`, `PO-Revision-Date: 2023-01-08`, `Plural-Forms: nplurals=1`.
  - Source files: `BatteryItem.qml`, `CompactRepresentation.qml`, `InhibitionItem.qml`, `main.qml`, `PowerProfileItem.qml`.
  - Heavy use of `msgctxt` for accessibility/ARIA and action semantics; includes pluralized `msgid_plural` entries.
  - Multiple new strings are fuzzy or untranslated (notably inhibition/accessibility and profile availability/error texts).
- **Dependencies**:
  - KDE Plasma applet localization flow; QML UI consumes these strings directly.
  - Power profile backend concepts (`Power Save`, `Balanced`, `Performance`, `power-profiles-daemon`, TLP integration hints).
- **Integration role**:
  - User-facing text for tray tooltip/state, battery health warnings, app-level sleep/lock inhibition management, and profile switching feedback.
  - Accessibility-specific strings are critical for screen readers and regulatory wording (explicit EU-energy sentence appears).
- **Risks**:
  - Fuzzy legacy mappings around inhibition messages can miscommunicate safety/energy behavior.
  - Untranslated new policy/regulatory text may degrade accessibility compliance in Vietnamese locale.
  - Plural/inhibition phrasing is behavior-critical; mistranslation could invert “allow/unblock” semantics.
  - Older PO revision relative to very recent POT indicates likely incomplete coverage.
- **Study notes**:
  - Treat `InhibitionItem.qml` strings as high-priority due to behavioral and accessibility impact.
  - Verify action-pair consistency: `Unblock` vs `Allow`, manual block toggle labels, and failure messages.
  - Validate profile-support guidance text (`power-profiles-daemon`) for technical accuracy and tone in Vietnamese.

---

### `sources/desktop/powerdevil/po/vi/plasma_runner_powerdevil.po`

- **Purpose**: Vietnamese localization for the PowerDevil KRunner plugin (power actions and brightness command parsing/help text).
- **Important symbols/configuration**:
  - Header: `POT-Creation-Date: 2025-11-17`, `PO-Revision-Date: 2022-01-10`.
  - Key command keywords in `PowerDevilRunner.cpp`: `power`, `suspend`, `sleep`, `hibernate`, `hybrid sleep`, `screen brightness <percent value>`, `dim screen`.
  - Several keyword translations are intentionally ASCII/no-diacritic forms (`ngu`, `lam toi man hinh`) to match typed query behavior.
  - Some entries remain blank (e.g., `"power"`, `"hybrid sleep"` in places).
- **Dependencies**:
  - KRunner keyword matching and action descriptions.
  - PowerDevil suspend/hibernate/brightness backends.
- **Integration role**:
  - Defines localized trigger terms and descriptions users type in launcher to execute power actions.
  - Includes both discoverability text and executable command patterns (with trailing-space variants for parser behavior).
- **Risks**:
  - Missing keyword translations reduce command discoverability in Vietnamese.
  - Inconsistent translation between display label and keyword could confuse users (especially for `hybrid sleep`).
  - Outdated PO revision vs newer POT may miss command updates and parser expectations.
- **Study notes**:
  - Keep keyword strings short, typable, and parser-compatible; avoid punctuation/diacritics if matching strategy expects plain ASCII.
  - Check that placeholder syntax (`<percent value>`) and trailing-space keywords are preserved exactly.
  - Re-test localized commands in KRunner after updates to ensure search-token matching still works.

