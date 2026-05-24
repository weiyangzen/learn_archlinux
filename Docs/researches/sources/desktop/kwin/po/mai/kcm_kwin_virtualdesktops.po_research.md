# Research: sources/desktop/kwin/po/mai/kcm_kwin_virtualdesktops.po

Source group: `group-011075-c274610b64c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/mai/kcm_kwin_virtualdesktops.po`

- **Purpose:** Maithili (`mai`) translation catalog for KWin Virtual Desktops KCM UI/messages (desktop grid, add/rename/remove desktop, wrap navigation, per-screen switching, animations/OSD).
- **Important symbols/config:** PO header shows `Language: mai`, plural rule `nplurals=2; plural=(n!=1);`, very old `PO-Revision-Date: 2010-01-29` vs `POT-Creation-Date: 2026-04-14`; many entries are `fuzzy` or empty `msgstr`.
- **Dependencies:** Bound to runtime strings emitted from `desktopsmodel.cpp` and `ui/main.qml`; uses KDE i18n contexts like `@action:button`, `@info:tooltip`, and plural forms (`msgid_plural`).
- **Integration role:** Provides localized labels/errors in System Settings for virtual desktop management; missing translations will fall back to source language.
- **Risks:** Large untranslated surface for newer functionality (compositor errors, layout indicators, tooltips) and stale/fuzzy legacy translations can produce mixed-language UX.
- **Study notes:** Prioritize translating non-legacy active strings first; review pluralized “Desktop %1” handling and context-specific labels to avoid ambiguous Maithili wording.

## `sources/desktop/kwin/po/mai/kcm_kwindecoration.po`

- **Purpose:** Maithili translation for KWin Window Decoration KCM, including titlebar button configuration, border sizes, theme management, and CLI helper messages.
- **Important symbols/config:** Header indicates major age gap (`PO-Revision-Date: 2010-01-29`, `POT-Creation-Date: 2026-05-14`); many new strings are untranslated (e.g., screenshot-hiding button, CLI status/error text).
- **Dependencies:** Maps strings from `declarative-plugin/buttonsmodel.cpp`, `kcm.cpp`, `kwin-applywindowdecoration.cpp`, QML files under `ui/`, and `utils.cpp` border-size names.
- **Integration role:** Localizes both GUI workflow and command-line feedback for applying/listing window decoration themes.
- **Risks:** Untranslated operational CLI messages reduce diagnosability for Maithili users; fuzzy translations for key terms (“Window menu”, border-size labels) may cause semantic mismatch.
- **Study notes:** Validate terminology consistency across buttons/actions (“Keep above/below”, “Window menu”); fix likely typo-level semantic issue in success message mentioning “pointer theme” in window-decoration tool path.

## `sources/desktop/kwin/po/mai/kcm_kwinrules.po`

- **Purpose:** Maithili localization for KWin Window Rules editor (match criteria, property policies, import/export, detection flow, and detailed tooltips).
- **Important symbols/config:** Very broad modern string set with many untranslated entries; includes policy enums (`Apply initially`, `Remember`, `Force`, etc.), placement/layer/type enums, and rich `kde-kuit-format` tooltip text.
- **Dependencies:** Uses strings from `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, and multiple QML editors (`RulesEditor.qml`, `ValueEditor.qml`, `main.qml`).
- **Integration role:** Core language layer for advanced per-window behavior tuning; clarity here directly affects safe rule authoring.
- **Risks:** High due to complexity: untranslated or fuzzy policy text can lead to incorrect rule semantics (e.g., `Force` vs `Apply now` vs `Do not affect`), potentially causing confusing or disruptive window behavior.
- **Study notes:** Treat this file as high-priority for translation QA; verify all enum/value strings and long explanatory tooltips first, since they encode user decision logic.

## `sources/desktop/kwin/po/mai/kcm_kwintabbox.po`

- **Purpose:** Maithili translation file for KWin task switcher (Alt+Tab/tabbox) settings, preview launcher, filtering/sorting behavior, shortcuts, and visualization options.
- **Important symbols/config:** Header shows strong staleness (`PO-Revision-Date: 2010-01-05`, `POT-Creation-Date: 2026-04-14`); many active UI strings are untranslated (content/filter/screen/delay labels, preview app names).
- **Dependencies:** Strings originate from `layoutpreview.cpp`, `main.cpp`, Qt Designer UI (`main.ui`), and `shortcutsettings.cpp`.
- **Integration role:** Controls localized discoverability of task-switching behavior and shortcut mapping, including main vs alternative switcher profiles.
- **Risks:** Incomplete localization in a high-frequency interaction area can hurt usability; untranslated filter/sort controls may cause misconfiguration.
- **Study notes:** Focus on translating configuration labels that affect behavior (filter scope, minimization ordering, show-screen target) before cosmetic names.

## `sources/desktop/kwin/po/mai/kcmkwinscreenedges.po`

- **Purpose:** Maithili translations for KWin Screen Edges KCM (hot corners/edges, swipe actions, delays, edge/corner barriers, tiling/maximize triggers).
- **Important symbols/config:** Old PO revision (`2010-01-29`) vs newer template (`2026-03-20`); action list includes modern entries (`Overview`, `Grid`, toggle window switching variants), mostly untranslated.
- **Dependencies:** Backed by `main.cpp`, `touch.cpp`, and forms `main.ui`/`touch.ui`; uses `%1` action composition for Present Windows modes.
- **Integration role:** Localizes gesture/edge-trigger configuration that directly affects desktop navigation and multi-monitor pointer behavior.
- **Risks:** Misread or untranslated delay/barrier options can cause accidental triggers or navigation friction, especially in multiscreen setups.
- **Study notes:** Ensure action names are consistently translated across pointer-edge and touch-edge paths (`main.cpp` and `touch.cpp`) to avoid mode confusion.

## `sources/desktop/kwin/po/mai/kcmkwm.po`

- **Purpose:** Maithili localization for general KWin window behavior KCM (focus policy, titlebar/window mouse actions, snapping/movement, advanced placement, PiP corner/margin).
- **Important symbols/config:** `POT-Creation-Date: 2026-05-12` with much older translation baseline; contains large UI surface across multiple `.ui` files and explanatory policy text in `windows.cpp`.
- **Dependencies:** Draws from `main.cpp`, `windows.cpp`, and UI forms `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`.
- **Integration role:** One of the broadest behavioral control modules; translation quality strongly impacts safe interpretation of focus/raise/click/scroll semantics.
- **Risks:** High ambiguity risk where similar actions differ subtly (“Activate and raise” vs “Activate, raise and pass click”); incomplete translation can cause incorrect interaction model selection.
- **Study notes:** Prioritize terminology normalization for action verbs (`Activate`, `Raise`, `Lower`, `Move`, `Resize`) across all tabs; validate policy-description strings because they encode behavioral tradeoffs and warnings.

