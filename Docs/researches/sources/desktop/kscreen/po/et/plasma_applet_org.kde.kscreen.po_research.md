# Research: sources/desktop/kscreen/po/et/plasma_applet_org.kde.kscreen.po

Source group: `group-010836-468756c74bdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/et/kcm_kscreen.po`

- **Purpose**: Estonian localization catalog for the KScreen KCM (display settings module), covering UI text from `kcm.cpp`, `output_model.cpp`, and many QML views (`ui/main.qml`, `ui/OutputPanel.qml`, etc.).
- **Important symbols/config**:
  - PO header metadata: `POT-Creation-Date: 2026-05-08`, `PO-Revision-Date: 2020-05-15` (stale vs template).
  - `Plural-Forms: nplurals=2; plural=n != 1;` for Estonian plural handling.
  - Heavy use of `msgctxt` for disambiguation (e.g., width/height, tooltips, listbox items).
  - Many entries marked `#, fuzzy`; many `msgstr ""` still untranslated.
  - Contains obsolete historical strings (`#~`) useful for migration history, not active runtime strings.
- **Dependencies**:
  - KDE i18n/gettext tooling (`kde-format`, `kde-kuit-format`, `Lokalize` workflow).
  - Runtime consumers are KScreen KCM C++/QML files referenced in `#:` lines.
- **Integration role**:
  - Drives Estonian UI text for display configuration features: arrangement, scaling, refresh rate, HDR/EDR, color profile/ICC, brightness, adaptive sync, etc.
  - Missing translations fall back to source language (typically English).
- **Risks**:
  - Old revision date with new POT suggests translation lag.
  - Fuzzy entries may be semantically outdated after source text changes.
  - Technical display terms (HDR/EDR/RGB range/color resolution) are high-risk for mistranslation.
- **Study notes**:
  - Prioritize unresolved/fuzzy strings in `ui/OutputPanel.qml` and `ui/main.qml` (largest user-visible impact).
  - Verify context-sensitive strings with `msgctxt` before editing to avoid wrong reused translations.

## `sources/desktop/kscreen/po/et/kscreen_common.po`

- **Purpose**: Shared Estonian catalog for common KScreen strings, especially OSD display-switch actions and utility naming.
- **Important symbols/config**:
  - Header: `POT-Creation-Date: 2025-11-17`, `PO-Revision-Date: 2019-10-31` (also stale).
  - Active strings are small set from `osdaction.cpp` and `utils.cpp`.
  - Includes fuzzy entries and untranslated `msgstr ""` for several action labels.
- **Dependencies**:
  - Same KDE gettext pipeline.
  - Consumed by OSD/action logic when cycling display modes (external only, built-in only, mirror, extend).
- **Integration role**:
  - Provides localized labels shown during display mode switching and built-in display naming.
- **Risks**:
  - Terminology inconsistency with KCM/appet catalogs (e.g., “external screen” phrasing).
  - Short OSD strings are highly visible; untranslated text is immediately noticeable.
- **Study notes**:
  - Harmonize wording with current UI terminology in other KScreen PO files.
  - Re-check fuzzy strings first; small file makes it a quick high-value cleanup target.

## `sources/desktop/kscreen/po/et/plasma_applet_org.kde.kscreen.po`

- **Purpose**: Estonian localization for the Plasma KScreen applet (panel widget), including presentation mode and quick access to display settings.
- **Important symbols/config**:
  - Header: `POT-Creation-Date: 2026-05-04`, `PO-Revision-Date: 2019-11-08`.
  - Includes pluralized enforcement message (`msgid_plural`) and contextual variants with reason text.
  - At least one fuzzy/possibly outdated entry (`Configure Display Settings…`).
- **Dependencies**:
  - KDE Plasma QML applet i18n.
  - Strings tied to applet QML files: `main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`.
- **Integration role**:
  - Localizes panel-level UX for presentation mode status/control and screen layout quick actions.
- **Risks**:
  - Presentation mode strings include dynamic placeholders (`%1`, `%2`); ordering mistakes can break meaning.
  - Old revision date vs fresh POT can leave new applet text untranslated.
- **Study notes**:
  - Validate plural and placeholder grammar in Estonian carefully.
  - Check consistency between applet “configure display settings” label and KCM naming to reduce UX drift.

