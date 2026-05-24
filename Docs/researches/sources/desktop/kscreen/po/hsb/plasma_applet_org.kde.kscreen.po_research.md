# Research: sources/desktop/kscreen/po/hsb/plasma_applet_org.kde.kscreen.po

Source group: `group-010844-952525a4a151`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/kscreen/po/hsb/kcm_kscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/hsb/kcm_kscreen.po)

- **Purpose:** Upper Sorbian (`hsb`) localization catalog for the KScreen KCM (System Settings display module), covering core C++ errors/status and extensive QML UI for per-output configuration.
- **Important symbols/configuration:** Standard PO header with `Plural-Forms: nplurals=4` (critical for countdown/plural strings); heavy use of `msgctxt` for UI semantics (`@label`, `@info:tooltip`, button/action contexts); many `msgstr ""` entries and multiple `#, fuzzy` markers; includes obsolete `#~` historical strings.
- **Dependencies:** KDE i18n/gettext toolchain (`kde-format`, `kde-kuit-format`), source keys from `kcm.cpp`, `output_model.cpp`, and many `ui/*.qml` components.
- **Integration role:** Supplies localized text for display arrangement, scaling, HDR/EDR, ICC profiles, brightness/DDC-CI, RGB range, and apply/revert confirmation flows in Plasma’s display settings.
- **Risks:** Catalog appears stale (`PO-Revision-Date: 2021` vs `POT-Creation-Date: 2026`), so many new strings likely fall back to English; fuzzy entries can cause semantically outdated translations; hardware-impact settings (HDR/brightness/color accuracy) need precise wording to avoid user misconfiguration.
- **Study notes:** Prioritize untranslated/fuzzy strings first, especially safety/behavioral messages; verify placeholder ordering (`%1..%4`) and plural correctness in live UI; keep terminology consistent across “output/screen/display” labels.

## [sources/desktop/kscreen/po/hsb/kscreen_common.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/hsb/kscreen_common.po)

- **Purpose:** Shared Upper Sorbian translations for common KScreen actions, mainly display-switch OSD action names and generic screen naming.
- **Important symbols/configuration:** Compact catalog; contains fuzzy-marked action strings; includes directional/built-in-screen variants (`extend left/right of built-in screen`) and `Built-in Screen` utility label.
- **Dependencies:** Source references in `osdaction.cpp` and `utils.cpp`; consumed by components that render quick display-mode choices.
- **Integration role:** Provides user-facing labels for fast output mode switching (external only, built-in only, mirror, extend, unchanged) outside the full KCM.
- **Risks:** Missing/untranslated entries create mixed-language OSD; directional phrasing and “built-in” terminology must stay unambiguous for laptop/dock workflows.
- **Study notes:** Harmonize wording with KCM terminology; resolve fuzzy entries and confirm action intent mapping (left/right, mirror, unchanged) against actual behavior.

## [sources/desktop/kscreen/po/hsb/plasma_applet_org.kde.kscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/po/hsb/plasma_applet_org.kde.kscreen.po)

- **Purpose:** Upper Sorbian localization for the Plasma KScreen applet UI, focused on presentation mode and quick screen layout interaction.
- **Important symbols/configuration:** Includes pluralized enforcement messages with positional placeholders (`%1`, `%2`) and context-disambiguated variants for app-enforced presentation mode with optional reason text.
- **Dependencies:** QML sources (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`); integrates with presentation-mode state providers and display config entry points.
- **Integration role:** Localizes tray/applet messaging for enabling presentation mode, explaining power/display implications, and navigating to display settings/layout choices.
- **Risks:** Some strings still untranslated (e.g., “Configure Display Settings…”), causing language inconsistency; placeholder/grammar handling in plural enforcement text is error-prone and should be validated with real runtime values.
- **Study notes:** Test singular/plural enforcement scenarios and reason-appended strings in UI; verify that presentation-mode warning text remains clear and action-oriented in Sorbian.

