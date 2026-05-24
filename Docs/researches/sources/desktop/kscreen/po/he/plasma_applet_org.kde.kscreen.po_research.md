# Research: sources/desktop/kscreen/po/he/plasma_applet_org.kde.kscreen.po

Source group: `group-010842-0aa402143282`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/he/hdrcalibrator.po`
- Purpose: Hebrew localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`), including wizard navigation, accessibility text, and luminance guidance.
- Important symbols/configuration: Standard PO header metadata, Hebrew plural rule (`nplurals=4`), KDE context tags (`@title:window`, `@action:button`, accessibility contexts), and `%1` placeholders for luminance values (`cd/m²`).
- Dependencies: Gettext PO pipeline, KDE i18n extraction, and runtime strings from QML/C++ (`Main.qml`, `hdrcalibrator.cpp`).
- Integration role: Supplies user-facing calibration instructions and safety hints (max average brightness recommendation) in Plasma display settings/HDR tooling.
- Risks: `PO-Revision-Date` (`2026-02-26`) is older than `POT-Creation-Date` (`2026-05-07`), so newer source strings may be untranslated or outdated; unit phrasing consistency around luminance terms should be QA-checked.
- Study notes: Contains obsolete historical strings (`#~`) that show wording shifts from “maximum average brightness/fullscreen luminance” to current phrasing.

## `sources/desktop/kscreen/po/he/kcm_kscreen.po`
- Purpose: Main Hebrew localization for the KScreen KCM (Display Configuration module), covering error states, output arrangement, scaling, HDR/EDR, color pipeline controls, and brightness behavior.
- Important symbols/configuration: Extensive use of `msgctxt` for UI semantics, pluralized countdown confirmation (`Will revert...`), formatted placeholders (`%1`, `%2`, `%3:%4`), and KUIT markup (`<nl/>`) in tooltips.
- Dependencies: Source strings from `kcm.cpp`, `output_model.cpp`, and many QML files under `ui/`; relies on KDE formatting conventions (`kde-format`, `kde-kuit-format`).
- Integration role: Critical localization layer for nearly all advanced display settings in Plasma, including ICC selection, refresh/overscan/RGB range, adaptive sync, DDC/CI, and X11 scaling policy.
- Risks: Large surface area increases inconsistency risk (terminology drift, tooltip nuance loss, placeholder ordering errors); contains many obsolete/fuzzy historical entries (`#~`, `#, fuzzy`) that signal past churn in UI/feature set.
- Study notes: Appears relatively current (`PO-Revision-Date` one day after POT date), so this file is likely the best reference for current Hebrew terminology in KScreen.

## `sources/desktop/kscreen/po/he/kscreen_common.po`
- Purpose: Shared Hebrew strings for common KScreen actions (external-only, built-in-only, mirror, extend left/right, leave unchanged) and generic output naming.
- Important symbols/configuration: Minimal catalog with action-oriented labels tied to `osdaction.cpp` and `utils.cpp`.
- Dependencies: Common runtime components that feed OSD/action-selection UIs.
- Integration role: Provides canonical phrasing reused across different display-switching entry points.
- Risks: Revision date (`2025-06-14`) predates POT (`2025-11-17`), so newly introduced common strings may be missing translation.
- Study notes: Obsolete entries (`#~`) document older wording (“Switch to laptop screen”, “Unify outputs”), useful when tracing terminology changes.

## `sources/desktop/kscreen/po/he/kscreen_osd.po`
- Purpose: Hebrew localization for KScreen OSD-specific UI text.
- Important symbols/configuration: Currently only one active string (`qml/OsdSelector.qml:108`) for tooltip directing users to detailed display configuration.
- Dependencies: OSD QML component (`OsdSelector.qml`) and KDE i18n loading.
- Integration role: Small but user-visible bridge from quick OSD controls to full settings.
- Risks: Very small file; low functional risk but easy to overlook during updates if more OSD strings are added later.
- Study notes: Dates indicate timely sync (`PO-Revision-Date` after POT date).

## `sources/desktop/kscreen/po/he/plasma_applet_org.kde.kscreen.po`
- Purpose: Hebrew localization for the Plasma KScreen applet, mainly presentation mode messaging and quick links to display settings.
- Important symbols/configuration: Pluralized enforcement message with two placeholders (`%2` app name + `%1` count), applet QML files (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`).
- Dependencies: Plasma applet runtime, QML components, and translation loading for applet package `org.kde.kscreen`.
- Integration role: Localizes tray/widget-level UX for presentation mode status and screen layout quick actions.
- Risks: High staleness risk (`PO-Revision-Date` `2023-10-22` vs POT `2026-05-04`), empty `Last-Translator`, and old generator; likely missing newer strings or outdated wording.
- Study notes: Prioritize this file for localization refresh and placeholder/plural validation during next i18n pass.

