# Research: sources/desktop/kscreen/po/az/plasma_applet_org.kde.kscreen.po

Source group: `group-010824-e63b62887e4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [kcm_kscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/az/kcm_kscreen.po)
- **Purpose**: Azerbaijani localization for the KScreen KCM (display settings module), covering core C++ errors/state messages and extensive QML UI text (layout, scaling, HDR, color, brightness, orientation, priorities).
- **Important symbols/config**: Standard PO header metadata (`POT-Creation-Date: 2026-05-08`, `Plural-Forms: nplurals=2`), `msgctxt` for UI disambiguation, pluralized countdown string, and many source anchors (`kcm.cpp`, `output_model.cpp`, `ui/*.qml`).
- **Dependencies**: KDE i18n/gettext pipeline, runtime string lookup in KCM/QML, and translator workflow via Lokalize.
- **Integration role**: Feeds localized strings to the main display configuration UI; impacts usability of advanced features (ICC profiles, HDR calibration, color resolution/intensity, DDC/CI brightness).
- **Risks**: Many `msgstr ""` entries indicate untranslated newer features (notably color/HDR/brightness paths), so users will see mixed AZ/EN UI. There is a `#, fuzzy` obsolete block, suggesting pending review debt. Some legacy translations appear linguistically inconsistent/typo-prone, which can reduce clarity in settings with high user impact.
- **Study notes**: Prioritize untranslated high-impact controls first (HDR, ICC, brightness automation/tooltips), then clear fuzzy/obsolete entries and re-sync against current POT to reduce drift.

## [kscreen_common.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/az/kscreen_common.po)
- **Purpose**: Shared Azerbaijani strings for common KScreen actions, especially OSD display-layout switching actions.
- **Important symbols/config**: `osdaction.cpp` action labels (external/built-in/mirror/extend left/right/unchanged) plus `utils.cpp` device naming (“Built-in Screen”).
- **Dependencies**: Same KDE gettext flow; consumed by OSD/action UI where quick display mode changes are presented.
- **Integration role**: Localization layer for user-facing action names in fast display-switch flows; wording precision is important because these are mode-selection commands.
- **Risks**: Header is stale (`PO-Revision-Date: 2022`) vs POT (`2025-11-17`), with several empty translations and fuzzy flags. One fuzzy mapping appears semantically shifted (“Switch to external screen” vs “Only use external screen”), which can mislead users.
- **Study notes**: Treat this file as lagging behind source semantics; review all OSD verbs for exact intent (“only use” vs “switch”), then update metadata and remove fuzzy markers after validation.

## [plasma_applet_org.kde.kscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/az/plasma_applet_org.kde.kscreen.po)
- **Purpose**: Azerbaijani localization for the Plasma KScreen applet (presentation mode state, display settings entry point, screen layout UI hints).
- **Important symbols/config**: Applet QML sources (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`), pluralized enforcement message with `%1/%2` placeholders.
- **Dependencies**: KDE Plasma applet localization loading via gettext/KLocalizedString in QML.
- **Integration role**: Drives wording in tray/applet interactions; directly affects presentation-mode comprehension and multi-app enforcement notices.
- **Risks**: Metadata is old (`PO-Revision-Date: 2022`) vs POT (`2026-05-04`), increasing chance of untranslated or stale phrasing as applet text evolves. Plural/placeholder strings are sensitive to ordering/grammar errors and should be regression-checked.
- **Study notes**: Revalidate placeholder-rich presentation-mode strings first, then do a full msgmerge refresh to catch any post-2022 applet text changes.

