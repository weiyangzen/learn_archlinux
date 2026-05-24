# Research: sources/desktop/kscreen/po/zh_TW/plasma_applet_org.kde.kscreen.po

Source group: `group-010878-dfa316932574`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/zh_TW/hdrcalibrator.po`
- **Purpose**: Traditional Chinese localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/configuration**: PO header metadata (`POT-Creation-Date: 2026-05-07`, `PO-Revision-Date: 2026-03-02`, `Plural-Forms: nplurals=1`), contextual markers (`msgctxt`), and runtime placeholders like `%1cd/m²`.
- **Dependencies**: KDE/Gettext i18n pipeline (`kde-format`), source UI strings in QML/C++.
- **Integration role**: Supplies zh_TW strings for HDR setup UX (next/cancel/done, luminance guidance, accessibility descriptions, Windows calibration compatibility option).
- **Risks**: Unit/token formatting (`%1cd/m²`) must stay exact; mistranslating calibration guidance could cause user misconfiguration; obsolete `#~` entries indicate recently changed wording and potential drift.
- **Study notes**: Compare with upstream `POT` when HDR wording changes; verify accessibility description consistency with button actions.

## `sources/desktop/kscreen/po/zh_TW/kcm_kscreen.po`
- **Purpose**: Main zh_TW localization for the KScreen settings module (KCM), covering display arrangement, scaling, HDR/EDR, color management, brightness, and recovery dialogs.
- **Important symbols/configuration**: Extensive `msgctxt` usage for UI semantics; plural message for revert countdown; many `%1` placeholders and `%1%` format strings; header shows recent sync (`POT: 2026-05-08`, `PO-Revision: 2026-05-12`).
- **Dependencies**: KCM backend/UI (`kcm.cpp`, `output_model.cpp`, multiple `ui/*.qml`), KDE i18n and KUIT markup (`<nl/>` in tooltips).
- **Integration role**: Primary user-facing translation layer for display control panel behavior and advanced options.
- **Risks**: High placeholder density raises substitution-break risk; technical terms (HDR, ICC, DDC/CI, adaptive sync, matrix+shaper) need terminological consistency; preserved obsolete strings (`#~`) can confuse maintenance if reused accidentally.
- **Study notes**: Track terminology glossary for color/display tech; regression-check plural/countdown and formatted tooltip line breaks after source updates.

## `sources/desktop/kscreen/po/zh_TW/kscreen_common.po`
- **Purpose**: Shared zh_TW strings for common KScreen actions (switch/mirror/extend modes and generic labels like built-in screen).
- **Important symbols/configuration**: Compact catalog mapped to `osdaction.cpp`/`utils.cpp`; standard zh_TW plural rule; includes obsolete historical action labels.
- **Dependencies**: Common logic used by display-switch UX and related OSD/action layers.
- **Integration role**: Provides canonical wording reused across components, helping consistent mode/action naming.
- **Risks**: Small file but high visibility; inconsistent wording here propagates broadly; obsolete entries can mask evolution of action taxonomy.
- **Study notes**: Treat this file as terminology source-of-truth for layout mode verbs (mirror/extend/unchanged).

## `sources/desktop/kscreen/po/zh_TW/kscreen_osd.po`
- **Purpose**: zh_TW localization for KScreen OSD-specific UI text.
- **Important symbols/configuration**: Single tooltip entry from `qml/OsdSelector.qml`; metadata indicates late-2025 sync.
- **Dependencies**: OSD QML component and KDE i18n extraction.
- **Integration role**: Localizes the “configure in more detail” handoff from quick OSD to full display settings.
- **Risks**: Minimal coverage means missing future strings would fall back to source language unless updated.
- **Study notes**: Low-volume file; easy to overlook during update cycles, so monitor POT diffs.

## `sources/desktop/kscreen/po/zh_TW/plasma_applet_org.kde.kscreen.po`
- **Purpose**: zh_TW translation for the Plasma KScreen applet (presentation mode and quick screen layout controls).
- **Important symbols/configuration**: Includes pluralized enforcement message and app-provided reason variant; header mismatch is notable (`POT: 2026-05-04` vs `PO-Revision: 2022-06-12`).
- **Dependencies**: Applet QML files (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`) and KDE i18n runtime.
- **Integration role**: Localizes tray/app-widget interactions for presentation mode state and shortcut access to display config.
- **Risks**: **Staleness risk is high** due to old revision date; new/changed msgids after 2022 may be untranslated in zh_TW; plural/context strings are sensitive to placeholder order (`%1`, `%2`).
- **Study notes**: Prioritize refresh against current POT; verify plural/enforcement sentences with real app names/reasons to ensure natural zh_TW output.

