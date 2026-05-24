# Research: sources/desktop/kwin/po/ga/kcm_kwin_virtualdesktops.po

Source group: `group-011020-e8d937a1e861`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/ga/kcm_animations.po`
- **Purpose:** Irish localization for the KWin “Animations” KCM UI (global animation speed + per-effect selectors).
- **Important symbols/config:** `ui/main.qml` strings for speed presets (`Slow`, `Instant`), grouped effect controls (`Window open/close`, `Virtual desktop switching`), and GTK limitation tooltip.
- **Dependencies:** Consumed by KDE i18n at runtime from QML (`ui/main.qml`, `ui/AnimationComboBox.qml`) with `kde-format`/`kde-kuit-format` contexts.
- **Integration role:** Labels and tooltips drive clarity of system animation behavior and cross-tool consistency with other KWin KCMs.
- **Risks/study notes:** Multiple untranslated `msgstr ""` entries; verify coverage for newly added strings (especially long tooltips and group titles).

### `sources/desktop/kwin/po/ga/kcm_kwin_effects.po`
- **Purpose:** Irish localization for the KWin Effects KCM (effect list, filter, and “Get New…” flow).
- **Important symbols/config:** `ui/Effect.qml` metadata string (`Author`, `License`), `ui/main.qml` actions (`Get New…`, `Configure Filter`, `Exclude unsupported effects`).
- **Dependencies:** Backed by effect metadata and KNewStuff-style acquisition UI; rendered via QML.
- **Integration role:** Localizes effect discovery/management UX across installed and downloadable effects.
- **Risks/study notes:** At least one key setting (`Exclude unsupported effects`) is untranslated; check for semantic accuracy in filter-related labels.

### `sources/desktop/kwin/po/ga/kcm_kwin_scripts.po`
- **Purpose:** Irish localization for KWin Script management (import/install/delete scripts).
- **Important symbols/config:** `module.cpp` messages for import success/failure, uninstall errors; file filter `KWin Script (*.kwinscript)`; QML actions (`Install from File…`, `Get New…`, `Delete…`).
- **Dependencies:** Tied to script install service logic in `module.cpp` and UI in `ui/main.qml`.
- **Integration role:** Provides localized operational feedback for script lifecycle actions.
- **Risks/study notes:** Some phrasing quality issues in translated success/error lines; validate Irish grammar and consistency of imperative button labels.

### `sources/desktop/kwin/po/ga/kcm_kwin_virtualdesktops.po`
- **Purpose:** Irish localization for Virtual Desktops KCM (desktop rows, naming, switching behavior, animation/OSD toggles).
- **Important symbols/config:** `desktopsmodel.cpp` compositor error strings; `ui/main.qml` controls for rows, add/rename/remove, wrap-around navigation, per-screen switching.
- **Dependencies:** Strong coupling with compositor communication and desktop model logic (`desktopsmodel.cpp`).
- **Integration role:** User-facing text for creating/managing virtual desktop topology and switch feedback.
- **Risks/study notes:** Very old PO revision metadata vs recent POT date; many untranslated entries and empty plural forms (`Desktop %1`), high risk of mixed-language UI.

### `sources/desktop/kwin/po/ga/kcm_kwindecoration.po`
- **Purpose:** Irish localization for Window Decoration KCM (themes, border sizes, titlebar buttons, helper CLI messages).
- **Important symbols/config:** `declarative-plugin/buttonsmodel.cpp` button names; `kwin-applywindowdecoration.cpp` CLI/help/error strings; QML for titlebar configuration and “Hide from screenshots…” option.
- **Dependencies:** Links decoration models, QML configurators, and command-line apply utility.
- **Integration role:** Central text layer for theme selection, border sizing, and titlebar button customization.
- **Risks/study notes:** Many `fuzzy` and untranslated strings; potential outdated wording conflicts with current feature set (e.g., pointer theme wording in decoration tool message).

### `sources/desktop/kwin/po/ga/kcm_kwinrules.po`
- **Purpose:** Irish localization for KWin Window Rules KCM (matching criteria, rule actions, import/export, editor workflow).
- **Important symbols/config:** `optionsmodel.cpp` rule application modes (`Apply initially`, `Force`, `Remember`, etc.); `rulesmodel.cpp` property catalog (matching, geometry, arrangement, appearance, focus); QML editor strings.
- **Dependencies:** Deeply tied to rules engine models and rule serialization/import formats (`*.kwinrule`).
- **Integration role:** Exposes complex policy controls that map directly to runtime window behavior.
- **Risks/study notes:** Large untranslated surface including guidance tooltips; risk of misconfiguration by users due to missing localized explanations.

### `sources/desktop/kwin/po/ga/kcm_kwintabbox.po`
- **Purpose:** Irish localization for task switcher (Alt+Tab/tabbox) configuration and preview tooling.
- **Important symbols/config:** `layoutpreview.cpp` preview CLI/help, example app names, desktop placeholders; `main.ui` filtering/sorting/shortcuts/visualization options; `shortcutsettings.cpp` action names.
- **Dependencies:** Integrates with tabbox QML switcher styles and shortcut registration.
- **Integration role:** Localizes both configuration and interactive preview path for window switching UX.
- **Risks/study notes:** Newer options (screen target, delay descriptions, one-window-per-app) have missing translations; ensure terminology consistency with other KCMs.

### `sources/desktop/kwin/po/ga/kcm_kwinxwayland.po`
- **Purpose:** Irish localization for Legacy X11 app security/compatibility settings under Wayland.
- **Important symbols/config:** QML groups for keystroke listening levels, mouse-button listening, and pointer/keyboard control permissions; strong security warning texts.
- **Dependencies:** Depends on XWayland policy UI and allowed-apps permission list handling.
- **Integration role:** Critical explanatory text for high-impact security decisions in System Settings.
- **Risks/study notes:** Most advisory strings untranslated; this is high risk because users may not understand security implications.

### `sources/desktop/kwin/po/ga/kcm_virtualkeyboard.po`
- **Purpose:** Irish localization for virtual keyboard availability/showing behavior.
- **Important symbols/config:** `kcmvirtualkeyboard.cpp` base option (`None` / no virtual keyboard), `ui/main.qml` selector and policy modes (`Never`, touch/tablet/mouse variants).
- **Dependencies:** Linked to KWin input method / virtual keyboard settings backend.
- **Integration role:** Controls discoverability and trigger policy for on-screen keyboard usage.
- **Risks/study notes:** `fuzzy` on selector label and untranslated mode values; verify final wording to avoid ambiguous behavior selection.

### `sources/desktop/kwin/po/ga/kcmkwincommon.po`
- **Purpose:** Shared Irish localization for common KWin KCM components (effect categories, scripted config errors).
- **Important symbols/config:** `effectsmodel.cpp` category headers; `genericscriptedconfig.cpp` metadata/file validation errors; translator identity metadata.
- **Dependencies:** Used across multiple KWin settings modules consuming shared effects/config infrastructure.
- **Integration role:** Provides common vocabulary and error reporting consistency between KCMs.
- **Risks/study notes:** Some entries untranslated (e.g., widget load error, virtual desktop animation category); impacts cross-module consistency.

### `sources/desktop/kwin/po/ga/kcmkwinscreenedges.po`
- **Purpose:** Irish localization for screen-edge and touch-edge action configuration.
- **Important symbols/config:** `main.cpp`/`touch.cpp` action list (`Peek at Desktop`, `Overview`, switcher toggles); `main.ui` timing/barrier/tiling and desktop-switch options; `touch.ui` swipe trigger description.
- **Dependencies:** Hooks into edge-trigger engine, window management actions, and multi-screen pointer barrier behavior.
- **Integration role:** User text for configuring hot corners/edges and gesture-triggered window manager actions.
- **Risks/study notes:** Significant untranslated content in modern options (barriers, fullscreen behavior, quarter-tiling); old PO revision suggests lagging maintenance.

### `sources/desktop/kwin/po/ga/kcmkwm.po`
- **Purpose:** Irish localization for core window behavior KCM (focus policy, titlebar/window actions, movement/snapping, advanced policies, PiP).
- **Important symbols/config:** Extensive `*.ui` option labels for click/wheel behaviors, focus stealing levels, placement policy, snap zones, maximize-button actions; `windows.cpp` policy descriptions.
- **Dependencies:** Connected to core KWin behavior settings keys (`kcfg_*`) and multiple tabs in the legacy KCM.
- **Integration role:** Defines language for many low-level WM behaviors; foundational for power-user configuration.
- **Risks/study notes:** Mixed translation completeness with many empty strings for newer UI; ensure consistency between similarly named actions across tabs.

### `sources/desktop/kwin/po/ga/kwin.po`
- **Purpose:** Main Irish catalog for KWin runtime, plugins, debug console, CLI options, user actions, rules schema labels, and error messages.
- **Important symbols/config:**  
  - Core runtime/Wayland/X11 messages (`main_wayland.cpp`, backends, compositor, output management).  
  - Input/debug instrumentation (`debug_console.cpp/.ui`).  
  - Plugin/KCM strings (overview, screencast, blur, translucency, mouse tools, etc.).  
  - Window action command names (`useractions.cpp`) and rule metadata labels (`rulesettings.kcfg`, `rulebooksettingsbase.kcfg`).
- **Dependencies:** Spans almost all KWin subsystems (compositor, input stack, window rules, effects/plugins, helpers).
- **Integration role:** Primary localization layer for both end-user interaction and diagnostics/support surfaces.
- **Risks/study notes:** Very large untranslated portion in newer features (Wayland security/output validation/effects UI); prioritize high-impact areas: security prompts, crash/error diagnostics, and rules/settings terminology consistency.

