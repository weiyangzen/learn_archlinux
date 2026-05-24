# Research: sources/desktop/kscreen/po/ko/plasma_applet_org.kde.kscreen.po

Source group: `group-010852-69b1a2042c61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/ko/hdrcalibrator.po`

- **Purpose**: Korean localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/configuration**:
  - PO metadata ties to `kscreen`, Korean locale (`Language: ko`), single plural form (`nplurals=1`).
  - UI strings cover step flow (`Next`, `Cancel`, `Done`), accessibility descriptions, luminance labels (`%1cd/m²`), and Windows-HDR compatibility toggle.
  - Contains obsolete entries (`#~`) indicating prior wording/feature labels (e.g., fullscreen luminance phrasing).
- **Dependencies**:
  - Source string keys from QML/C++ (`Main.qml`, `hdrcalibrator.cpp`) and KDE i18n formatting (`kde-format`, `%1` placeholders).
- **Integration role**:
  - Provides user-facing calibration guidance and safety messaging for HDR brightness/reference-white setup in Korean.
- **Risks**:
  - Technical units/placeholders must remain exact (`%1`, `cd/m²`); mistranslation can mislead calibration.
  - Behavioral nuance in recommendations (max average brightness warning) is safety-relevant.
- **Study notes**:
  - Compare active vs obsolete strings to track HDR UX evolution.
  - Check consistency between button labels and accessibility descriptions for QA.

## `sources/desktop/kscreen/po/ko/kcm_kscreen.po`

- **Purpose**: Main Korean localization for the KScreen KCM (display settings module), spanning backend errors, model formatting, and extensive QML UI.
- **Important symbols/configuration**:
  - Covers core display controls: resolution, refresh, scale, orientation, adaptive sync, overscan, RGB range, HDR/EDR, ICC profile handling, brightness/DDC/CI, ambient light adaptation, tearing, X11 scaling mode, output priority.
  - Many context-sensitive strings (`msgctxt`) disambiguate identical words by UI role.
  - Pluralized revert countdown (`msgid_plural`) and many `%1` parameterized labels/tooltips.
  - Two visible untranslated entries:  
    - `Adaptive Backlight Modulation:`  
    - `Adaptive backlight modulation reduces power use at the cost of color accuracy`
- **Dependencies**:
  - Bound to C++ (`kcm.cpp`, `output_model.cpp`) and multiple QML files under `ui/`.
  - KDE i18n/kuit markup (`<nl/>`, accelerators like `&HDR`, `%1` substitution).
- **Integration role**:
  - Primary localization layer for Plasma display configuration UX in Korean, including advanced color/HDR and performance tradeoff messaging.
- **Risks**:
  - Untranslated strings create mixed-language UI.
  - Dense technical tooltips (color resolution/offloading/driver limits) are easy to mistranslate and can cause misconfiguration.
  - Placeholder/markup integrity is critical (`%1`, HTML-like entities, `<nl/>`).
- **Study notes**:
  - Prioritize translation completeness checks around newly added HDR/backlight terms.
  - Validate accelerator keys (`&`) and terminology consistency (`색 정밀도`, `색 정확도`) across related options.

## `sources/desktop/kscreen/po/ko/kscreen_common.po`

- **Purpose**: Shared Korean strings for common KScreen actions, especially OSD display-switch actions.
- **Important symbols/configuration**:
  - Small catalog with layout-switch actions (`external only`, `built-in only`, `mirror`, `extend left/right`, `leave unchanged`) and generic label `Built-in Screen`.
  - Includes obsolete historical OSD strings in comments.
- **Dependencies**:
  - References `osdaction.cpp` and `utils.cpp`; reused across components that show display-switch OSD text.
- **Integration role**:
  - Centralized shared localization for consistent display action wording outside the full KCM UI.
- **Risks**:
  - Terminology drift vs KCM/applet wording can confuse users if not synchronized.
- **Study notes**:
  - Useful baseline file to compare naming consistency for “built-in/external/mirror/extend” across all Korean KScreen catalogs.

## `sources/desktop/kscreen/po/ko/plasma_applet_org.kde.kscreen.po`

- **Purpose**: Korean localization for the Plasma KScreen applet (tray/popup), mainly presentation mode and quick layout controls.
- **Important symbols/configuration**:
  - Strings for presentation mode state, toggle action, enforcement attribution by apps, and entry point to display settings.
  - Contains pluralized enforcement message (`%2 and %1 other application(s)`).
  - Metadata shows old revision date (`2021-11-12`) while POT date is `2026-05-04`.
- **Dependencies**:
  - QML sources (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`).
  - KDE plural/context handling.
- **Integration role**:
  - Localizes lightweight display-management UX in Plasma shell, complementary to full KCM.
- **Risks**:
  - Stale PO revision vs newer POT suggests potential untranslated/newly changed strings risk.
  - Minor typography inconsistency (`...` instead of localized ellipsis form used elsewhere) may reduce UI consistency.
- **Study notes**:
  - High-value file for freshness audit: compare against current POT to find missing/new entries since 2021.


