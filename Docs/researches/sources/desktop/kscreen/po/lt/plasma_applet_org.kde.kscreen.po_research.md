# Research: sources/desktop/kscreen/po/lt/plasma_applet_org.kde.kscreen.po

Source group: `group-010853-56d403b10fda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kscreen/po/lt/hdrcalibrator.po`

- **Purpose**: Lithuanian localization for the HDR calibration flow (window title, wizard buttons, accessibility descriptions, HDR luminance guidance text).
- **Important symbols/config**:
  - Header: `Language: lt`, Lithuanian `Plural-Forms` (4 forms), `POT-Creation-Date: 2026-05-07`.
  - High-value strings with runtime placeholders: `%1cd/m²` (must preserve `%1` and unit formatting).
  - Context tags (`msgctxt`) distinguish UI roles (`@action:button`, `@title:window`, accessibility hints).
- **Dependencies**:
  - KDE i18n/gettext pipeline (`kde-format`), bound to `Main.qml` and `hdrcalibrator.cpp` source message IDs.
- **Integration role**:
  - Provides end-user text for HDR setup UX in KScreen; directly impacts calibration comprehension and accessibility prompts.
- **Risks**:
  - Placeholder/unit corruption risk (`%1cd/m²`) if edited incorrectly.
  - Contains obsolete (`#~`) historical strings; translation drift can hide changed source intent.
  - Auto-generated translator metadata (`Your names`/`Your emails`) indicates limited human curation.
- **Study notes**:
  - Validate all `%1` placeholders and sentence tone consistency for safety-critical brightness guidance.
  - Compare active vs obsolete strings to see how HDR terminology evolved (“maximum average brightness” vs current wording).

---

### FILE: `sources/desktop/kscreen/po/lt/kcm_kscreen.po`

- **Purpose**: Main Lithuanian localization for KScreen KCM (Display Settings module): output arrangement, scaling, HDR/EDR, color profile, adaptive sync, brightness, DDC/CI, legacy X11 behavior, error/revert dialogs.
- **Important symbols/config**:
  - Header: `POT-Creation-Date: 2026-05-08`, recent `PO-Revision-Date: 2026-05-17`.
  - Heavy use of `msgctxt` for disambiguation and accessibility semantics.
  - Plurals for countdown/revert messaging and many `%1` placeholders (`Hz`, `%`, resolutions, bits-per-color).
  - `kde-kuit-format` entries include `<nl/>` markup; must remain valid.
- **Dependencies**:
  - Connected to C++ (`kcm.cpp`, `output_model.cpp`) and many QML files under `ui/`.
  - Uses KDE translation formatting rules (`kde-format`, KUIT markup).
- **Integration role**:
  - Primary text layer for display configuration UX across Plasma; influences correctness of advanced options explanation (HDR, ICC, RGB range, tearing).
- **Risks**:
  - Large surface area increases regression risk from placeholder mismatch or context confusion.
  - Obsolete/fuzzy entries at bottom indicate ongoing string churn; stale translations may survive if sync is incomplete.
  - Technical strings (dock-limited color depth, driver limitations) require precise wording; mistranslation can mislead troubleshooting.
- **Study notes**:
  - Prioritize QA on entries with `%1`, plural rules, and KUIT `<nl/>`.
  - Cross-check terminology consistency across related controls: “HDR”, “EDR”, “color accuracy”, “global scale”, “legacy applications (X11)”.
  - Review whether old fuzzy items were intentionally removed or need reintroduction after upstream changes.

---

### FILE: `sources/desktop/kscreen/po/lt/kscreen_common.po`

- **Purpose**: Shared Lithuanian strings for common display-switch/OSD actions (external only, built-in only, mirror, extend left/right, unchanged).
- **Important symbols/config**:
  - Header: `POT-Creation-Date: 2025-11-17`, `PO-Revision-Date: 2025-09-04`.
  - Small key set mapped from `osdaction.cpp` and `utils.cpp`.
- **Dependencies**:
  - Common runtime OSD/action components in KScreen stack; gettext + KDE formatting.
- **Integration role**:
  - Supplies concise text for hotkey/display-switch workflows and on-screen display naming.
- **Risks**:
  - Because strings are short and action-oriented, ambiguity in wording can cause user mistakes during display switching.
  - Obsolete/fuzzy historical OSD strings suggest migration history; possible mismatch if old code paths resurface.
- **Study notes**:
  - Verify directional phrases (“left/right of built-in screen”) remain aligned with current UI conventions.
  - Keep “Built-in Screen” naming consistent with other modules to avoid mixed terminology.

---

### FILE: `sources/desktop/kscreen/po/lt/plasma_applet_org.kde.kscreen.po`

- **Purpose**: Lithuanian localization for Plasma KScreen applet text, especially presentation mode status/explanations and quick access to display settings.
- **Important symbols/config**:
  - Header shows `POT-Creation-Date: 2026-05-04` but old `PO-Revision-Date: 2021-12-13` (potentially stale).
  - Pluralized enforcement message with `%1`/`%2` app name/count placeholders.
- **Dependencies**:
  - QML applet files (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`); KDE i18n runtime.
- **Integration role**:
  - User-facing tray/applet communication for presentation-mode behavior and multi-display layout availability.
- **Risks**:
  - Stale revision date vs newer POT date strongly suggests untranslated/new strings risk.
  - Placeholder order in plural enforcement messages is sensitive; errors would produce confusing app attribution.
- **Study notes**:
  - Audit for missing/fallback English entries given age gap.
  - Verify presentation-mode policy wording matches current power-management behavior and app-enforced state semantics.

