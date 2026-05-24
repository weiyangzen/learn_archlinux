# Research: sources/desktop/kscreen/po/sk/plasma_applet_org.kde.kscreen.po

Source group: `group-010866-3f57682a1775`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/po/sk/hdrcalibrator.po`
- **Purpose:** Slovak localization for the HDR calibration flow (`Main.qml`, `hdrcalibrator.cpp`) in KScreen.
- **Important symbols/config:** Standard PO header (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms`), KDE contexts (`@title:window`, `@action:button`, accessibility descriptions), and `%1` numeric placeholder for luminance (`cd/m²`).
- **Dependencies:** GNU gettext PO format, KDE i18n tooling (`kde-format`), runtime strings from QML/C++ source references.
- **Integration role:** Provides user-facing labels/instructions for HDR setup steps (next/cancel/done, luminance explanation, Windows-HDR compatibility checkbox).
- **Risks:**  
  - Translation quality drift in nuanced HDR wording (technical terms like paper white/reference luminance).  
  - Placeholder safety risk if `%1` is altered.  
  - Contains obsolete entries (`#~`) indicating recent source-string churn.
- **Study notes:** Compare active vs obsolete strings to track recent copy edits (notably apostrophe/quote normalization and duplicated guidance blocks).

### `sources/desktop/kscreen/po/sk/kcm_kscreen.po`
- **Purpose:** Main Slovak localization file for the KScreen Display Configuration KCM (backend errors + full QML settings UI).
- **Important symbols/config:**  
  - Extensive use of `msgctxt` to disambiguate UI semantics.  
  - Plural forms and pluralized timeout strings.  
  - Many parameterized values (`%1`, `%2`, `%3`, `%4`) and percentage displays.  
  - Accessibility/tooltips and rich text via `kde-kuit-format` (`<nl/>` tags).
- **Dependencies:** KCM backend (`kcm.cpp`, `output_model.cpp`) and multiple QML components (`OutputPanel.qml`, `Panel.qml`, etc.); gettext + KDE localization pipeline.
- **Integration role:** Defines nearly all display-settings UI text: resolution/refresh, HDR/EDR, scaling, color profile handling, DDC/CI brightness, adaptive sync, overscan, RGB range, and failure/revert flows.
- **Risks:**  
  - **Staleness:** `PO-Revision-Date` (2024) predates `POT-Creation-Date` (2026), so untranslated/new strings are likely.  
  - **Fuzzy/obsolete entries:** present near end; can leak inconsistent wording if reintroduced.  
  - **Format fragility:** placeholder order/count must match source; KUIT tags must remain valid.  
  - Minor punctuation inconsistencies (extra dots/quote style) may reduce polish.
- **Study notes:** This is the highest-impact Slovak file for display UX; prioritize QA around HDR/color-management terminology and warning/error messages.

### `sources/desktop/kscreen/po/sk/kscreen_common.po`
- **Purpose:** Shared/common Slovak strings for generic screen-layout actions and built-in screen naming.
- **Important symbols/config:** Minimal active catalog; action labels from `osdaction.cpp` and one utility label from `utils.cpp`.
- **Dependencies:** Common KScreen logic consumed by OSD/layout switching paths; gettext/KDE i18n.
- **Integration role:** Supplies concise canonical labels for layout modes (external only, built-in only, mirror, extend left/right, unchanged).
- **Risks:**  
  - `PO-Revision-Date` (2023) behind `POT-Creation-Date` (2025) suggests possible lag.  
  - Short imperative strings are easy to mistranslate semantically (left/right/built-in distinctions).
- **Study notes:** Because strings are reused in quick-switch UX, consistency with applet/OSD terminology is important.

### `sources/desktop/kscreen/po/sk/kscreen_osd.po`
- **Purpose:** Slovak localization for the KScreen OSD module; currently contains a single tooltip string.
- **Important symbols/config:** Standard PO metadata; one `msgctxt "@info:tooltip"` entry from `qml/OsdSelector.qml`.
- **Dependencies:** OSD QML component and gettext/KDE translation system.
- **Integration role:** Adds guidance text in OSD entry point to open more detailed display configuration.
- **Risks:** Very low technical risk due to single string; main risk is translation staleness if OSD expands and this file is not maintained.
- **Study notes:** Good sentinel file for checking whether OSD feature growth is being mirrored in locale coverage.

### `sources/desktop/kscreen/po/sk/plasma_applet_org.kde.kscreen.po`
- **Purpose:** Slovak localization for the Plasma KScreen applet (panel widget), especially presentation mode and quick display actions.
- **Important symbols/config:**  
  - Applet-level strings from `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.  
  - Pluralized enforcement message with two placeholders (`%1`, `%2`) and singular/plural variants.
- **Dependencies:** Plasma applet QML UI + KScreen backend state exposure; gettext/KDE i18n.
- **Integration role:** User-facing text for enabling presentation mode, explaining side effects (prevent suspend/screen-off), and launching display settings/layout selection.
- **Risks:**  
  - **Staleness:** `PO-Revision-Date` (2022) vs `POT-Creation-Date` (2026) indicates likely missing/new strings.  
  - Plural grammar correctness is critical in enforcement notifications.  
  - Terminology consistency risk between “presentation mode” strings here and elsewhere in Plasma.
- **Study notes:** Prioritize update sweep; this file is likely under-maintained relative to active source changes.

