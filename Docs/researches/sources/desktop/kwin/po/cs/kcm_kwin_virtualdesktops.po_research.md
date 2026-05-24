# Research: sources/desktop/kwin/po/cs/kcm_kwin_virtualdesktops.po

Source group: `group-010975-4e2e5582f547`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_animations.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_animations.po)
- **Purpose:** Czech localization for the KWin Animations KCM (global speed + per-effect toggles/configure actions).
- **Important symbols/config:** `msgctxt` usage for UI semantics (`@title:group`, `@label:listbox`, tooltips), plural config in header, `kde-kuit-format` strings with `<interface>` markup.
- **Dependencies:** QML UI files (`ui/main.qml`, `ui/AnimationComboBox.qml`), KDE i18n formatting rules.
- **Integration role:** Feeds translated labels/tooltips directly into animation settings UI.
- **Risks:** Multiple untranslated entries (`msgstr ""`) in core controls; user-visible mixed-language UI likely.
- **Study notes:** Prioritize untranslated strings around speed and desktop animation groups; verify KUIT tags survive translation unchanged.

### [/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_kwin_effects.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_kwin_effects.po)
- **Purpose:** Czech strings for KWin Effects KCM listing/config/filter UI.
- **Important symbols/config:** Effect metadata display (`Author/License`), action labels (`Get New…`, filter toggles).
- **Dependencies:** QML (`ui/Effect.qml`, `ui/main.qml`), KNewStuff integration implied by “Get New…”.
- **Integration role:** Localizes effect browsing and filtering workflow.
- **Risks:** Header revision (2023) is older than POT date (2025), so untranslated drift is possible beyond visible subset.
- **Study notes:** Check completeness against current template and new effect-management strings.

### [/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_kwin_scripts.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_kwin_scripts.po)
- **Purpose:** Localization for KWin Scripts KCM (import, install, delete, error/success notices).
- **Important symbols/config:** Placeholder-bearing messages (`%1`) for install/uninstall outcomes; file filter `*.kwinscript`.
- **Dependencies:** C++ module backend (`module.cpp`) + QML frontend (`ui/main.qml`).
- **Integration role:** Supports script lifecycle UX and diagnostics in Czech.
- **Risks:** Error strings must preserve placeholders and line breaks exactly; mistranslation can obscure failure causes.
- **Study notes:** Validate `%1` handling and punctuation consistency in user notifications.

### [/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_kwin_virtualdesktops.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_kwin_virtualdesktops.po)
- **Purpose:** Czech translation for Virtual Desktops KCM (layout, rows, switching behavior, OSD/animation options).
- **Important symbols/config:** Plural form for `Desktop %1`; compositor error messages; rename/apply/cancel tooltips.
- **Dependencies:** `desktopsmodel.cpp` backend and QML controls (`ui/main.qml`).
- **Integration role:** Localizes both configuration controls and runtime failure feedback from compositor IPC.
- **Risks:** Some empty `msgstr` entries remain; critical warnings about external changes must stay clear to avoid accidental overwrite.
- **Study notes:** Focus on untranslated rename/screen-independent switching strings and consistency of “desktop” vs “workspace” wording.

### [/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_kwindecoration.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_kwindecoration.po)
- **Purpose:** Localization for window decoration KCM + `kwin-applywindowdecoration` CLI helper output.
- **Important symbols/config:** Titlebar button names, border-size labels, command-line help/status text, theme resolution diagnostics.
- **Dependencies:** QML UI, C++ helpers (`kwin-applywindowdecoration.cpp`, `utils.cpp`, buttons model).
- **Integration role:** Bridges GUI theme customization and CLI theme application with localized feedback.
- **Risks:** Several new security/privacy-related strings (“Hide from screenshots…”) are untranslated; one message says “pointer theme” in decoration tool context, worth source-level semantic check.
- **Study notes:** Audit untranslated CLI text first (high support/debug value), then button/tooltips.

### [/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_kwinrules.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_kwinrules.po)
- **Purpose:** Czech localization for the Window Rules KCM (matching criteria, rule application modes, import/export, property editor).
- **Important symbols/config:** Rule mode taxonomy (`Apply initially`, `Force`, `Remember`, etc.), extensive tooltips with KUIT markup, large property catalog and enums.
- **Dependencies:** Core models (`rulesmodel.cpp`, `optionsmodel.cpp`), QML editors/dialogs.
- **Integration role:** Localizes a complex policy system directly affecting per-window behavior and automation.
- **Risks:** Many `#, fuzzy` entries and untranslated explanatory tooltips; semantic errors here can cause misconfigured rules with hard-to-diagnose behavior.
- **Study notes:** High-priority review file; verify all placeholders, KUIT tags, and nuanced policy wording.

### [/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_kwintabbox.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_kwintabbox.po)
- **Purpose:** Localization for Task Switcher (Alt+Tab) KCM and preview utility strings.
- **Important symbols/config:** Main/Alternative profiles, filtering/sorting options, screen targeting, shortcut labels.
- **Dependencies:** Qt Designer UI (`main.ui`), preview backend (`layoutpreview.cpp`), shortcut settings backend.
- **Integration role:** Provides localized configuration for window switching behavior and visualization.
- **Risks:** Some strings look partially translated/awkward; fuzzy entries around screen-selection options may confuse multi-monitor users.
- **Study notes:** Recheck recently added “Show on screen” and “Active/Primary screen” terminology.

### [/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_kwinxwayland.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_kwinxwayland.po)
- **Purpose:** Localization for Legacy X11 App Support security/compatibility controls under Wayland.
- **Important symbols/config:** Security-tiered options for keystroke listening, mouse buttons, and remote input control permissions.
- **Dependencies:** QML UI with heavy explanatory `@info:usagetip` text; integrates with allowed-apps list management.
- **Integration role:** Critical UX layer for security posture decisions around XWayland.
- **Risks:** Many untranslated warnings/tips; this is high-impact because users may make unsafe choices without localized guidance.
- **Study notes:** Prioritize full translation and precision of risk warnings.

### [/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_virtualkeyboard.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcm_virtualkeyboard.po)
- **Purpose:** Czech strings for virtual keyboard KCM visibility policy.
- **Important symbols/config:** Policy enum (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`), selector label.
- **Dependencies:** Small C++ backend + QML selector UI.
- **Integration role:** Controls when on-screen keyboard appears in session.
- **Risks:** Very old PO revision (2021) vs POT (2026); new policy labels are untranslated and one fuzzy label still maps to old meaning.
- **Study notes:** Needs refresh pass; low volume, quick win.

### [/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcmkwincommon.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcmkwincommon.po)
- **Purpose:** Shared localization for KWin KCM common components (effect categories, scripted config errors).
- **Important symbols/config:** Canonical effect category names; generic package/metadata error messages.
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp` used by multiple KCMs.
- **Integration role:** Provides baseline terminology reused across effects-related configuration pages.
- **Risks:** Some backend error strings remain untranslated; inconsistent shared terminology can propagate across modules.
- **Study notes:** Treat as glossary anchor for effect categories to keep cross-KCM wording stable.

### [/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcmkwinscreenedges.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcmkwinscreenedges.po)
- **Purpose:** Localization for screen-edge and touch-edge trigger configuration.
- **Important symbols/config:** Edge actions catalog, activation/reactivation delays, corner/edge barriers, tiling triggers.
- **Dependencies:** C++ action providers (`main.cpp`, `touch.cpp`) plus Qt UI forms (`main.ui`, `touch.ui`).
- **Integration role:** Localizes gesture/edge automation controls affecting navigation and window management.
- **Risks:** Fuzzy pointer/cursor wording transitions; newly introduced edge-barrier text partly untranslated.
- **Study notes:** Verify consistency of “pointer” terminology and barrier explanations for multi-screen setups.

### [/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcmkwm.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kcmkwm.po)
- **Purpose:** Czech localization for core window behavior KCM tabs (focus, actions, movement, advanced, PiP).
- **Important symbols/config:** Large action enums for clicks/wheel/modifier combos, focus policies, snapping zones, PiP corner/margin.
- **Dependencies:** Multiple `.ui` forms + controller code (`main.cpp`, `windows.cpp`).
- **Integration role:** Central user-facing policy surface for window interaction semantics.
- **Risks:** High complexity and dense option vocabulary; untranslated explanatory HTML (`whatsThis`) can reduce usability and increase misconfiguration.
- **Study notes:** Build terminology map for focus/raise/activate variants before editing to avoid subtle mistranslations.

### [/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kwin.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/cs/kwin.po)
- **Purpose:** Main Czech catalog for KWin runtime, debug console, CLI options, effects/plugins, window actions, and protocol/runtime errors.
- **Important symbols/config:** Massive cross-component coverage (Wayland/X11 backends, ICC/profile errors, screencast/screenshot prompts, rules `.kcfg` labels, user action commands).
- **Dependencies:** Nearly all KWin subsystems and plugins; Qt/KDE i18n with contexts, KUIT, plural rules.
- **Integration role:** Primary localization layer for both end-user and support/debug-facing text across compositor/session lifecycle.
- **Risks:** Size and breadth increase regression risk; mixed translation freshness (some fuzzy/untranslated entries) can hurt diagnostics and security messaging; placeholders/markup integrity is critical.
- **Study notes:** Triage by impact: (1) security/privacy prompts, (2) error diagnostics, (3) core window-action labels, then long-tail plugin config text.

