# Research: sources/desktop/kscreen/po/sa/plasma_applet_org.kde.kscreen.po

Source group: `group-010865-50094c731967`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/kscreen/po/sa/kcm_kscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/sa/kcm_kscreen.po)
- **Purpose**: Sanskrit localization catalog for the KScreen display settings module (KCM + QML UI), including display arrangement, scaling, HDR/EDR, color profile, brightness, and error/status messaging.
- **Important symbols/configuration**: Standard PO header fields are present (`POT-Creation-Date: 2026-05-08`, `PO-Revision-Date: 2024-12-20`, `Language: sa`, `Plural-Forms: nplurals=2; plural=(n>2);`). Uses `msgctxt` heavily for UI semantics and accessibility labels. Many `%n` placeholders and pluralized entries (`msgid_plural`) must stay format-safe.
- **Dependencies**: KDE i18n pipeline (`kde-format`, `kde-kuit-format`), source strings from C++/QML files (`kcm.cpp`, `output_model.cpp`, `ui/*.qml`), and Lokalize metadata (`X-Generator`).
- **Integration role**: Drives end-user text in System Settings display configuration and related dialogs/tooltips; directly affects clarity of advanced display controls (HDR calibration, color resolution limits, DDC/CI, adaptive brightness).
- **Risks**: Multiple `#, fuzzy` entries and several empty `msgstr` values indicate incomplete or potentially stale translations; typographic/source-string shifts (e.g., apostrophes/quotes, `×` vs `x`) can break consistency; placeholder fidelity is critical in technical strings.
- **Study notes**: Prioritize fuzzy/empty entries for completion, then validate placeholder and punctuation consistency, especially for HDR/color-management tooltips and width×height formats.

### [sources/desktop/kscreen/po/sa/kscreen_common.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/sa/kscreen_common.po)
- **Purpose**: Shared Sanskrit localization for common KScreen actions, mainly OSD layout-switch commands and generic display labels.
- **Important symbols/configuration**: Header indicates older template sync (`POT-Creation-Date: 2025-11-17`, `PO-Revision-Date: 2024-12-13`). Contains `fuzzy` markers and some untranslated `msgstr` values (`Mirror screens`, `Extend to left...`).
- **Dependencies**: Bound to strings from `osdaction.cpp` and `utils.cpp`; consumed by runtime OSD/action components.
- **Integration role**: Affects quick display-mode switching UX (external-only, built-in-only, mirror, extend, unchanged), so translation quality impacts critical laptop/dock workflows.
- **Risks**: Incomplete translations on high-frequency OSD commands can cause mixed-language UX; legacy obsolete entries (`#~`) suggest recent terminology changes and possible drift.
- **Study notes**: Resolve fuzzy/untranslated OSD commands first, then check consistency with terminology used in `kcm_kscreen.po` (built-in/external/mirror/extend wording).

### [sources/desktop/kscreen/po/sa/plasma_applet_org.kde.kscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/sa/plasma_applet_org.kde.kscreen.po)
- **Purpose**: Sanskrit localization for the Plasma KScreen applet, especially presentation mode and quick display-configuration entry points.
- **Important symbols/configuration**: Header shows template newer than revision (`POT-Creation-Date: 2026-05-04`, `PO-Revision-Date: 2024-12-13`). Includes pluralized enforcement messages with `%1/%2` and context-specific strings for app-provided reasons.
- **Dependencies**: QML applet sources (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`) and KDE translation formatting.
- **Integration role**: Controls panel applet messaging for “presentation mode enabled,” enforcement attribution, and eligibility conditions for applying alternate layouts.
- **Risks**: Plural/placeholder correctness is crucial in enforcement notifications; if plural logic or variable ordering is wrong, user-facing diagnostics become misleading.
- **Study notes**: Validate plural branches and argument ordering in enforcement strings, then check terminology consistency with other KScreen Sanskrit catalogs.

