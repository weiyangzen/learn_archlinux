# Research: sources/desktop/kscreen/po/eo/plasma_applet_org.kde.kscreen.po

Source group: `group-010834-b350835e4533`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/po/eo/kcm_kscreen.po`
- **Purpose:** Esperanto localization catalog for the KScreen display settings module (KCM), covering backend errors plus most QML UI strings for output config, HDR/color, scaling, brightness, arrangement, and revert dialogs.
- **Important symbols/configuration:** Standard GNU gettext PO header (`Language: eo`, plural rule `n != 1`), many `msgctxt` disambiguations (UI role/tooltips/labels), pluralized countdown string (`msgid_plural`), and source anchors into `kcm.cpp`, `output_model.cpp`, and multiple `ui/*.qml` files.
- **Dependencies:** KDE i18n/gettext pipeline (`kde-format`, `kde-kuit-format` markup, `%1/%2` placeholders), runtime QML/UI text binding, and upstream POT extraction timestamps.
- **Integration role:** Provides end-user Esperanto text in Plasma Display Configuration KCM; loaded at runtime via KDE translation domain for this component.
- **Risks:**  
  - Multiple untranslated entries (`msgstr ""`) for newer UI strings (e.g., Collapse/Edit Arrangement, HDR calibration, color-resolution/EDR/DDC/CI-related texts).  
  - Several `#, fuzzy` entries indicate potentially stale or approximate translations.  
  - Header drift: `POT-Creation-Date` (2026-05-08) is newer than `PO-Revision-Date` (2025-03-15), so new strings likely incomplete.  
  - Terminology/quality issues visible in at least one string (apparent typo in built-in color profile tooltip).
- **Study notes:** Prioritize completion/review of untranslated HDR/EDR/brightness strings and fuzzy entries; run msgfmt/QA checks for placeholder and KUIT integrity; align terminology consistency for “output/display/device” across the file.

### `sources/desktop/kscreen/po/eo/kscreen_common.po`
- **Purpose:** Esperanto translations for shared/common KScreen strings, mainly OSD display-layout action labels and built-in screen naming.
- **Important symbols/configuration:** Small PO with `osdaction.cpp` and `utils.cpp` references; includes action labels like external-only, built-in-only, mirror, extend left/right, unchanged.
- **Dependencies:** Common KScreen domain consumers (OSD/action UIs), gettext/KDE i18n formatting.
- **Integration role:** Supplies reusable strings likely used by multiple KScreen surfaces beyond the KCM (e.g., shortcut/OSD flows).
- **Risks:**  
  - Several entries are `fuzzy`; “Mirror screens” and “Extend to left of built-in screen” are untranslated.  
  - `PO-Revision-Date` (2023-05-06) is significantly older than `POT-Creation-Date` (2025-11-17), indicating lag and potential UI English fallback.
- **Study notes:** Review/resolve all fuzzy markers, translate missing layout actions, and confirm consistency with wording used in the applet/KCM for layout concepts.

### `sources/desktop/kscreen/po/eo/plasma_applet_org.kde.kscreen.po`
- **Purpose:** Esperanto localization for the Plasma KScreen applet (system tray/widget), especially presentation mode messaging and quick navigation to display settings.
- **Important symbols/configuration:** PO header plus entries from `main.qml`, `PresentationModeItem.qml`, and `ScreenLayoutSelection.qml`; includes plural handling for “n other applications are enforcing presentation mode.”
- **Dependencies:** Plasma applet QML UI, KDE i18n runtime, placeholder/plural resolution.
- **Integration role:** User-facing translations for quick display controls and presentation-mode state/explanations in Plasma.
- **Risks:**  
  - Revision is old (`PO-Revision-Date` 2023-05-06) vs POT 2026-05-04; likely vulnerable to untranslated future additions.  
  - Typography/style consistency issue: translated “Configure Display Settings…” uses three dots `...` vs typographic ellipsis `…` used in source.
- **Study notes:** Re-sync against latest POT, check for newly introduced untranslated applet strings, and normalize punctuation/style conventions across Esperanto catalogs.

