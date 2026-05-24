# Research: sources/desktop/kscreen/po/pt/plasma_applet_org.kde.kscreen.po

Source group: `group-010861-a17a35532f51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [kcm_kscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/pt/kcm_kscreen.po)
- **Purpose:** Portuguese (`pt`) localization for the KScreen KCM (System Settings display module), covering display arrangement, scaling, color/HDR controls, brightness, and error/revert flows.
- **Important symbols/configuration:**
  - PO header: `POT-Creation-Date: 2026-05-08`, `PO-Revision-Date: 2022-12-18`, `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Rich context usage via `msgctxt` (accessibility labels, tooltips, action semantics, formatted dimensions/rates).
  - Many entries are untranslated (`msgstr ""`) and several are marked `#, fuzzy`, especially newer UI strings (HDR, ICC, color resolution, arrangement actions).
  - Has obsolete strings (`#~`) indicating recently removed/changed UI text.
- **Dependencies:**
  - Gettext PO pipeline and KDE i18n tooling (`kde-format`, `kde-kuit-format`).
  - Source coupling to `kcm.cpp`, `output_model.cpp`, and multiple QML files (`ui/main.qml`, `ui/OutputPanel.qml`, etc.).
- **Integration role:** Supplies runtime/user-facing PT strings for the display settings KCM; missing/fuzzy translations likely fall back to source language for new features.
- **Risks:**
  - Significant PT coverage gap for recently added color/HDR/brightness features.
  - Fuzzy entries may preserve outdated wording/intent after source changes.
  - Old revision date vs new POT date suggests translation lag and potential UX inconsistency.
- **Study notes:**
  - Prioritize review of empty/fuzzy strings tied to safety-critical UX prompts (`apply/revert`, error reasons) and advanced display controls (HDR/ICC/DDC/CI).
  - Validate `%`/`%1` placeholders and typographic variants (`×`, quotes) to avoid formatting regressions.

## [kscreen_common.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/pt/kscreen_common.po)
- **Purpose:** Shared/common Portuguese strings for KScreen OSD actions and utility labels (external/internal/mirror/extend modes).
- **Important symbols/configuration:**
  - Header shows `POT-Creation-Date: 2025-11-17`, `PO-Revision-Date: 2023-02-15`.
  - Action strings mapped from `osdaction.cpp` and `utils.cpp`.
  - Contains fuzzy entries and untranslated strings (notably newer phrasing like “Mirror screens”, “Extend to left of built-in screen”).
- **Dependencies:**
  - KDE OSD/action components using these message IDs.
  - Standard gettext + KDE formatting flags.
- **Integration role:** Central vocabulary reused by display-switch workflows; impacts quick-switch UI consistency across components.
- **Risks:**
  - Partial translation causes mixed-language OSD/action text during monitor switching.
  - Fuzzy conversion from older wording (“Switch to…”, “Extend to…”) may create semantic drift.
- **Study notes:**
  - Cross-check terminology consistency with KCM/applet files (`Built-in Screen`, “external screen”, extend directions).
  - Review obsolete `#~` entries to ensure no needed legacy phrasing was dropped unintentionally.

## [plasma_applet_org.kde.kscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/pt/plasma_applet_org.kde.kscreen.po)
- **Purpose:** Portuguese localization for the Plasma KScreen applet, mainly presentation mode and quick access to display settings/layout.
- **Important symbols/configuration:**
  - Header: `POT-Creation-Date: 2026-05-04`, but `PO-Revision-Date: 2018-08-26` (very old).
  - Includes pluralized enforcement messages with app-name interpolation (`%1`, `%2`) and reason text variants.
  - Most visible strings are translated despite stale revision timestamp.
- **Dependencies:**
  - QML applet files (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`).
  - Gettext plural handling (`nplurals=2`) critical for enforcement count messages.
- **Integration role:** Drives tray/applet UX for presentation mode state and layout selection guidance.
- **Risks:**
  - Very old revision date increases chance of outdated tone/terminology vs modern Plasma wording.
  - Plural/context strings are sensitive; placeholder ordering errors would be user-visible.
- **Study notes:**
  - Verify plural correctness and natural PT phrasing in `%2 and %1 other application(s)` messages.
  - Check whether newer applet strings exist upstream but are absent here (possible extraction/update lag).

