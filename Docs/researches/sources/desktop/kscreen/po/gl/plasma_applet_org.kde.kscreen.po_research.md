# Research: sources/desktop/kscreen/po/gl/plasma_applet_org.kde.kscreen.po

Source group: `group-010841-83a6820ad312`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/po/gl/hdrcalibrator.po`
- **Purpose**: Galician localization catalog for the HDR calibration flow (`hdrcalibrator.cpp`, `Main.qml`) in KScreen.
- **Important symbols/config**:
  - PO metadata declares `Language: gl`, `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Uses `kde-format` and contextual markers (`@title:window`, `@action:button`, accessibility descriptions).
  - Runtime placeholders like `%1cd/m²` must stay intact.
  - Contains `#, fuzzy` entries and several empty `msgstr` values (untranslated).
- **Dependencies**:
  - KDE i18n/gettext pipeline (Lokalize-generated PO).
  - Source string keys from QML/C++ references (line-anchored).
- **Integration role**:
  - Supplies translated UI text for HDR calibration wizard steps, warnings, and compatibility toggle behavior.
- **Risks**:
  - Fuzzy/untranslated entries can degrade UX consistency (fallback to source language).
  - HDR wording is nuanced (max/average luminance); mistranslation could mislead calibration.
  - Unit formatting (`cd/m²`) and `%1` substitution correctness are critical.
- **Study notes**:
  - Prioritize review of fuzzy strings around brightness guidance and “Finish the calibration process”.
  - Validate accessibility descriptions and line-break semantics in long instructional strings.

### `sources/desktop/kscreen/po/gl/kcm_kscreen.po`
- **Purpose**: Main Galician translation catalog for KScreen KCM (Display Configuration module), covering backend errors and extensive QML UI.
- **Important symbols/config**:
  - Rich use of `msgctxt` for UI semantics and accessibility.
  - Many parameterized strings (`%1`, `%2`, `%1%`, `%1 × %2`, pluralized countdown).
  - Includes `kde-kuit-format` strings with `<nl/>` markup.
  - Newer feature vocabulary present: HDR/EDR, adaptive sync, color accuracy/performance tradeoffs, DDC/CI, adaptive brightness, color bit depth limits.
  - Several entries are `fuzzy` or empty `msgstr`.
- **Dependencies**:
  - KCM backend/frontend sources (`kcm.cpp`, `output_model.cpp`, multiple `ui/*.qml`).
  - KDE translation framework and KUIT rendering.
- **Integration role**:
  - Central localization layer for user-facing display management: arrangement, scaling, color management, brightness, refresh, and policy warnings.
- **Risks**:
  - Catalog size and feature churn raise regression risk (stale or partially updated strings).
  - Formatting-sensitive strings (`%`, multiplication symbol, non-breaking spaces, KUIT tags) can break presentation if altered.
  - Performance/quality option tooltips are technical; inaccurate translation could cause wrong user choices.
- **Study notes**:
  - Audit all fuzzy/untranslated items first (notably newer color/performance/brightness tooltips).
  - Cross-check plural handling and accelerator markers (`&Keep`, `&Revert`) in Galician UI conventions.

### `sources/desktop/kscreen/po/gl/kscreen_common.po`
- **Purpose**: Shared Galician strings for common KScreen actions (OSD layout switching and built-in screen naming).
- **Important symbols/config**:
  - Short action labels mapped from `osdaction.cpp` and `utils.cpp`.
  - Includes archived obsolete strings (`#~`) showing historical naming and OSD phrasing.
- **Dependencies**:
  - Common KScreen runtime components that surface display-switch actions.
- **Integration role**:
  - Provides concise labels used across OSD/action surfaces, likely reused by multiple UI entry points.
- **Risks**:
  - Action labels must stay unambiguous; minor wording drift can confuse layout switching.
  - Obsolete strings indicate behavior/history changes; maintainers must avoid resurrecting deprecated terminology accidentally.
- **Study notes**:
  - Verify consistency with current applet/KCM terminology for “mirror/extend/external only”.

### `sources/desktop/kscreen/po/gl/plasma_applet_org.kde.kscreen.po`
- **Purpose**: Galician localization for the Plasma KScreen applet (tray/popup), especially presentation mode and quick layout controls.
- **Important symbols/config**:
  - Strings sourced from `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
  - Pluralized enforcement message with `%1/%2` placeholders.
  - Metadata appears older (`PO-Revision-Date: 2023-05-01`) than POT date (2026-05-04).
- **Dependencies**:
  - Plasma applet QML components and KDE i18n runtime.
- **Integration role**:
  - Localizes quick-access display/presentation controls outside full KCM.
- **Risks**:
  - Older revision timestamp suggests potential lag versus current source strings.
  - Presentation-mode enforcement messages are state-sensitive; placeholder/order mistakes would reduce clarity.
- **Study notes**:
  - Compare against current POT to detect untranslated additions since 2023.
  - Validate plural branch readability for “n other applications” phrasing in Galician.

