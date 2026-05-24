# Research: sources/desktop/kwin/po/se/kcm_kwin_virtualdesktops.po

Source group: `group-011149-e69831804296`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/se/kcm_kwin_virtualdesktops.po`
- **Purpose:** Northern Sami localization catalog for KWin Virtual Desktops KCM (rows, add/rename/remove desktop, wrap navigation, per-screen switching, switching animation/OSD).
- **Important symbols/config:** Standard PO header (`Language: se`, `Plural-Forms: nplurals=2; plural=n != 1;`), context-tagged entries (`msgctxt`), pluralized desktop label (`Desktop %1`), compositor error messages from `desktopsmodel.cpp`, QML UI strings from `ui/main.qml`.
- **Dependencies:** Generated from source strings in `desktopsmodel.cpp` and `ui/main.qml`; consumed by KDE i18n runtime (`kde-format` markers).
- **Integration role:** Supplies end-user text for the Virtual Desktops settings module in Northern Sami; currently mostly fallback because many `msgstr` are empty.
- **Risks:** PO revision is very old (2007) vs POT date 2026; high untranslated coverage; potential UX inconsistency across dialogs and warnings.
- **Study notes:** Prioritize translating operational warnings (“overwrite changes”, compositor save/request failures) and action labels first to reduce unsafe/ambiguous UI behavior.

## `sources/desktop/kwin/po/se/kcm_kwindecoration.po`
- **Purpose:** Northern Sami translations for Window Decoration KCM and related apply-tool messaging.
- **Important symbols/config:** Entries for titlebar button model (`buttonsmodel.cpp`), border-size naming (`utils.cpp`), CLI/apply flow (`kwin-applywindowdecoration.cpp`), QML UI (`ConfigureTitlebar.qml`, `Themes.qml`, `main.qml`), and new privacy button (“Hide from screenshots and screen recordings”).
- **Dependencies:** Source text from decoration KCM C++/QML modules and command-line helper; KDE localization pipeline via PO metadata.
- **Integration role:** Localizes both interactive settings UI and command-line status/error text for applying decoration themes.
- **Risks:** Many empty translations; mixed old/new terminology; one string appears semantically inconsistent (“Successfully applied the pointer theme…” in window decoration tool) and should be checked upstream before translation.
- **Study notes:** Translate button semantics and theme-apply errors together to keep UI and CLI terminology aligned.

## `sources/desktop/kwin/po/se/kcm_kwinrules.po`
- **Purpose:** Localization for KWin “Window Rules” editor (matching, rule application modes, import/export, per-property tooltips).
- **Important symbols/config:** Extensive rule taxonomy in `rulesmodel.cpp`; option strategies in `optionsmodel.cpp` (`Apply initially`, `Remember`, `Force`, etc.); rule naming and duplication in `kcmrules.cpp`; QML editor strings (`RulesEditor.qml`, `ValueEditor.qml`, `OptionsComboBox.qml`).
- **Dependencies:** Tight coupling to KWin rules engine concepts and property names; plural handling for selected counts; KUIT-rich tooltips (`kde-kuit-format`).
- **Integration role:** User-facing layer for authoring rule behavior that maps directly to internal rule model fields and enforcement modes.
- **Risks:** Numerous fuzzy/empty entries can distort nuanced policy meanings (especially “Force” vs “Apply now” vs “Do not affect”); mistranslation here can cause incorrect window behavior expectations.
- **Study notes:** Validate terminology consistency across matching modes and rule-type verbs; high-value review target because strings encode behavior, not just labels.

## `sources/desktop/kwin/po/se/kcmkwincommon.po`
- **Purpose:** Shared/common KWin KCM localization (desktop effect categories, scripted config loading errors).
- **Important symbols/config:** Effect category headers in `effectsmodel.cpp`; scripted package validation/load errors in `genericscriptedconfig.cpp`.
- **Dependencies:** Shared by effect-related KCMs; relies on metadata/package structure terms (`metadata.json`, package existence).
- **Integration role:** Provides reusable translated labels and diagnostics likely surfaced across multiple effect configuration surfaces.
- **Risks:** Mostly untranslated; error diagnostics may display in English while surrounding UI is localized.
- **Study notes:** Translate error-path strings early; they are critical for troubleshooting broken effect packages.

## `sources/desktop/kwin/po/se/kcmkwm.po`
- **Purpose:** Localization for classic KWin window behavior settings (focus, mouse/titlebar actions, movement/snap, advanced placement, PiP).
- **Important symbols/config:** Heavy `.ui`-driven key set (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`), with many `kcfg_*`-bound settings and explanatory `whatsThis` HTML docs; tab names from `main.cpp`.
- **Dependencies:** Qt Designer UI forms, KDE config binding keys, and KWin policy text in `windows.cpp`.
- **Integration role:** Maps configuration controls to window manager behavior policies (focus model, raise rules, snap zones, desktop switching behavior).
- **Risks:** Dense semantic content and long help texts are largely untranslated; risk of users misconfiguring focus/raise/shortcut interactions due to fallback English.
- **Study notes:** Treat focus policy and focus-stealing descriptions as priority translation domain; they carry safety/usability implications and cross-reference other settings.

## `sources/desktop/kwin/po/se/kwin.po`
- **Purpose:** Main Northern Sami catalog for core KWin runtime, helpers, effects/plugins, debug console, rules schema labels, actions, and Wayland/X11 backend messages.
- **Important symbols/config:** Very broad coverage: backend status/errors, ICC/profile validation errors, debug event taxonomy, helper dialogs (`killer`, `dialoghelper`), effect/plugin configs, action names/shortcuts (`useractions.cpp`), KConfig schema labels (`rulesettings.kcfg`, `rulebooksettingsbase.kcfg`), desktop/screen switching commands.
- **Dependencies:** Core KWin subsystems (compositor, input stack, Wayland/Xwayland, output management, plugins, tabbox, rules engine), Qt/KDE UI layers, KRunner integration.
- **Integration role:** Primary localization surface for both UI and operational/runtime feedback across nearly all KWin features.
- **Risks:** Large untranslated footprint plus fuzzy legacy entries; terminology drift likely (old translations mixed with newer feature set like screen capture privacy, adaptive sync, Wayland-specific errors); inconsistent translation quality can affect discoverability of actions and diagnostics.
- **Study notes:** Segment translation work by subsystem (core runtime errors, window actions, plugin UIs, debug console) and enforce glossary consistency for shared concepts (`Desktop`, `Screen`, `Window`, `Focus`, `Fullscreen`, `Hide from screenshots`).

