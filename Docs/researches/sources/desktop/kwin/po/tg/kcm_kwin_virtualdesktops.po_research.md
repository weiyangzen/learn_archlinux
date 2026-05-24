# Research: sources/desktop/kwin/po/tg/kcm_kwin_virtualdesktops.po

Source group: `group-011190-4c0e708ac8b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/tg/kcm_kwin_virtualdesktops.po`
- **Purpose:** Tajik (`tg`) localization catalog for the KWin Virtual Desktops KCM UI.
- **Important symbols/config:** Header metadata (`POT-Creation-Date: 2026-04-14`, `PO-Revision-Date: 2019-09-16`), `Plural-Forms: nplurals=2; plural=n != 1;`, `msgctxt` usage for UI/action/tooltips, entries tied to `desktopsmodel.cpp` and `ui/main.qml`.
- **Dependencies:** KDE i18n/gettext pipeline (`kde-format`), Lokalize-generated PO workflow, runtime fallback to source strings for empty `msgstr`.
- **Integration role:** Supplies localized labels and warnings for desktop rows, add/remove/rename actions, compositor error messages, switching animation/OSD options.
- **Risks:** Many untranslated strings and several `fuzzy` markers; old translator revision vs 2026 template likely causes English fallback and inconsistent UX.
- **Study notes:** Check pluralized `Desktop %1` handling, empty compositor error strings, and newly added options (`navigation wraps`, per-screen switching, layout indicators).

## `sources/desktop/kwin/po/tg/kcm_kwindecoration.po`
- **Purpose:** Tajik localization for Window Decoration KCM, including titlebar button configuration and theme application tool text.
- **Important symbols/config:** Strings mapped to `buttonsmodel.cpp`, `kcm.cpp`, `kwin-applywindowdecoration.cpp`, `ui/*.qml`, and `utils.cpp` (border size names).
- **Dependencies:** KDE KCM/QML UI, Aurorae theme handling, gettext contexts (`checkbox label`, `popup tip`, `@action:button`).
- **Integration role:** Localizes theme selection, border sizing, titlebar button editing/drag-drop hints, and command-line tool feedback.
- **Risks:** Large untranslated surface; multiple fuzzy legacy mappings (e.g., border-size texts) may be semantically wrong after UI evolution.
- **Study notes:** Verify terminology consistency for “titlebar,” “window menu,” and the screenshot-hiding button across KCM and core KWin catalogs.

## `sources/desktop/kwin/po/tg/kcm_kwinrules.po`
- **Purpose:** Tajik localization for KWin Rules KCM (per-window/per-application behavior rules).
- **Important symbols/config:** Extensive rule vocabulary from `optionsmodel.cpp` and `rulesmodel.cpp` (match modes, rule application modes, property groups), plus editor/import-export UI in QML.
- **Dependencies:** KDE rule model + QML editor, gettext plural/context handling, alignment with rule schema keys used elsewhere in KWin.
- **Integration role:** Enables localization of advanced rule authoring flows (matching criteria, geometry/focus/appearance/arrangement properties, safety tooltips).
- **Risks:** Many critical explanatory/tooltips are untranslated; empty plural forms (`%1 selected`) and fuzzy entries can mislead rule creation.
- **Study notes:** Prioritize translation of warnings about broad matching and geometry/focus behavior; those strings carry high configuration-safety value.

## `sources/desktop/kwin/po/tg/kcmkwincommon.po`
- **Purpose:** Shared Tajik localization for common KWin KCM components (effects categories + scripted config error messages).
- **Important symbols/config:** Category names from `effectsmodel.cpp`; package metadata/file existence errors from `genericscriptedconfig.cpp`.
- **Dependencies:** Shared i18n catalog consumed by multiple KWin settings modules.
- **Integration role:** Provides common section headers and generic runtime/config-loading error messages.
- **Risks:** Some key error strings are untranslated, reducing diagnosability in localized environments.
- **Study notes:** Low volume file; easy high-impact cleanup target for complete coverage.

## `sources/desktop/kwin/po/tg/kcmkwinscreenedges.po`
- **Purpose:** Tajik localization for Screen Edges/Touch Edges KCM.
- **Important symbols/config:** Action names in `main.cpp`/`touch.cpp` (Peek, KRunner, Overview/Grid, window switchers) and detailed behavior/settings labels in `main.ui`/`touch.ui`.
- **Dependencies:** KDE KCM UI forms, edge-action registration in KWin, unit/suffix formatting (`ms`, `px`, `%`).
- **Integration role:** Localizes edge-trigger actions, activation/reactivation timing, desktop edge switching mode, and multi-screen barriers.
- **Risks:** Many untranslated operational strings; mistranslated fuzzy entries (example: `&Tile:` mapped from unrelated “Title”) can cause UX confusion.
- **Study notes:** Audit fuzzy entries first, then barrier/edge behavior descriptions since they directly affect multi-monitor usability.

## `sources/desktop/kwin/po/tg/kcmkwm.po`
- **Purpose:** Tajik localization for core KWin window behavior KCM tabs (Focus, Titlebar Actions, Window Actions, Movement, Advanced, PiP).
- **Important symbols/config:** Very broad set of action-choice labels and help text from `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`, plus tab names in `main.cpp` and policy descriptions in `windows.cpp`.
- **Dependencies:** KConfigXT-backed option keys (`kcfg_*`), Qt Designer `.ui` forms, KWin focus/mouse/action policy engine.
- **Integration role:** Localizes primary window-management behavior settings used by end users.
- **Risks:** High untranslated volume in decision-heavy controls; users may misconfigure focus/click/raise policies if labels/tooltips remain English.
- **Study notes:** Focus on full translation of policy explanations in `windows.cpp` and focus-stealing descriptions in `focus.ui` due to behavioral complexity.

## `sources/desktop/kwin/po/tg/kwin.po`
- **Purpose:** Main Tajik localization catalog for KWin runtime, effects/plugins, debug console, helper dialogs, window actions, rules schema labels, and Wayland/X11 operational messages.
- **Important symbols/config:** Strings span many subsystems (`backends/*`, `debug_console*`, `helpers/*`, `plugins/*`, `useractions.cpp`, `virtualdesktops.cpp`, `rulesettings.kcfg`, `rulebooksettingsbase.kcfg`), with many context-marked action names and tooltips.
- **Dependencies:** Core KWin runtime, plugins, KRunner integration, PipeWire screencast, Wayland/XWayland paths, KConfig schema localization.
- **Integration role:** Central translation source for user-facing behavior across compositor runtime, diagnostics, shortcuts/actions, plugin config UIs, and error handling.
- **Risks:** Very large untranslated set and legacy fuzzy leftovers; inconsistent term mapping across catalogs may fragment UX and reduce supportability.
- **Study notes:** Prioritize high-frequency/runtime-critical areas: `useractions.cpp`, `virtualdesktops.cpp`, error paths (PipeWire/output management/ICC), and security prompts (remote control/input capture).

