# Research: sources/desktop/kscreen/po/ga/plasma_applet_org.kde.kscreen.po

Source group: `group-010840-7c28664d410f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/po/ga/hdrcalibrator.po`
- **Purpose**: Irish Gaelic (`ga`) localization catalog for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/configuration**:
  - Standard PO header with `Project-Id-Version: kscreen`, `Language: ga`, and Gaelic plural rule: `nplurals=5`.
  - UI strings cover calibration wizard controls (`Next`, `Cancel`, `Done`), accessibility descriptions, luminance text, and Windows-HDR compatibility option.
  - `%1` placeholders (e.g., `cd/m²`) must be preserved exactly in translations.
- **Dependencies**:
  - Extracted from C++/QML source (`hdrcalibrator.cpp`, `Main.qml`).
  - Uses KDE i18n context markers (`msgctxt`, `kde-format`) and runtime substitution.
- **Integration role**: Supplies localized text for HDR calibration UX, including accessibility labels/tooltips and multi-step guidance.
- **Risks**:
  - All `msgstr` are empty: runtime will fall back to source language.
  - Placeholder/unit mishandling could break formatting or clarity in translated builds.
- **Study notes**:
  - Pay attention to nuanced brightness wording and warning text about max average brightness.
  - Verify translator entries (`NAME/EMAIL OF TRANSLATORS`) before release-quality locale packaging.

### `sources/desktop/kscreen/po/ga/kcm_kscreen.po`
- **Purpose**: Main Irish Gaelic localization file for KScreen KCM (display settings module) across backend messages and extensive QML UI.
- **Important symbols/configuration**:
  - PO header includes `POT-Creation-Date: 2026-05-08`.
  - Covers core display controls: resolution, scale, refresh rate, adaptive sync, overscan, RGB range, HDR/EDR, color profiles, brightness/DDC-CI, screen arrangement, primary output, restart/revert flows, and error states.
  - Includes pluralized countdown message (`Will revert... %1 second(s)`), many `%1` placeholders, and context-rich `msgctxt`.
- **Dependencies**:
  - C++ sources (`kcm.cpp`, `output_model.cpp`) and many QML components (`ui/main.qml`, `ui/OutputPanel.qml`, etc.).
  - KDE formatting layers (`kde-format`, `kde-kuit-format`) including inline markup tags like `<nl/>`.
- **Integration role**: Central locale layer for display configuration UI/logic messaging, including advanced HDR/color and legacy X11 scaling behavior text.
- **Risks**:
  - Empty translations across a large surface area; Gaelic users see untranslated UI.
  - High placeholder density raises risk of translation-time substitution errors.
  - KUIT markup must be preserved to avoid malformed tooltips/help text.
- **Study notes**:
  - Prioritize critical interaction strings first: apply/revert warnings, backend errors, and high-impact toggles (HDR, brightness, scale).
  - Validate terminology consistency across related controls (HDR, color resolution, adaptive features).

### `sources/desktop/kscreen/po/ga/kscreen_common.po`
- **Purpose**: Shared/common Irish Gaelic strings reused by KScreen components (layout action labels and built-in screen naming).
- **Important symbols/configuration**:
  - Minimal catalog with display mode actions (`Mirror`, `Extend left/right`, etc.) and `Built-in Screen`.
  - Header has Gaelic plural rule though no pluralized entries in this file.
- **Dependencies**:
  - Referenced from `osdaction.cpp` and `utils.cpp`.
- **Integration role**: Provides baseline action labels likely surfaced in OSD/quick layout selection flows.
- **Risks**:
  - Untranslated core action labels reduce usability in fast-switch display workflows.
- **Study notes**:
  - Keep directional wording precise (`left/right of built-in screen`) to avoid user misconfiguration.

### `sources/desktop/kscreen/po/ga/kscreen_osd.po`
- **Purpose**: Irish Gaelic localization for KScreen OSD-specific UI text.
- **Important symbols/configuration**:
  - Single tooltip string: “Configure displays in more detail”.
  - Source location: `qml/OsdSelector.qml:108`.
- **Dependencies**:
  - OSD QML selector component and KDE i18n extraction.
- **Integration role**: Localizes affordance from quick OSD to full display configuration.
- **Risks**:
  - Even single-string untranslated file causes mixed-language OSD experience.
- **Study notes**:
  - Small file; easy candidate for quick completion and QA.

### `sources/desktop/kscreen/po/ga/plasma_applet_org.kde.kscreen.po`
- **Purpose**: Irish Gaelic localization for Plasma KScreen applet, especially presentation mode and quick display actions.
- **Important symbols/configuration**:
  - Strings for enabling presentation mode, enforcement reasons from apps, applet entry point to display settings, and screen layout constraints.
  - Includes pluralized enforcement message with `%1/%2` placeholders and contextual `msgctxt`.
- **Dependencies**:
  - QML applet files (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`) and KDE plural/context handling.
- **Integration role**: Localizes user-facing quick settings in Plasma panel widget for display behavior and anti-sleep presentation mode.
- **Risks**:
  - Empty translations affect frequent panel interactions.
  - Plural/context strings are easy to mistranslate due to variable ordering and grammar.
- **Study notes**:
  - Validate Gaelic plural forms against `%1 other application(s)` patterns.
  - Ensure clarity of power-management implications in presentation mode warning text.

