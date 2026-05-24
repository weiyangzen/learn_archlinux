# Research: sources/desktop/kscreen/po/ja/plasma_applet_org.kde.kscreen.po

Source group: `group-010850-d6225ada1bd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kscreen/po/ja/hdrcalibrator.po`
- **Purpose**: Japanese localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`), including wizard navigation, accessibility labels, luminance guidance, and Windows-HDR compatibility messaging.
- **Important symbols/config**:
  - PO metadata: `Project-Id-Version: kscreen`, `Language: ja`, `Plural-Forms: nplurals=1; plural=0;`.
  - Context-rich keys (`msgctxt`) for UI semantics (`@title:window`, `@action:button`, accessibility descriptions).
  - Parameterized strings using `%1` (cd/m² values).
- **Dependencies**:
  - GNU gettext PO pipeline + KDE i18n formatting (`kde-format`).
  - Runtime callers in QML/C++ listed by source refs.
- **Integration role**: Supplies localized copy for HDR calibration UX in KScreen settings stack; affects clarity of calibration steps and warnings.
- **Risks**:
  - Two strings are untranslated (`msgstr ""`) around “100% brightness” instructions (with/without `%1`); likely English fallback in Japanese UI.
  - Mixed terminology nuance (e.g., “reference luminance / paper white” translation style) may need consistency review with other HDR UI.
- **Study notes**:
  - Verify fallback behavior for empty `msgstr` in this module.
  - Check whether `%1cd/m²` spacing/style is standardized across kscreen locales.

### FILE: `sources/desktop/kscreen/po/ja/kcm_kscreen.po`
- **Purpose**: Main Japanese localization for KScreen KCM (Display Configuration), covering backend errors, output model formatting, and extensive display/HDR/color/scale controls across many QML panels.
- **Important symbols/config**:
  - High coverage of UI contexts (`@label`, `@info:tooltip`, `@option:check`, etc.).
  - Plural handling via `msgid_plural` for revert countdown.
  - Parameterized formatting for resolution/rate/percent/bit depth (`%1`, `%2`, `%3`, `%4`).
  - Includes deprecated/obsolete entry (`#~`) indicating historical string evolution.
- **Dependencies**:
  - KCM C++ (`kcm.cpp`, `output_model.cpp`) + QML UI files (`ui/*.qml`).
  - KDE KUIT markup in tooltips (`<nl/>`) requiring translator-safe markup handling.
- **Integration role**: Core localization layer for Plasma Display Settings UX; directly impacts discoverability of advanced display functions (HDR, ICC, adaptive sync, DDC/CI, scaling behaviors).
- **Risks**:
  - Untranslated entries remain (e.g., HDR calibration precondition tooltip; adaptive backlight label/tooltip).
  - Terminology consistency risk across related concepts (“HDR brightness/明度”, “color intensity/彩度”, “accuracy/正確性”).
  - Some strings are performance-sensitive warnings; mistranslation could cause wrong user decisions.
- **Study notes**:
  - Prioritize filling empty `msgstr` for newly added power/color features.
  - Cross-check Japanese wording against UX intent for tradeoff settings (efficiency vs color accuracy).

### FILE: `sources/desktop/kscreen/po/ja/kscreen_common.po`
- **Purpose**: Shared Japanese strings for common KScreen actions/utilities (OSD quick layout actions and built-in screen label).
- **Important symbols/config**:
  - Minimal keyset from `osdaction.cpp` and `utils.cpp`.
  - Action names map directly to layout presets (external-only, built-in-only, mirror, extend left/right, unchanged).
- **Dependencies**:
  - Common runtime components used by OSD/action logic.
- **Integration role**: Provides canonical wording reused across multiple UI surfaces, helping consistency in quick display switching.
- **Risks**:
  - Likely typo/semantic issue: translation for “Extend to left of built-in screen” includes “スクリーンショット” (screenshot), which appears incorrect.
  - “右に拡大” may diverge from “extend” intent (“拡張” would be more parallel to left entry).
- **Study notes**:
  - Audit these common strings first; fixes propagate broadly to OSD-related UX.

### FILE: `sources/desktop/kscreen/po/ja/kscreen_osd.po`
- **Purpose**: Japanese localization for OSD selector tooltip.
- **Important symbols/config**:
  - Single contextual tooltip string at `qml/OsdSelector.qml:108`.
- **Dependencies**:
  - QML OSD selector component.
- **Integration role**: Bridges quick OSD to full display settings (“configure in more detail” affordance).
- **Risks**:
  - Very small file; easy to overlook during updates if more OSD strings are added later.
- **Study notes**:
  - Track POT updates to ensure this file does not silently drift behind added OSD text.

### FILE: `sources/desktop/kscreen/po/ja/plasma_applet_org.kde.kscreen.po`
- **Purpose**: Japanese localization for the KScreen Plasma applet (presentation mode status/actions and screen layout chooser text).
- **Important symbols/config**:
  - Pluralized enforcement message with app counts (`msgid_plural`).
  - App-provided reason interpolation (`%1`, `%2`) in enforcement strings.
- **Dependencies**:
  - Applet QML files: `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
- **Integration role**: User-facing tray/applet language for quick display control and presentation-mode behavior.
- **Risks**:
  - Header indicates stale translation metadata (`PO-Revision-Date: 2023-01-30`) vs POT date 2026-05-04; potential untranslated new strings not visible in this excerpt.
  - Older tooling metadata (`Lokalize 22.12.1`) may correlate with update lag.
- **Study notes**:
  - Run completeness check against current POT to identify missing/fuzzy entries.
  - Validate presentation-mode phrasing for clarity around forced state by apps.

