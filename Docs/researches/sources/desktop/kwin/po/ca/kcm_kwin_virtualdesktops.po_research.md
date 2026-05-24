# Research: sources/desktop/kwin/po/ca/kcm_kwin_virtualdesktops.po

Source group: `group-010964-eed5f11d7349`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/ca/kcm_animations.po`
- **Purpose:** Catalan localization for the KWin “Animations” KCM UI.
- **Important symbols/config:** Global animation speed labels (`Slow`, `Instant`), per-effect selectors (open/close, maximize, minimize, fullscreen, desktop switch), and “Configure…” actions.
- **Dependencies:** Strings map to `ui/main.qml` and `ui/AnimationComboBox.qml`; uses KDE i18n contexts (`@label`, `@info:tooltip`, etc.).
- **Integration role:** User-facing text for desktop animation policy and effect-specific controls.
- **Risks/study notes:** Explicit GTK caveat in tooltip (duration not honored, disable still honored for instant mode) is behavior-critical text to keep accurate.

### `sources/desktop/kwin/po/ca/kcm_kwin_effects.po`
- **Purpose:** Catalan localization for KWin Effects management KCM.
- **Important symbols/config:** Effect metadata display (`Author`, `License`), “Get New…”, filter configuration, and unsupported-effect exclusion.
- **Dependencies:** `ui/Effect.qml`, `ui/main.qml`; interacts with effect discovery/install UX.
- **Integration role:** Text layer for enabling/disabling and browsing compositor effects.
- **Risks/study notes:** PO revision is older than POT in this snapshot, so untranslated/new strings are a likely gap.

### `sources/desktop/kwin/po/ca/kcm_kwin_scripts.po`
- **Purpose:** Catalan localization for KWin scripts KCM.
- **Important symbols/config:** Import flow (`*.kwinscript`), success/failure messages, uninstall error string, “Install from File…”, “Get New…”, “Delete…”.
- **Dependencies:** `module.cpp` plus `ui/main.qml`; backed by script install/uninstall service calls.
- **Integration role:** Bridges script package lifecycle actions to localized UX.
- **Risks/study notes:** Error placeholder `%1` comes from backend service; clarity depends on backend error quality.

### `sources/desktop/kwin/po/ca/kcm_kwin_virtualdesktops.po`
- **Purpose:** Catalan localization for Virtual Desktops KCM.
- **Important symbols/config:** Desktop naming/plurals, row layout, add/rename/remove, navigation wrap, per-screen switching, animation/OSD toggles.
- **Dependencies:** `desktopsmodel.cpp` + QML UI; compositor IPC error strings are exposed directly.
- **Integration role:** Localization for desktop topology editing and behavior policies.
- **Risks/study notes:** Includes conflict warning when desktops changed externally; indicates concurrent state mutation risk with overwrite on save.

### `sources/desktop/kwin/po/ca/kcm_kwindecoration.po`
- **Purpose:** Catalan localization for window decoration KCM and apply tool.
- **Important symbols/config:** Titlebar button catalog (menu/minimize/maximize/close/etc.), border-size labels, titlebar button editor strings, “Hide from screenshots…” options, CLI apply/list theme messages.
- **Dependencies:** `declarative-plugin/buttonsmodel.cpp`, `kcm.cpp`, `kwin-applywindowdecoration.cpp`, `ui/*.qml`, `utils.cpp`.
- **Integration role:** Supports both GUI configuration and command-line theme application messaging.
- **Risks/study notes:** One success string references “pointer theme” in a window decoration tool context, worth verifying upstream for wording consistency.

### `sources/desktop/kwin/po/ca/kcm_kwinrules.po`
- **Purpose:** Catalan localization for KWin per-window/per-app rules editor.
- **Important symbols/config:** Rule matching modes (`Exact`, `Substring`, `Regex`, etc.), rule application semantics (`Apply initially/now`, `Remember`, `Force`, `Force temporarily`), large property taxonomy (geometry, focus, arrangement, appearance, shortcuts, layer, adaptive sync, tearing, capture hiding).
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, and QML editors.
- **Integration role:** Text backbone for advanced policy engine that maps window properties to enforced behavior.
- **Risks/study notes:** High complexity and many safety tooltips; translation precision is critical because semantics affect persistent window behavior and can be disruptive if misunderstood.

### `sources/desktop/kwin/po/ca/kcm_kwintabbox.po`
- **Purpose:** Catalan localization for task switcher (Alt+Tab/tabbox) KCM and preview tool.
- **Important symbols/config:** Main/Alternative switchers, “Get New Task Switcher Styles…”, sorting/filtering across desktops/activities/screens/minimization, delay, visualization settings, shortcut action names.
- **Dependencies:** `layoutpreview.cpp`, `main.cpp`, `main.ui`, `shortcutsettings.cpp`.
- **Integration role:** Provides localized controls for window-switching model and presentation.
- **Risks/study notes:** Contains explicit warning that focus policy may limit navigation behavior; cross-module consistency with focus settings is important.

### `sources/desktop/kwin/po/ca/kcm_kwinxwayland.po`
- **Purpose:** Catalan localization for legacy X11 app support/security policy under XWayland.
- **Important symbols/config:** Security tiers for keystroke listening, mouse button listening, and pointer/keyboard control (`Prohibited` → `Always allowed`/allow-without-prompt).
- **Dependencies:** QML UI only in snippet, but semantics tie to XWayland permission enforcement.
- **Integration role:** User-facing risk/compatibility tradeoff controls for legacy app behavior.
- **Risks/study notes:** Warnings are security-sensitive; wording must remain unambiguous about keylogging/control-takeover risk.

### `sources/desktop/kwin/po/ca/kcm_virtualkeyboard.po`
- **Purpose:** Catalan localization for virtual keyboard KCM.
- **Important symbols/config:** Provider selection including `None`, and display policy (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`).
- **Dependencies:** `kcmvirtualkeyboard.cpp`, `ui/main.qml`.
- **Integration role:** Controls compositor-side virtual keyboard activation policy.
- **Risks/study notes:** Small module but policy labels must clearly distinguish trigger conditions.

### `sources/desktop/kwin/po/ca/kcmkwincommon.po`
- **Purpose:** Shared Catalan localization for common KWin KCM components.
- **Important symbols/config:** Effect category labels and scripted-config load errors (`metadata.json` missing/invalid, file missing, widget load failure).
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Reused vocabulary and error reporting across multiple KWin settings modules.
- **Risks/study notes:** These generic errors are key for diagnosing broken third-party/scripted effects packages.

### `sources/desktop/kwin/po/ca/kcmkwinscreenedges.po`
- **Purpose:** Catalan localization for screen edge and touch-edge action configuration.
- **Important symbols/config:** Edge/corner actions (`Peek`, `Lock`, `KRunner`, `Present Windows`, `Overview`, `Grid`, switchers), activation/reactivation delays, corner/edge barriers, tiling/maximize edge gestures.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Text for gesture/hot-corner automation and multi-screen pointer barrier tuning.
- **Risks/study notes:** Timing/barrier units (`ms`, `px`, `%`) are behavior-critical; mistranslation can cause confusing UX tuning.

### `sources/desktop/kwin/po/ca/kcmkwm.po`
- **Purpose:** Catalan localization for classic KWin window behavior KCM (focus/actions/movement/advanced/PiP).
- **Important symbols/config:** Click/focus policies, titlebar/frame mouse actions, modifier-based move/resize, snapping zones, placement policy, focus-stealing levels, maximize-button behaviors, multiscreen focus.
- **Dependencies:** Multiple UI forms (`actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) plus `main.cpp` and `windows.cpp` policy descriptions.
- **Integration role:** Central user policy surface for interaction model of windows.
- **Risks/study notes:** Dense policy text with nuanced differences; inconsistent translation here can materially alter user interpretation of focus and activation mechanics.

### `sources/desktop/kwin/po/ca/kwin.po`
- **Purpose:** Main Catalan localization catalog for KWin runtime, helpers, plugins, debug console, actions, rules schema labels, and Wayland/X11 operational messages.
- **Important symbols/config:**  
  - Core backend/runtime diagnostics (Wayland/X11 windowed modes, ICC profile validation, output management errors).  
  - Input/debug event taxonomy (pointer, keyboard, touch, tablet, gestures).  
  - User action command names and global shortcuts (move/resize/tile/screen/desktop operations).  
  - Plugin/KCM strings across effects (overview, window view, screencast, blur, translucency, zoom, etc.).  
  - Rule schema labels in `*.kcfg` entries for window-rule persistence.
- **Dependencies:** Broad cross-tree coverage: core compositor code, helpers, plugins, QML UIs, KConfig schema metadata.
- **Integration role:** Primary localization surface for nearly all KWin user-visible runtime and configuration messaging.
- **Risks/study notes:** Highest-impact file; contains operational error strings and security/permission prompts. Also includes deprecated/obsolete entries, so synchronization with current POT is an ongoing maintenance concern.

