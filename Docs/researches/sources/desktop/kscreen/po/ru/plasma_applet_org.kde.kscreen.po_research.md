# Research: sources/desktop/kscreen/po/ru/plasma_applet_org.kde.kscreen.po

Source group: `group-010864-e3cd9c14cfa7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kscreen/po/ru/hdrcalibrator.po`

- **Purpose**: Russian localization catalog for the HDR calibration wizard (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/config**:
  - Header metadata: `POT-Creation-Date: 2026-05-07`, `PO-Revision-Date: 2026-02-27`, `Plural-Forms` for Russian (`nplurals=4`).
  - UI keys include calibration flow controls (`Next`, `Cancel`, `Done`), guidance text for maximum/reference luminance, and Windows HDR compatibility toggle.
  - Placeholder usage: `%1` in luminance strings (`%1cd/m²`), requiring runtime numeric substitution.
- **Dependencies**:
  - Gettext PO pipeline and KDE i18n context handling (`msgctxt`, `kde-format`).
  - QML/C++ callsites referenced by source locations.
- **Integration role**: Supplies localized strings for HDR setup UX and accessibility descriptions in the calibration dialog.
- **Risks**:
  - Unit spacing inconsistency (`%1cd/m²` vs translated `%1 кд/м²`) depends on source formatting.
  - Calibration guidance text is high-impact UX; mistranslation can cause incorrect brightness setup.
  - Contains obsolete (`#~`) entries that can confuse maintenance if not cleaned.
- **Study notes**:
  - Verify `%1` placeholder and punctuation consistency across all luminance messages.
  - Check whether source and translation intentionally distinguish “maximum luminance” vs older “maximum average brightness”.

---

### FILE: `sources/desktop/kscreen/po/ru/kcm_kscreen.po`

- **Purpose**: Main Russian localization for KScreen KCM (display settings module), covering backend errors plus large QML UI surface.
- **Important symbols/config**:
  - Header metadata: `POT-Creation-Date: 2026-05-08`, `PO-Revision-Date: 2026-02-21`, Russian plural rule with 4 forms.
  - Broad feature strings: output arrangement, scaling, refresh, HDR, EDR, ICC profile selection, adaptive sync/backlight, RGB range, overscan, DDC/CI brightness, X11 legacy scaling behavior.
  - Pluralized confirmation timer (`Will revert ... in %1 second(s)`).
  - Some entries currently untranslated (`msgstr ""`) for:
    - `Adaptive Backlight Modulation:`
    - `Adaptive backlight modulation reduces power use at the cost of color accuracy`
- **Dependencies**:
  - KCM C++ (`kcm.cpp`, `output_model.cpp`) and multiple QML files (`ui/*.qml`).
  - KDE translation context system (`msgctxt`) and KUIT markup (`<nl/>` fragments in tooltips).
- **Integration role**: Provides end-user language layer for almost all display-management controls in Plasma’s settings UI.
- **Risks**:
  - Missing translations produce mixed-language UI in Russian locale.
  - Dense technical tooltips (HDR/ICC/color depth) are easy to mistranslate and can mislead users on performance/quality tradeoffs.
  - Formatting issues in some translated sentences (missing space after period in a few strings) may reduce polish/readability.
  - Large obsolete block (`#~`) increases review noise.
- **Study notes**:
  - Prioritize filling untranslated adaptive-backlight strings.
  - Run QA for placeholder/token integrity (`%1`, `%1%`, `%1 × %2`, `&` accelerators, KUIT tags).
  - Compare terminology consistency for HDR/EDR, “color resolution/depth”, and “primary” across KScreen catalogs.

---

### FILE: `sources/desktop/kscreen/po/ru/kscreen_common.po`

- **Purpose**: Shared Russian localization for common KScreen actions, especially OSD display-switch actions.
- **Important symbols/config**:
  - Header metadata: `POT-Creation-Date: 2025-11-17`, `PO-Revision-Date: 2025-06-30`.
  - Core action strings in `osdaction.cpp`: external-only, built-in-only, mirror, extend left/right, unchanged.
  - Utility label in `utils.cpp`: `Built-in Screen`.
- **Dependencies**:
  - Common C++ components used by KScreen runtime/OSD logic.
  - KDE i18n infrastructure.
- **Integration role**: Centralizes baseline action labels reused by display-switch OSD and related shared UI.
- **Risks**:
  - Action wording must stay semantically precise; ambiguity here affects quick-switch behavior comprehension.
  - Obsolete/fuzzy entries suggest prior label churn; risk of drift if source semantics changed again.
- **Study notes**:
  - Confirm directional terms (“left/right of built-in”) align with current UX conventions in other locales/components.
  - Audit fuzzy historical entries only if cleanup effort is planned.

---

### FILE: `sources/desktop/kscreen/po/ru/plasma_applet_org.kde.kscreen.po`

- **Purpose**: Russian localization for the Plasma KScreen applet (tray widget), especially presentation mode and layout quick actions.
- **Important symbols/config**:
  - Header metadata is old relative to template: `POT-Creation-Date: 2026-05-04` vs `PO-Revision-Date: 2021-11-20`.
  - Strings include presentation mode status, enforcement messages with plural handling, and display settings shortcut.
- **Dependencies**:
  - QML applet files (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`).
  - KDE pluralization and context handling.
- **Integration role**: Localizes quick-access display controls and user-facing explanations in the desktop panel applet.
- **Risks**:
  - Very stale revision date indicates likely untranslated/new strings and potential terminology mismatch with newer KCM wording.
  - Pluralized “%2 and %1 other application(s)” text is complex; high risk of grammatical or placeholder-order issues if source evolves.
- **Study notes**:
  - High-priority sync candidate with current POT due to 2021 revision timestamp.
  - Validate consistency of “presentation mode” phrasing against power-management/UI modules for cross-component coherence.

