# Research: sources/desktop/kwin/po/ku/kcm_kwin_virtualdesktops.po

Source group: `group-011070-83b8aea0671a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [kcm_kwin_virtualdesktops.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ku/kcm_kwin_virtualdesktops.po)
- **Purpose:** Kurdish (`ku`) localization catalog for the KWin Virtual Desktops settings module (desktop count/layout/options UI).
- **Important symbols/config:** Header metadata is old (`PO-Revision-Date: 2008`) vs recent template date (`2026-04-14`), `Plural-Forms: nplurals=2; plural=(n != 1);`. Key strings come from `desktopsmodel.cpp` and `ui/main.qml` (rows, add/rename/remove desktop, wrap navigation, per-screen switching, animation/OSD/layout indicators).
- **Dependencies:** KDE i18n/Gettext PO pipeline; KCM backend (`desktopsmodel.cpp`) + QML frontend.
- **Integration role:** Supplies runtime UI text for Virtual Desktop configuration in System Settings.
- **Risks:** Many empty `msgstr` and several `#, fuzzy` entries; users will see English fallback/inconsistent Kurdish, especially for newer compositor error and per-screen behavior strings.
- **Study notes:** Compare with updated POT and clear fuzzy markers first; virtual-desktop terminology should be normalized across this file and `kwin.po`.

### [kcm_kwindecoration.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ku/kcm_kwindecoration.po)
- **Purpose:** Kurdish localization for KWin Window Decoration KCM and related apply-tool messages.
- **Important symbols/config:** Strings map to `declarative-plugin/buttonsmodel.cpp`, `ui/*.qml`, `utils.cpp`, and `kwin-applywindowdecoration.cpp` (theme resolution, border sizes, titlebar button editing, “Hide from screenshots…” button behavior).
- **Dependencies:** KCM QML UI, decoration button model, theme utility/apply CLI.
- **Integration role:** Localizes appearance configuration flow (theme selection, border size, titlebar buttons) and command-line feedback when applying decoration themes.
- **Risks:** High untranslated volume; fuzzy legacy translations may mislabel actions. Notable source string mentions “pointer theme” in a decoration tool success message, worth upstream wording review.
- **Study notes:** Prioritize new privacy-related button strings and border-size labels for consistency with other KWin modules.

### [kcm_kwinrules.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ku/kcm_kwinrules.po)
- **Purpose:** Kurdish localization for the per-window rules editor/import-export UI.
- **Important symbols/config:** Core rule semantics are exposed via `optionsmodel.cpp` and `rulesmodel.cpp`: match modes (exact/substring/regex), rule application modes (Apply initially/now, Remember, Force, etc.), and large property surface (size/position, desktops, activities, focus, compositing, layering, capture hiding).
- **Dependencies:** `kcmrules.cpp`, `rulesmodel.cpp`, `optionsmodel.cpp`, and QML editors (`RulesEditor.qml`, `ValueEditor.qml`, file dialogs).
- **Integration role:** User-facing layer for authoring rule objects (`*.kwinrule`) that KWin consumes for window behavior overrides.
- **Risks:** Semantically dense tooltips are mostly untranslated; misunderstanding rule modes can cause broad unintended behavior (e.g., overly generic matching).
- **Study notes:** Translation QA should treat explanatory tooltips as high priority, not just labels; this module is behavior-critical.

### [kcmkwm.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ku/kcmkwm.po)
- **Purpose:** Kurdish localization for KWin window behavior settings (focus, mouse/titlebar actions, movement/snap, advanced placement, PiP).
- **Important symbols/config:** UI is split across `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; many `kcfg_*` keys correspond to behavioral policies (focus stealing level, placement mode, snapping zones, desktop activation behavior, modifier-based actions).
- **Dependencies:** Qt Designer `.ui` forms + KConfigXT-bound settings keys; `main.cpp` tab labels and `windows.cpp` policy descriptions.
- **Integration role:** Main control surface for global window-manager interaction policy.
- **Risks:** Many fuzzy/empty entries in highly behavioral text; mistranslation can directly misconfigure user input/focus expectations.
- **Study notes:** Keep terminology aligned with `kcm_kwinrules.po`/`kwin.po` for focus, raise/lower, maximize, and desktop/screen wording.

### [kwin.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ku/kwin.po)
- **Purpose:** Primary Kurdish catalog for KWin runtime (core WM/compositor), helper dialogs, debug console, effects/plugins, shortcuts/actions, and rule-setting schema labels.
- **Important symbols/config:** Very broad coverage: backend/runtime errors, input/debug event taxonomy, user actions (`useractions.cpp`), virtual desktop actions, plugin configs (`plugins/*`), and rule KConfig labels (`rulebooksettingsbase.kcfg`, `rulesettings.kcfg`).
- **Dependencies:** Nearly all KWin subsystems (Wayland/X11 backends, compositor, helpers, plugins, tabbox, rule engine, QML/Qt UI).
- **Integration role:** Central localization layer affecting both end-user workflows and diagnostic/support surfaces.
- **Risks:** Catalog appears substantially stale versus modern source surface (Wayland, PipeWire, EIS remote-control prompts, screenshot privacy, tiles/overview). Large untranslated area means mixed-language UX and reduced clarity in high-stakes dialogs.
- **Study notes:** Triage by impact: 1) safety/permission dialogs, 2) window action labels/shortcuts, 3) rule-engine and troubleshooting strings; then broader plugin/UI coverage.

