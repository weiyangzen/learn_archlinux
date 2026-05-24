# Research: sources/desktop/kscreen/po/pa/plasma_applet_org.kde.kscreen.po

Source group: `group-010859-67aec6ac341b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/po/pa/kcm_kscreen.po`
- **Purpose:** Punjabi (`pa`) localization catalog for the KScreen KCM (Display Configuration module), covering core C++ (`kcm.cpp`, `output_model.cpp`) and many QML UI surfaces (`ui/*.qml`).
- **Important symbols/configuration:** Standard GNU gettext PO header; `Plural-Forms: nplurals=2; plural=n != 1;`; extensive use of `msgctxt` for UI disambiguation (buttons, tooltips, list items, labels); many `%1/%2/...` placeholders and plural pairs that must stay structurally aligned.
- **Dependencies:** KDE i18n pipeline (`kde-format`, `kde-kuit-format`), gettext tooling, Lokalize workflow, and source string extraction from KScreen C++/QML files.
- **Integration role:** Provides runtime translated strings for display arrangement, scaling, HDR/EDR, color profile, brightness, priority, and error/revert UX in System Settings.
- **Risks:** Multiple untranslated `msgstr ""` entries and `#, fuzzy` markers indicate partial/stale coverage; header `PO-Revision-Date` (2024-01-03) is much older than `POT-Creation-Date` (2026-05-08), so recently added UI (notably color/HDR controls) may fall back to English; placeholder/typographic changes (`×`, smart quotes) can regress if translators or tooling normalize incorrectly.
- **Study notes:** Prioritize clearing `fuzzy` and empty entries tied to newer display features; validate placeholder parity and plural correctness with `msgfmt --check`; review obsolete (`#~`) history to understand renamed/removed UX terminology.

### `sources/desktop/kscreen/po/pa/kscreen_common.po`
- **Purpose:** Shared Punjabi translation catalog for common KScreen strings, especially OSD display-switch actions (`osdaction.cpp`) and utility labels (`utils.cpp`).
- **Important symbols/configuration:** Same PO/gettext header model and Punjabi plural rule; compact string set for layout mode commands (external only, built-in only, mirror, extend left/right, unchanged).
- **Dependencies:** Consumed by shared KScreen components that present display mode actions outside the full KCM UI (e.g., OSD/switch flows).
- **Integration role:** Ensures consistent wording for quick display switching across KScreen surfaces.
- **Risks:** Contains `fuzzy` entries and empty translation (`"Mirror screens"`), and `PO-Revision-Date` (2023-04-01) trails `POT-Creation-Date` (2025-11-17), so newer/common action labels may show in English or inconsistent Punjabi.
- **Study notes:** Small file, high leverage: complete/fix all active entries first; verify action wording consistency with KCM/appet translations to avoid user confusion between modules.

### `sources/desktop/kscreen/po/pa/plasma_applet_org.kde.kscreen.po`
- **Purpose:** Punjabi localization for the Plasma KScreen applet (`org.kde.kscreen`), mainly presentation mode and quick access to display settings/layout.
- **Important symbols/configuration:** PO header with same Punjabi plural form; includes pluralized enforcement message (`%2 and %1 other application(s)...`) and context-tagged variants for app-provided reasons.
- **Dependencies:** Plasma applet QML (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`), KDE gettext runtime, and KScreen presentation-mode state reporting.
- **Integration role:** Powers translated strings in the panel applet popup/controls, especially presentation mode status and multi-app enforcement messaging.
- **Risks:** Header shows `PO-Revision-Date` (2023-04-01) vs `POT-Creation-Date` (2026-05-04), suggesting potential lag; plural/placeholder ordering (`%2` then `%1`) is sensitive and can break semantics if edited incorrectly.
- **Study notes:** Check plural rendering with real counts and app-name substitutions; confirm punctuation/ellipsis style consistency with KDE UI conventions and other Punjabi KScreen catalogs.

