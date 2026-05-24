# Research: sources/desktop/kscreen/po/ia/plasma_applet_org.kde.kscreen.po

Source group: `group-010846-53ad3fed9fe1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/ia/hdrcalibrator.po`
- **Purpose:** Interlingua (`ia`) localization catalog for the standalone HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/config:** Standard PO header (`Language: ia`, plural rule `n != 1`), many `@action:button`/`@info` context-tagged strings, `%1` placeholder for luminance (`cd/m²`), and accessibility descriptions for controls.
- **Dependencies:** KDE i18n/gettext pipeline; runtime QML/C++ message lookups from HDR calibrator UI.
- **Integration role:** Supplies user-facing text for calibration steps (max luminance, paper white, Windows HDR compatibility option), including tooltip and assistive text.
- **Risks:** Translation quality inconsistencies/typos can change meaning in calibration guidance; placeholder handling (`%1`) must remain exact; obsolete `#~` entries indicate recent wording changes and possible drift.
- **Study notes:** Compare active vs obsolete HDR terms (“maximum average brightness” vs current wording) to track feature/UX evolution.

## `sources/desktop/kscreen/po/ia/kcm_kscreen.po`
- **Purpose:** Main Interlingua translation file for the KScreen KCM (display settings module), covering backend errors, output model formatting, and extensive QML UI.
- **Important symbols/config:** Rich use of contexts (`@label`, `@info:tooltip`, `@option:check`), plural forms, numeric placeholders (`%1`, `%2`), and UI-format tokens (`<nl/>`, `%1%`, resolution/rate strings).
- **Dependencies:** `kcm.cpp`, `output_model.cpp`, and many QML components (`ui/main.qml`, `OutputPanel.qml`, `Panel.qml`, etc.); KDE localization loader.
- **Integration role:** Localizes nearly all display configuration UX: layout, scaling, refresh, HDR/EDR, ICC profiles, adaptive sync, brightness controls (DDC/CI, ambient light), tearing, and performance/color tradeoff messaging.
- **Risks:** High placeholder/context density increases chance of formatting breakage; mixed old/new terminology in obsolete strings suggests ongoing feature churn; mistranslations in warnings/tooltips could cause incorrect user configuration choices.
- **Study notes:** This file is the strongest signal for current KScreen feature surface and user decision points; prioritize it for behavior mapping and settings taxonomy.

## `sources/desktop/kscreen/po/ia/kscreen_common.po`
- **Purpose:** Shared Interlingua strings for common KScreen actions, especially OSD display-switch actions and generic naming (“Built-in Screen”).
- **Important symbols/config:** Action labels map to `osdaction.cpp` enum-like choices (external only, built-in only, mirror, extend left/right, unchanged).
- **Dependencies:** Common code paths used by OSD/action handling and utility naming (`utils.cpp`).
- **Integration role:** Provides concise labels used across components that trigger/describe display layout switching.
- **Risks:** Terminology consistency matters because these are short, high-impact action labels; obsolete/fuzzy historical entries indicate prior wording churn.
- **Study notes:** Useful anchor for mapping internal display-mode actions to localized user-visible verbs.

## `sources/desktop/kscreen/po/ia/kscreen_osd.po`
- **Purpose:** Interlingua localization for KScreen OSD module text.
- **Important symbols/config:** Minimal catalog currently with one tooltip string from `qml/OsdSelector.qml`.
- **Dependencies:** QML OSD selector component and KDE translation framework.
- **Integration role:** Supports quick-action OSD by exposing a localized “configure in more detail” affordance into fuller display settings.
- **Risks:** Very small file, but missing or poor translation would directly affect OSD discoverability of advanced settings.
- **Study notes:** Indicates OSD text is split into a dedicated domain (`kscreen_osd`) rather than fully shared with `kscreen_common`.

## `sources/desktop/kscreen/po/ia/plasma_applet_org.kde.kscreen.po`
- **Purpose:** Interlingua translations for the Plasma KScreen applet (tray/widget), especially presentation mode and quick layout controls.
- **Important symbols/config:** Strings from `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`; includes pluralized enforcement messages with `%1/%2` placeholders.
- **Dependencies:** Plasma applet QML domain `org.kde.kscreen` and KDE i18n runtime.
- **Integration role:** Localizes applet-level workflows: toggling presentation mode, showing enforcing apps/reasons, and opening full display settings.
- **Risks:** **Staleness risk is high**: `PO-Revision-Date` is 2022 while `POT-Creation-Date` is 2026, suggesting untranslated/new strings likely exist outside this snippet; could produce partial localization fallback to source language.
- **Study notes:** Cross-check translation coverage against current POT to quantify localization lag for applet UX.

