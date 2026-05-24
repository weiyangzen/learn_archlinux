# Research: sources/desktop/kscreen/po/ml/plasma_applet_org.kde.kscreen.po

Source group: `group-010855-c891faa36614`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/ml/kcm_kscreen.po`

- **Purpose**: Malayalam (`ml`) gettext catalog for the KScreen KCM (System Settings display module). It localizes UI/error text for display configuration, scaling, color/HDR, brightness, arrangement, and output management.
- **Important symbols/configuration**:
  - PO header fields: `Project-Id-Version: kscreen`, `Language: ml`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Source bindings via references like `kcm.cpp`, `output_model.cpp`, and many QML files under `ui/`.
  - Uses `msgctxt` heavily to disambiguate identical strings (`None`, `%1%`, etc.).
  - Contains pluralized strings (`msgid_plural`) for countdown/revert and app-count messaging.
- **Dependencies**:
  - KDE i18n pipeline (gettext PO/POT workflow, `kde-format`/`kde-kuit-format` markers).
  - Runtime consumers in KScreen C++ + QML modules (`main.qml`, `OutputPanel.qml`, `Panel.qml`, etc.).
- **Integration role**:
  - Provides localized text for virtually all user-facing controls/warnings in the display settings KCM, including modern features (HDR, EDR, ICC profiles, adaptive sync, DDC/CI brightness).
  - Acts as the Malayalam locale layer over strings extracted from the KScreen codebase.
- **Risks / issues observed**:
  - `msgstr` entries are effectively empty throughout; Malayalam users will likely see fallback English.
  - Header revision is old (`PO-Revision-Date: 2019-12-12`) while template date is recent (`POT-Creation-Date: 2026-05-08`), implying translation lag and missing newer feature strings.
  - High placeholder density (`%1`, `%2`, `%3:%4`) and KUIT tags (`<nl/>`) means translator mistakes can break formatting/meaning.
- **Study notes**:
  - Prioritize reviewing strings tied to safety/rollback and display-apply errors.
  - Validate plural handling in Malayalam for countdown/status messages.
  - Cross-check contextual duplicates (`None`, `%1%`) to avoid wrong translations in different UI controls.

## `sources/desktop/kscreen/po/ml/plasma_applet_org.kde.kscreen.po`

- **Purpose**: Malayalam PO catalog for the KScreen Plasma applet (`org.kde.kscreen`), mainly presentation mode and quick display entry points.
- **Important symbols/configuration**:
  - Same core PO metadata shape (`Language: ml`, plural rule `n != 1`).
  - Source references are applet QML files: `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
  - Includes pluralized enforcement message (`%2 and %1 other application(s)`), plus contextual variants with/without app-provided reason.
- **Dependencies**:
  - KDE/Plasma localization stack for applet QML text rendering.
  - Upstream applet logic that injects application names/reasons into placeholders.
- **Integration role**:
  - Localizes shell-level display quick actions and presentation-mode state text shown in Plasma UI.
  - Complements KCM localization by covering tray/applet workflows.
- **Risks / issues observed**:
  - Entries are untranslated (`msgstr ""`), so Malayalam users likely see English in applet surfaces.
  - Metadata is stale (`PO-Revision-Date: 2018-08-26`, `Last-Translator: Automatically generated`) vs newer template (`POT-Creation-Date: 2026-05-04`).
  - Placeholder/order-sensitive strings risk grammatical issues if translated later without context.
- **Study notes**:
  - Validate plural and placeholder ordering carefully in Malayalam.
  - Test applet states: user-enabled mode, app-enforced mode, and “reason provided” variant to ensure contextual clarity after translation updates.

