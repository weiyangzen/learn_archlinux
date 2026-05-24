# Research: sources/desktop/kscreen/po/ast/plasma_applet_org.kde.kscreen.po

Source group: `group-010823-4c907eca6495`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kscreen/po/ast/kcm_kscreen.po`

- **Purpose:** Asturian (`ast`) localization catalog for the KScreen KCM (display settings module), covering core C++ (`kcm.cpp`, `output_model.cpp`) and many QML UI surfaces (`ui/*.qml`).
- **Important symbols/configuration:** Standard PO header metadata (`Project-Id-Version`, `POT-Creation-Date: 2026-05-08`, `PO-Revision-Date: 2024-03-14`, `Plural-Forms: nplurals=2; plural=n != 1;`). Extensive use of `msgctxt` for disambiguation, plural entries (`msgid_plural`), and formatting placeholders (`%1`, `%2`, `%3:%4`). Contains `#, fuzzy` entries and one obsolete `#~` entry.
- **Dependencies:** Depends on KDE gettext/`kde-format` extraction pipeline and KI18n runtime loading; string keys are coupled to source locations in KScreen C++/QML.
- **Integration role:** Provides end-user text for display arrangement, scaling, refresh, HDR/EDR, color management, brightness, and failure/revert flows in System Settings.
- **Risks:** Many `msgstr` are empty (fallback to source language likely), fuzzy entries may preserve outdated formatting semantics, and placeholder/typography changes (`×` vs `x`, no-break spaces) can regress if translator updates lag behind POT.
- **Study notes:** Prioritize high-impact untranslated UX/error strings and pluralized countdown text; validate placeholder parity and plural rules with `msgfmt --check`; review fuzzy entries tied to recent source-format changes.

## FILE: `sources/desktop/kscreen/po/ast/kscreen_common.po`

- **Purpose:** Shared Asturian catalog for common KScreen strings used outside the main KCM, notably OSD layout actions and generic display naming.
- **Important symbols/configuration:** Header shows older revision (`PO-Revision-Date: 2023-05-03`) versus template date (`POT-Creation-Date: 2025-11-17`), indicating potential staleness. Includes short action strings from `osdaction.cpp` and `utils.cpp`.
- **Dependencies:** Same KDE PO toolchain; keys map to shared backend/UI components that expose display-switch actions.
- **Integration role:** Supplies labels for quick display mode switching (external only, built-in only, mirror, extend left/right, unchanged) and built-in screen naming.
- **Risks:** All listed entries are untranslated (`msgstr ""`), so user-visible OSD/quick-switch text may remain English; age gap between POT and PO suggests missed string updates.
- **Study notes:** Treat as low-volume/high-visibility localization target; cross-check against runtime OSD behavior to ensure contexts are still current.

## FILE: `sources/desktop/kscreen/po/ast/plasma_applet_org.kde.kscreen.po`

- **Purpose:** Asturian localization for the Plasma KScreen applet (system tray/widget), especially presentation mode and quick access to display settings/layout.
- **Important symbols/configuration:** Header metadata (`POT-Creation-Date: 2026-05-04`, `PO-Revision-Date: 2024-03-15`, `Plural-Forms` as above). Includes contextual plural messages for “application(s) enforcing presentation mode.”
- **Dependencies:** KDE PO/KI18n plus QML applet string bindings (`main.qml`, `PresentationModeItem.qml`, `ScreenLayoutSelection.qml`).
- **Integration role:** Drives applet text for presentation-mode toggle/state, explanatory warnings, and navigation to display configuration.
- **Risks:** Mixed completion state (some translated, many empty) can produce inconsistent Asturian UX inside one applet; plural/context-heavy enforcement messages are easy to mistranslate if placeholders are mishandled.
- **Study notes:** Validate plural branches and `%1/%2` ordering in enforcement strings; fill missing operational strings first (`Configure Display Settings…`, layout constraints) since they affect discoverability and control flow.

