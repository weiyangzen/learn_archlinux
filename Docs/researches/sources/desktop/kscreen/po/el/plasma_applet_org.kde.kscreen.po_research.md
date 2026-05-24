# Research: sources/desktop/kscreen/po/el/plasma_applet_org.kde.kscreen.po

Source group: `group-010832-44273db6688e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kscreen/po/el/kcm_kscreen.po`
- Purpose: Greek (`el`) localization catalog for the KScreen display configuration KCM/UI (C++ + QML), covering core apply/revert flows plus modern display controls (HDR/EDR, ICC, adaptive sync, brightness, scaling, priorities).
- Important symbols/configuration: PO header defines `Language: el`, `Plural-Forms: nplurals=2; plural=n != 1;`; many `msgctxt` entries disambiguate UI semantics; several entries are marked `#, fuzzy`; multiple `msgstr ""` are still untranslated; obsolete history is kept in `#~` blocks.
- Dependencies: GNU gettext PO format, KDE i18n tooling (`kde-format`, `kde-kuit-format`), source string extraction from `kcm.cpp`, `output_model.cpp`, and `ui/*.qml`.
- Integration role: Provides runtime Greek strings for the Display Settings module in Plasma/KScreen; context-rich strings map to specific controls/tooltips and error dialogs in the KCM.
- Risks: Old `PO-Revision-Date` (2021) vs newer POT timestamp (2026-05-08) suggests drift; fuzzy/untranslated strings can cause mixed-language UX; high-density technical strings (HDR/color pipeline text) are error-prone for mistranslation and user confusion.
- Study notes: Prioritize reviewing untranslated/fuzzy entries tied to safety/critical actions (`apply`, `revert`, error reasons) and new color/HDR options; verify consistency of terminology across “output/screen/display”, scaling, and color-management vocabulary.

## `sources/desktop/kscreen/po/el/kscreen_common.po`
- Purpose: Shared Greek localization for common KScreen logic, especially display-switch OSD actions (external only, built-in only, mirror, extend left/right).
- Important symbols/configuration: Same plural rule (`n != 1`), compact catalog with strings from `osdaction.cpp` and `utils.cpp`; includes fuzzy markers and some empty translations.
- Dependencies: gettext + KDE formatting markers; consumed by common KScreen components rather than one specific UI panel.
- Integration role: Supplies user-facing action labels during display-layout switching workflows and generic naming like “Built-in Screen”.
- Risks: Action labels are short but high-impact; mistranslation can invert user intent (e.g., left/right extend or external vs built-in). Fuzzy entries indicate uncertain quality.
- Study notes: Validate directional terminology and consistency with KCM/applet wording so keyboard/display-button workflows and settings UI use the same Greek terms.

## `sources/desktop/kscreen/po/el/plasma_applet_org.kde.kscreen.po`
- Purpose: Greek localization for the Plasma KScreen applet (tray/popup), mainly presentation mode state/actions and quick entry to full display settings.
- Important symbols/configuration: Includes pluralized enforcement message (`%1`/`%2` app count/app name), context-tagged strings, and one fuzzy entry for “Configure Display Settings…”.
- Dependencies: gettext PO + KDE QML applet string extraction (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`).
- Integration role: Controls localized text in lightweight applet UX for toggling presentation mode and selecting screen layout when multiple displays are connected.
- Risks: Plural/context placeholders must remain semantically correct; stale revision (2021) against newer POT (2026-05-04) may leave new UI text untranslated or fuzzy.
- Study notes: Check placeholder ordering in Greek for `%1/%2` messages, and align “presentation mode” phrasing with power-management terminology used elsewhere in Plasma.

