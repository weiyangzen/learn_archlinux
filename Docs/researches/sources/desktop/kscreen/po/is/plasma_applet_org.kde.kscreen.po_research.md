# Research: sources/desktop/kscreen/po/is/plasma_applet_org.kde.kscreen.po

Source group: `group-010848-c9504d0e5723`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/po/is/hdrcalibrator.po`

- **Purpose:** Icelandic localization for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/configuration:**  
  - PO header metadata (`Project-Id-Version`, `POT-Creation-Date: 2026-05-07`, `Language: is`, plural rule `nplurals=2; plural=n != 1`).  
  - UI/action strings for calibration wizard: `Next`, `Cancel`, `Done`, accessibility descriptions, luminance labels (`%1cd/m²`), Windows HDR compatibility checkbox.
- **Dependencies:** KDE i18n/gettext pipeline (`kde-format`, `msgctxt`), and source message keys from QML/C++ line references.
- **Integration role:** Supplies translated runtime text for the HDR brightness calibration UX, including explanatory copy and accessibility text.
- **Risks:**  
  - `%1` placeholder and unit formatting (`cd/m²`) must stay exact.  
  - Smart quotes/in-quote escaping (`“100%”`) may drift across locales if tooling normalizes inconsistently.  
  - Long instructional strings can break UI layout in narrow dialogs.
- **Study notes:** Good coverage of calibration semantics (max luminance, paper white, cross-platform calibration conflict note). Check consistency of “litkvörðun” terminology across other KScreen PO files.

---

### `sources/desktop/kscreen/po/is/kcm_kscreen.po`

- **Purpose:** Main Icelandic translation catalog for the KScreen KCM (Display Configuration module), spanning backend errors and extensive QML UI text.
- **Important symbols/configuration:**  
  - Header indicates active template (`POT-Creation-Date: 2026-05-08`) and Icelandic plural forms.  
  - High-impact UI domains: output arrangement, scaling, refresh, HDR/EDR, ICC profile handling, adaptive sync, RGB range, brightness/DDC-CI, screen tearing, X11 legacy scaling.  
  - Multiple `%1`/`%2` placeholders and pluralized countdown strings.
- **Dependencies:**  
  - C++ message sources (`kcm.cpp`, `output_model.cpp`) plus many QML files under `ui/`.  
  - KDE formatting contexts (`@label`, `@info:tooltip`, `kde-kuit-format` with `<nl/>` markup).
- **Integration role:** Core localized text surface for the display settings applet/KCM; covers both basic and advanced display pipeline controls.
- **Risks:**  
  - Two entries appear untranslated (`Adaptive Backlight Modulation`, tooltip for it), producing mixed-language UI.  
  - KUIT markup and placeholders must remain intact to avoid runtime formatting issues.  
  - Technical terms (HDR/EDR/ICC/DDC-CI, matrix+shaper) require terminology consistency to avoid user confusion.
- **Study notes:** This file is the richest source for feature discovery in KScreen UX; obsolete/fuzzy commented entries show recent wording migrations (e.g., SDR brightness phrasing, HDR/ICC constraints).

---

### `sources/desktop/kscreen/po/is/kscreen_common.po`

- **Purpose:** Shared/common Icelandic strings used across KScreen components, especially quick display-mode actions.
- **Important symbols/configuration:**  
  - Action labels from `osdaction.cpp` (`Only external`, `Only built-in`, `Mirror`, `Extend left/right`, `Leave unchanged`).  
  - Shared device label from `utils.cpp` (`Built-in Screen`).
- **Dependencies:** Common C++ helpers (`osdaction.cpp`, `utils.cpp`) consumed by OSD/workflow logic.
- **Integration role:** Provides canonical wording for cross-component display switching actions.
- **Risks:**  
  - If wording diverges from KCM/applet terms, users may see inconsistent command semantics between OSD and settings UI.  
  - Deprecated commented entries suggest historical terminology drift.
- **Study notes:** Small but high-leverage catalog; useful baseline for checking consistency in other Icelandic PO files.

---

### `sources/desktop/kscreen/po/is/kscreen_osd.po`

- **Purpose:** Icelandic localization for KScreen OSD selector UI.
- **Important symbols/configuration:** Single tooltip string in `qml/OsdSelector.qml:108` (“Configure displays in more detail”).
- **Dependencies:** QML OSD component and KDE i18n extraction.
- **Integration role:** Bridges quick OSD interactions to full display configuration by labeling the “more detailed config” action.
- **Risks:** Minimal file scope; primary risk is mismatch with wording used in KCM/applet entry points.
- **Study notes:** Very sparse catalog; likely a focused domain PO split rather than missing extraction.

---

### `sources/desktop/kscreen/po/is/plasma_applet_org.kde.kscreen.po`

- **Purpose:** Icelandic strings for the Plasma KScreen applet (tray/widget), including presentation mode and screen layout quick actions.
- **Important symbols/configuration:**  
  - Applet actions (`Configure Display Settings…`, `Enable Presentation Mode`).  
  - Presentation enforcement messages with plural handling and optional reason text.  
  - Screen layout panel guidance for multi-display precondition.
- **Dependencies:** QML files (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`) and KDE plural/context formatting.
- **Integration role:** User-facing control surface in Plasma shell for quick display actions and presentation behavior.
- **Risks:**  
  - `PO-Revision-Date` (2023-12-02) is older than template date (2026-05-04), so newer strings may be missing/stale elsewhere.  
  - Pluralized enforcement messages rely on correct `%1/%2` ordering; fragile if placeholders are edited.
- **Study notes:** Good source for understanding non-KCM display UX (status, quick toggles, policy messaging). Check for translation freshness versus newer KScreen feature additions.

