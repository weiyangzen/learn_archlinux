# Research: sources/desktop/kscreen/po/zh_CN/plasma_applet_org.kde.kscreen.po

Source group: `group-010877-0b2a0f990015`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kscreen/po/zh_CN/hdrcalibrator.po`

- **Purpose**: Simplified Chinese localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/config**:
  - PO metadata includes Crowdin linkage and `Plural-Forms: nplurals=1; plural=0;` (Chinese singular form handling).
  - Accessibility-focused entries are present (`@info accessible description...`), not only visible labels.
  - Parameterized strings use `%1` (e.g., `%1cd/m²`) and must preserve runtime substitution.
- **Dependencies**:
  - KDE i18n pipeline (`kde-format`, msgctxt conventions).
  - UI/QML element text IDs in `Main.qml` and window title in C++.
- **Integration role**:
  - Supplies user-facing and assistive text for the HDR wizard: navigation, luminance guidance, Windows-HDR compatibility option, completion flow.
- **Risks**:
  - Placeholder/unit formatting correctness (`%1cd/m²` without spacing) must match source expectations.
  - Tone/precision in calibration instructions directly affects user behavior and calibration quality.
  - Two similar long guidance strings (with/without max average brightness sentence) can drift semantically over time.
- **Study notes**:
  - Check consistency of terminology: “亮度”, “参考亮度 / 白纸亮度”, “HDR 校准”.
  - Validate that accessible-description translations remain action-oriented and not purely literal.

## FILE: `sources/desktop/kscreen/po/zh_CN/kcm_kscreen.po`

- **Purpose**: Main Simplified Chinese localization for the KScreen Settings KCM UI and display configuration workflows.
- **Important symbols/config**:
  - Covers C++ backend errors (`kcm.cpp`, `output_model.cpp`) plus extensive QML UI text (`ui/*.qml`).
  - Heavy use of contexts (`@label`, `@info:tooltip`, `@option:check`) and plural message handling.
  - Many formatted tokens `%1`, `%2`, `%3`, `%4`, plus `%1%`, resolution templates, and no-break-space formatting patterns.
- **Dependencies**:
  - Tight coupling to KScreen backend capabilities (HDR, EDR, DDC/CI, adaptive sync, ICC profiles, overscan, RGB range, ABM, scaling modes).
  - Depends on runtime hardware/driver state messaging surfaced in QML.
- **Integration role**:
  - This is the largest localization surface for display settings: arrangement, priorities, scaling, color pipeline, brightness controls, restart/revert safety prompts.
- **Risks**:
  - Placeholder ordering/units are high-risk due to many parameterized technical strings.
  - Terminology consistency risk across related concepts: “色彩准确性”, “色彩分辨率”, “特性文件”, “刷新率”, “全局缩放率”.
  - UX risk if warning tooltips become softer/harder than source intent (performance impact, driver limitations, dock constraints).
  - Translation appears older (`PO-Revision-Date: 2024-04-22`) than POT creation (2026-05-08), suggesting potential untranslated/fuzzy gaps in full file lifecycle.
- **Study notes**:
  - Prioritize audit of HDR/color-management cluster (`OutputPanel.qml` ~280 onward) for term consistency and technical correctness.
  - Verify punctuation/spacing uniformity in percent/resolution strings, especially mixed Latin/CJK and non-breaking spaces.

## FILE: `sources/desktop/kscreen/po/zh_CN/kscreen_common.po`

- **Purpose**: Shared/common KScreen action labels in Simplified Chinese, likely reused by multiple components.
- **Important symbols/config**:
  - Small catalog with display mode actions from `osdaction.cpp` and generic device label from `utils.cpp`.
- **Dependencies**:
  - Common action model for screen switching logic (external only, built-in only, mirror, extend left/right, unchanged).
- **Integration role**:
  - Provides canonical wording for core layout-switch actions across OSD/shortcut-driven display mode changes.
- **Risks**:
  - High visibility strings; inconsistency here propagates across components.
  - “Built-in Screen” translation uses “内置屏幕” while other files often use “内建屏幕/显示器”; possible terminology drift.
- **Study notes**:
  - Create and enforce a preferred glossary for “built-in/internal display” across all KScreen PO files.

## FILE: `sources/desktop/kscreen/po/zh_CN/kscreen_osd.po`

- **Purpose**: Simplified Chinese localization for KScreen OSD UI fragment(s).
- **Important symbols/config**:
  - Contains one tooltip entry (`qml/OsdSelector.qml:108`) for jumping to detailed display settings.
- **Dependencies**:
  - OSD selector UI and action routing to full configuration module.
- **Integration role**:
  - Bridges quick OSD actions and deeper settings entry point.
- **Risks**:
  - Very small file; easy to overlook during translation QA, but string is high-frequency in quick settings context.
- **Study notes**:
  - Ensure wording matches entry labels used in applet/KCM to avoid “Configure Display Settings” phrasing divergence.

## FILE: `sources/desktop/kscreen/po/zh_CN/plasma_applet_org.kde.kscreen.po`

- **Purpose**: Simplified Chinese localization for Plasma KScreen applet (tray/widget), including presentation mode and layout selection text.
- **Important symbols/config**:
  - Includes singular/plural enforcement messages with `%1/%2` app-name/count interpolation.
  - References `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
- **Dependencies**:
  - Applet state from power/display management (presentation mode), and current number of connected displays.
- **Integration role**:
  - User-facing quick-control layer for display settings and presentation-mode toggles, complementing full KCM.
- **Risks**:
  - Pluralized enforcement strings are easy to mistranslate semantically in Chinese despite single plural form rule.
  - “强制执行演示模式” may read technical/stiff; consistency with behavior messaging matters.
- **Study notes**:
  - Validate coherence between applet phrasing and KCM phrasing for settings entry/action naming.
  - Re-check translation freshness (`PO-Revision-Date: 2024-04-22` vs POT 2026-05-04).

