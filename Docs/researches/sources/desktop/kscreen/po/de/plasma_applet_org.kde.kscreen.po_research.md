# Research: sources/desktop/kscreen/po/de/plasma_applet_org.kde.kscreen.po

Source group: `group-010831-2087519c2315`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/po/de/hdrcalibrator.po`
- **Purpose:** German localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/config:**
  - PO header tracks catalog lifecycle (`POT-Creation-Date: 2026-05-07`, `PO-Revision-Date: 2026-04-21`).
  - Uses `msgctxt` for UI semantics (`@title:window`, `@action:button`, accessibility descriptions).
  - Parameterized strings use `%1` (`%1cd/m²`) and must preserve placeholders/units.
- **Dependencies:** KDE i18n/gettext pipeline; runtime strings consumed by QML/C++ in HDR calibrator UI.
- **Integration role:** Provides localized step-by-step HDR brightness calibration UX, including Windows-HDR compatibility option text and explanatory tooltips.
- **Risks:**
  - Two visible typos: `"Kablibrierungsprozess"` (should likely be `Kalibrierungsprozess`).
  - Mixed spacing around `%1 cd/m²` vs `%1cd/m²` could cause formatting inconsistency if source formatting changes.
  - Obsolete (`#~`) entries indicate recent wording/feature changes; stale terminology can leak into future merges.
- **Study notes:** Verify placeholder fidelity and accessibility-context strings first; HDR calibration text has nuanced technical meaning and is regression-prone.

### `sources/desktop/kscreen/po/de/kcm_kscreen.po`
- **Purpose:** Main German localization for KScreen KCM (Display Configuration module), covering backend errors, screen arrangement, scaling, HDR/EDR, color management, brightness, and legacy X11 behavior.
- **Important symbols/config:**
  - Large catalog with many context-tagged labels/tooltips (`@label`, `@info`, `@option:check`, `@item:inlistbox`).
  - Plural handling present (`msgid_plural` for countdown).
  - KUIT markup (`<nl/>`) appears in many tooltips and must remain syntactically valid.
  - Many `%1/%2/%3` placeholders and percentage formats (`%1%`, `%1 Hz`, `%1 × %2`).
- **Dependencies:** QML UI files (`ui/*.qml`) and C++ model/controller (`kcm.cpp`, `output_model.cpp`); KDE formatting and accessibility contexts.
- **Integration role:** This is the primary user-facing translation layer for display settings in Plasma; it bridges technical display concepts into localized UI copy.
- **Risks:**
  - Terminology consistency risk across complex domains (HDR, ICC, adaptive sync, RGB range, ABM, EDR).
  - Likely typo in tooltip: translated `DCC/CI` where source is `DDC/CI`.
  - Performance/accuracy warnings are nuanced; mistranslation could mislead user decisions.
  - Large obsolete block (`#~`) suggests rapid feature evolution and potential drift.
- **Study notes:** Prioritize QA on placeholder integrity, KUIT markup, and hardware-feature terms; compare with current upstream English strings after POT bumps.

### `sources/desktop/kscreen/po/de/kscreen_common.po`
- **Purpose:** Shared German strings for common KScreen actions (display switch modes and generic labels).
- **Important symbols/config:**
  - Compact catalog with action labels from `osdaction.cpp` and `utils.cpp`.
  - Header uses standard plural form config (`nplurals=2`), though active strings are mostly singular.
- **Dependencies:** Common KScreen components used by OSD/action logic.
- **Integration role:** Supplies canonical localized wording for display-mode switching options reused across modules.
- **Risks:**
  - Historical fuzzy/obsolete entries indicate prior ambiguity in OSD wording.
  - Small file, but wording precision matters because these are short high-visibility action labels.
- **Study notes:** Keep this catalog aligned with OSD/apply-action semantics to avoid conflicting wording across modules.

### `sources/desktop/kscreen/po/de/kscreen_osd.po`
- **Purpose:** German localization for KScreen OSD selector UI.
- **Important symbols/config:**
  - Minimal catalog currently containing one tooltip (`qml/OsdSelector.qml:108`).
  - Standard PO metadata; `POT-Creation-Date: 2025-12-22`, revision in 2026.
- **Dependencies:** OSD QML component.
- **Integration role:** Provides localized affordance from quick OSD to detailed display configuration.
- **Risks:**
  - Tiny catalog can lag silently if new OSD strings are added and not translated.
- **Study notes:** Monitor POT updates closely; low string volume makes completeness checks straightforward.

### `sources/desktop/kscreen/po/de/plasma_applet_org.kde.kscreen.po`
- **Purpose:** German translation for the Plasma KScreen applet (presentation mode + quick screen layout controls).
- **Important symbols/config:**
  - Includes pluralized enforcement message (`%2 and %1 other application(s)`).
  - References `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
  - Header shows mismatch signal: `POT-Creation-Date: 2026-05-04` but `PO-Revision-Date: 2023-01-08`.
- **Dependencies:** Plasma applet QML and KDE i18n formatting.
- **Integration role:** Localizes tray/applet-level display controls and presentation-mode status messaging.
- **Risks:**
  - Revision date is old relative to POT date, suggesting potential untranslated/new strings or outdated phrasing.
  - Plural/context-heavy presentation-mode strings are easy to break if placeholders reorder.
- **Study notes:** Run translation completeness checks for this catalog first; it is the strongest candidate for drift.

