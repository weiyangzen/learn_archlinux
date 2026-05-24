# Research: sources/desktop/kwin/po/fy/kcm_kwin_virtualdesktops.po

Source group: `group-011018-a131515559c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `kcm_kwin_virtualdesktops.po` (Frysk, KWin Virtual Desktops KCM)

- **Purpose:** Fryske (`fy`) localization catalog for the Virtual Desktops settings module (rows/layout, add/rename/remove desktops, switching behavior, animation/OSD toggles, compositor error messages).
- **Important symbols/configuration:** PO header metadata (`POT-Creation-Date: 2026-04-14`, very old `PO-Revision-Date: 2007-11-21`), plural rule `nplurals=2; plural=n != 1;`, many `msgctxt` UI-context tags, several `#, fuzzy` markers, many empty `msgstr`.
- **Dependencies:** Consumes source strings from `desktopsmodel.cpp` and `ui/main.qml`; tied to KDE i18n pipeline (`kde-format`, `kde-kuit` style contexts).
- **Integration role:** Runtime translations for KCM UI and error handling text; missing translations fall back to source language, affecting UX completeness.
- **Risks:** High translation staleness (2007 revision vs 2026 POT); fuzzy/outdated mappings (e.g., buttons mapped to old “Desktop %1”); untranslated compositor error strings can leave mixed-language dialogs.
- **Study notes:** Prioritize reviewing fuzzy entries and empty action/tooltip strings; compare obsolete `#~` history to understand terminology drift from old desktop naming UI to current QML flow.

## `kcm_kwindecoration.po` (Frysk, KWin Window Decoration KCM)

- **Purpose:** Fryske localization for window decoration/theme management and titlebar button configuration, including CLI helper text for `kwin-applywindowdecoration`.
- **Important symbols/configuration:** Header shows `POT-Creation-Date: 2026-05-14` vs `PO-Revision-Date: 2010-07-11`; many new strings untranslated (application menu, keep-above/below wording, screenshot-hiding button, theme apply diagnostics); substantial obsolete block reflects major UI evolution.
- **Dependencies:** Strings originate from `declarative-plugin/buttonsmodel.cpp`, `kcm.cpp`, `kwin-applywindowdecoration.cpp`, QML files, and `utils.cpp` border-size labels.
- **Integration role:** Governs localized labels for decoration picker, titlebar-button drag/drop UX, and command-line feedback when applying themes.
- **Risks:** Potential user confusion from untranslated or partially translated safety-critical CLI messages (theme resolution/apply failures); terminology inconsistency between old and current naming (“Decorations”, “Window menu”, border sizes).
- **Study notes:** Check correctness of recently added privacy-related button text (“Hide from screenshots…”); verify the likely typo in upstream msgid (“Successfully applied the pointer theme…” in window-decoration tool context).

## `kcm_kwinrules.po` (Frysk, KWin Window Rules KCM)

- **Purpose:** Localization for the advanced per-window/per-application rules editor (matching criteria, rule actions, import/export, property detection).
- **Important symbols/configuration:** Very large option surface; action modes include `Apply initially`, `Apply now`, `Remember`, `Do not affect`, `Force`, `Force temporarily`; grouped categories in strings (“Window matching”, “Size & Position”, “Arrangement & Access”, “Appearance & Fixes”); header has 2026 POT and 2010 PO revision.
- **Dependencies:** Based on `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, and multiple QML editors (`RulesEditor.qml`, `ValueEditor.qml`, etc.); includes rich tooltip content (`kde-kuit-format`) explaining behavior semantics.
- **Integration role:** Critical localization layer for one of KWin’s most complex configuration modules; users rely on precise wording to avoid misconfigured rules.
- **Risks:** High semantic risk if translations lag or are fuzzy: rule modes have subtle lifecycle differences; mistranslation can cause persistent behavior bugs (focus, geometry, layering, shortcuts, compositing).
- **Study notes:** Validate consistency of technical terms across related properties (focus stealing vs focus protection; desktop vs activities; layer values); review pluralized selection/status strings in export/import UI for completeness.

## `kcmkwinscreenedges.po` (Frysk, KWin Screen Edges/Corners KCM)

- **Purpose:** Localization for edge/corner-triggered actions (mouse and touch), edge-trigger timing, desktop-switch behavior, and multi-screen barriers.
- **Important symbols/configuration:** Includes action registry strings (`No Action`, `Peek at Desktop`, `Present Windows`, `Overview`, `Grid`, switcher toggles); UI settings include activation delay, reactivation delay, edge barrier (px), corner barrier toggle, fullscreen behavior; 2026 POT vs 2010 PO revision.
- **Dependencies:** Mapped from `main.cpp`, `touch.cpp`, `main.ui`, and `touch.ui`.
- **Integration role:** Provides localized names/tooltips for gesture and edge-trigger behavior used by KWin/Plasma interaction workflows.
- **Risks:** Untranslated action names can degrade discoverability; wrong wording in delay/barrier settings may cause mis-tuning of sensitive pointer/gesture behavior, especially on multi-monitor setups.
- **Study notes:** Check consistency between mouse and touch descriptions (both should convey equivalent trigger intent); confirm newly added barrier terminology is understandable in Frysk.

## `kcmkwm.po` (Frysk, KWin Window Behavior KCM)

- **Purpose:** Localization for core window-management behavior settings: focus policy, titlebar/window mouse actions, movement snapping, placement policy, advanced desktop behavior, and picture-in-picture defaults.
- **Important symbols/configuration:** Broad UI split across tabs (`Focus`, `Titlebar Actions`, `Window Actions`, `Movement`, `Advanced`, `Picture-in-picture`); many command enums (raise/lower, move/resize, opacity changes, maximize-button click variants); focus policy descriptions provided in `windows.cpp`; header indicates stale PO revision (2010) vs 2026 POT.
- **Dependencies:** Strings from `main.cpp`, `windows.cpp`, and multiple `.ui` forms (`actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`).
- **Integration role:** Central i18n surface for global KWin behavior controls; impacts daily interaction semantics and accessibility of advanced options.
- **Risks:** High impact of stale or fuzzy translations on policy comprehension (focus-stealing levels, activation policy variants, click/hover raise semantics); mistranslation can lead to hard-to-debug user environment behavior.
- **Study notes:** Prioritize review of long explanatory HTML tooltips and policy labels, since these encode behavioral contracts; ensure old wording from obsolete entries does not bleed into current terms (e.g., “Smart/Maximizing/Zero-cornered” renamed variants).

