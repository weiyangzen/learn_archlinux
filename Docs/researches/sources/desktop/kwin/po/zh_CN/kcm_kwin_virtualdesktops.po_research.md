# Research: sources/desktop/kwin/po/zh_CN/kcm_kwin_virtualdesktops.po

Source group: `group-011225-5b3611460bab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/zh_CN/kcm_animations.po`
- **Purpose:** Simplified Chinese localization for the KWin Animations KCM (global speed + per-effect toggles/configure actions).
- **Important symbols/config:** PO header metadata, `Plural-Forms: nplurals=1; plural=0;`, many `msgctxt` UI semantics (`@title:group`, `@info:tooltip`, `Animation speed`).
- **Dependencies:** Strings map to QML (`ui/main.qml`, `ui/AnimationComboBox.qml`) and KDE i18n formatting (`kde-format`, `kde-kuit-format`).
- **Integration role:** Supplies labels/tooltips for animation speed and effect-specific controls in System Settings.
- **Risks:** GTK compatibility warning text is nuanced; mistranslation can mislead behavior expectations. PO revision lag vs POT date may indicate potential missing/new strings.
- **Study notes:** Good example of context-sensitive terms (“Instant”, “None”, “Configure…”) and mixed inline markup (`<interface>`).

## `sources/desktop/kwin/po/zh_CN/kcm_kwin_effects.po`
- **Purpose:** Localization for the Desktop Effects KCM list/filter/install UI.
- **Important symbols/config:** Effect metadata text (`Author`, `License`), actions (`Get New…`, `Configure Filter`, unsupported filter toggle).
- **Dependencies:** QML files `ui/Effect.qml`, `ui/main.qml`; KDE store integration implied by “Get New…”.
- **Integration role:** User-facing text for browsing and filtering compositing effects.
- **Risks:** Small file, so missing/incorrect terminology has high visibility.
- **Study notes:** Keep wording short to fit list rows/buttons.

## `sources/desktop/kwin/po/zh_CN/kcm_kwin_scripts.po`
- **Purpose:** Localization for KWin Scripts KCM, including import/uninstall flows.
- **Important symbols/config:** File picker filter `*.kwinscript`, success/error templates with `%1`, install/remove actions.
- **Dependencies:** C++ backend (`module.cpp`) plus QML actions (`ui/main.qml`).
- **Integration role:** Bridges UI and script package management messages.
- **Risks:** Placeholder misuse (`%1`) would break runtime message clarity.
- **Study notes:** Error-path strings are operationally important for troubleshooting.

## `sources/desktop/kwin/po/zh_CN/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for Virtual Desktops KCM (layout, naming, switching visuals).
- **Important symbols/config:** Numbered desktop naming with plural entry, compositor error messages, switch animation/OSD toggles.
- **Dependencies:** `desktopsmodel.cpp` and `ui/main.qml`; compositor IPC/state sync.
- **Integration role:** User text for creating/renaming/removing desktops and behavior options.
- **Risks:** Warnings about external changes and overwrite are critical; mistranslation may cause accidental config loss.
- **Study notes:** Includes both structural settings (rows, wraparound, per-screen switching) and UX feedback.

## `sources/desktop/kwin/po/zh_CN/kcm_kwindecoration.po`
- **Purpose:** Localization for Window Decorations KCM and helper CLI (`kwin-applywindowdecoration`).
- **Important symbols/config:** Titlebar button names, border-size presets, theme apply/list/error messages, screenshot-hiding button options.
- **Dependencies:** C++ (`buttonsmodel.cpp`, `kcm.cpp`, `utils.cpp`, helper CLI) + QML config UIs.
- **Integration role:** Text layer for theme selection, titlebar button editing, and command-line theme application feedback.
- **Risks:** One message says “pointer theme” in success text within window-decoration tool context, which may confuse users if source is inconsistent.
- **Study notes:** Good coverage of feature discoverability via tooltips and contextual guidance.

## `sources/desktop/kwin/po/zh_CN/kcm_kwinrules.po`
- **Purpose:** Localization for advanced per-window/per-app rules editor.
- **Important symbols/config:** Extensive rule property taxonomy, match modes, rule application policies (“Apply initially”, “Force”, etc.), import/export UI.
- **Dependencies:** `kcmrules.cpp`, `rulesmodel.cpp`, `optionsmodel.cpp`, and multiple QML editors.
- **Integration role:** Core text surface for one of KWin’s most complex configuration systems.
- **Risks:** High semantic density; mistranslation can change user mental model of rule precedence and behavior. Many `%1`/plural/context entries demand strict accuracy.
- **Study notes:** Useful reference for KWin rule schema terms (also mirrored in `rulesettings.kcfg` in `kwin.po`).

## `sources/desktop/kwin/po/zh_CN/kcm_kwintabbox.po`
- **Purpose:** Localization for task switcher (Alt+Tab/tabbox) settings and preview tooling.
- **Important symbols/config:** Switching modes, filtering dimensions (desktop/activity/screen/minimized), visualization and shortcut labels.
- **Dependencies:** C++ (`layoutpreview.cpp`, `shortcutsettings.cpp`, `main.cpp`) and Qt Designer UI (`main.ui`).
- **Integration role:** Defines wording for behavior filters and shortcut mapping for main/alternative switchers.
- **Risks:** Terminology consistency with other KCMs (“Current desktop”, “Activities”, “Screens”) is important for usability.
- **Study notes:** Includes both runtime actions and config-only descriptors.

## `sources/desktop/kwin/po/zh_CN/kcm_kwinxwayland.po`
- **Purpose:** Localization for Legacy X11 app support/security settings under Wayland.
- **Important symbols/config:** Security-level options for keystroke listening, mouse button listening, and input control permissions.
- **Dependencies:** QML-only surface (`ui/main.qml`) with rich `@info:usagetip` warnings.
- **Integration role:** Communicates explicit security/compatibility tradeoffs for XWayland behavior.
- **Risks:** This is safety-critical wording; ambiguity can lead to insecure user choices.
- **Study notes:** Strong example of policy UX: progressive severity + explicit risk notes.

## `sources/desktop/kwin/po/zh_CN/kcm_virtualkeyboard.po`
- **Purpose:** Localization for virtual keyboard selection/auto-show policy.
- **Important symbols/config:** “None” backend option and display trigger modes.
- **Dependencies:** C++ model (`kcmvirtualkeyboard.cpp`) + QML selector (`ui/main.qml`).
- **Integration role:** User-facing policy text for when the on-screen keyboard appears.
- **Risks:** `msgstr` is empty for “With Touch, Tablet, and Mouse”, so UI may fall back to English.
- **Study notes:** Small but user-visible; good candidate for translation completeness checks.

## `sources/desktop/kwin/po/zh_CN/kcmkwincommon.po`
- **Purpose:** Shared localization for common KWin KCM components (effects model, scripted config loading errors).
- **Important symbols/config:** Effect category labels and package metadata/file validation errors.
- **Dependencies:** C++ common backend (`effectsmodel.cpp`, `genericscriptedconfig.cpp`).
- **Integration role:** Reused text across multiple KWin settings modules.
- **Risks:** Error strings are diagnostic; clarity affects support/debug efficiency.
- **Study notes:** Helps map shared effect taxonomy used in other modules.

## `sources/desktop/kwin/po/zh_CN/kcmkwinscreenedges.po`
- **Purpose:** Localization for screen-edge and touch-edge action configuration.
- **Important symbols/config:** Edge action list, delay/cooldown, edge/corner barriers, desktop switching-on-edge modes.
- **Dependencies:** C++ action providers (`main.cpp`, `touch.cpp`) + Qt Designer UIs (`main.ui`, `touch.ui`).
- **Integration role:** Human-readable layer for hot-corner/edge gesture behaviors.
- **Risks:** Technical parameters (delay, px, barrier semantics) need precise wording to avoid misconfiguration.
- **Study notes:** Multi-screen ergonomics settings are heavily represented.

## `sources/desktop/kwin/po/zh_CN/kcmkwm.po`
- **Purpose:** Localization for core window behavior KCM (focus, mouse/titlebar actions, movement, advanced, PiP).
- **Important symbols/config:** Extensive action enums for click/wheel/modifier combinations, focus policies, snap zones, placement rules.
- **Dependencies:** Multiple `.ui` files (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) plus `windows.cpp` descriptive guidance.
- **Integration role:** Main configuration text for KWin interaction model.
- **Risks:** Very dense option space; inconsistent translations can cause policy misunderstandings (especially focus-stealing and mouse-precedence modes).
- **Study notes:** `windows.cpp` explanatory paragraphs are key for understanding intended behavior differences.

## `sources/desktop/kwin/po/zh_CN/kwin.po`
- **Purpose:** Primary localization catalog for KWin runtime, helpers, effects, rules schema labels, debug console, and user actions.
- **Important symbols/config:** Huge symbol surface including Wayland/X11 backend messages, ICC/profile validation errors, effect actions, window action verbs, `rulesettings.kcfg` labels.
- **Dependencies:** Broad: core compositor/backends, helpers, plugins, tabbox, virtual desktop manager, output management, UI `.ui` and QML files.
- **Integration role:** Central language pack for both interactive UI and low-level diagnostics across KWin.
- **Risks:** High impact of translation drift. Notable incompleteness: `debug_console.ui` “Pick Window…” appears untranslated (`msgstr ""`). Some strings are operationally critical (security prompts, crash/recovery, output config failures).
- **Study notes:** Best single file for tracing KWin feature breadth and terminology consistency across modules.

