# Research: sources/desktop/kwin/po/sv/kcm_kwin_virtualdesktops.po

Source group: `group-011176-d4dce78da7ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/sv/kcm_animations.po`
- **Purpose:** Swedish localization for the KWin Animations KCM (`ui/AnimationComboBox.qml`, `ui/main.qml`), covering global animation speed and per-animation selectors.
- **Important symbols/config:** `msgctxt` is used heavily to disambiguate UI usage (`@label:listbox`, `@info:tooltip`, `Animation speed`); includes GTK compatibility warning text for “Instant”.
- **Dependencies:** Depends on source string IDs from QML files and KDE i18n formatting (`kde-format`, `kde-kuit-format`).
- **Integration role:** Provides runtime Swedish UI text for animation controls in System Settings.
- **Risks:** Translation freshness mismatch (`POT-Creation-Date 2026-04-23` vs `PO-Revision-Date 2025-05-31`) suggests potential untranslated/new strings not visible in this excerpt.
- **Study notes:** Good example of context-rich strings and accessibility-style explanatory tooltip translation.

### `sources/desktop/kwin/po/sv/kcm_kwin_effects.po`
- **Purpose:** Swedish localization for Desktop Effects KCM list/filter UI and effect metadata display.
- **Important symbols/config:** Strings for “Get New…”, filter configuration, and “Exclude unsupported effects”; `ui/Effect.qml` includes author/license composite string.
- **Dependencies:** QML UI files (`ui/main.qml`, `ui/Effect.qml`) and KDE translation context tags.
- **Integration role:** Localizes effects browsing and management workflow.
- **Risks:** Old `#~` obsolete entries show churn in UI text; may confuse maintenance if syncing translations manually.
- **Study notes:** Compact file with mostly active operational UI strings plus many historical removed entries.

### `sources/desktop/kwin/po/sv/kcm_kwin_scripts.po`
- **Purpose:** Swedish localization for KWin Scripts KCM, including import/install/uninstall flows.
- **Important symbols/config:** C++ strings in `module.cpp` handle success/error notifications with placeholders (`%1`), plus QML actions (“Install from File…”, “Get New…”, “Delete…”).
- **Dependencies:** `module.cpp` backend messages and QML frontend actions; KDE format placeholders must stay intact.
- **Integration role:** Supports script package lifecycle UX (`*.kwinscript`) in Swedish.
- **Risks:** Error message placeholders are critical; malformed `%1` handling would break clarity. Some obsolete fuzzy entries indicate past wording uncertainty.
- **Study notes:** Good file for tracing backend-to-UI message propagation in KCMs.

### `sources/desktop/kwin/po/sv/kcm_kwin_virtualdesktops.po`
- **Purpose:** Swedish localization for Virtual Desktops KCM, including layout, naming, navigation, and compositor error reporting.
- **Important symbols/config:** Pluralized desktop naming (`msgid_plural`), compositor failure strings, and warnings about external config changes.
- **Dependencies:** `desktopsmodel.cpp` backend status/errors and `ui/main.qml` controls.
- **Integration role:** Localizes both settings UI and runtime error/warning dialogs.
- **Risks:** At least one active untranslated string (`"Switch desktops independently for each screen"` has empty `msgstr`), causing mixed-language UI.
- **Study notes:** Strong example of KCM with both model-layer diagnostics and QML presentation strings.

### `sources/desktop/kwin/po/sv/kcm_kwindecoration.po`
- **Purpose:** Swedish localization for Window Decorations KCM and `kwin-applywindowdecoration` CLI helper messaging.
- **Important symbols/config:** Button model entries (`buttonsmodel.cpp`), border size labels (`utils.cpp`), theme-apply CLI diagnostics, and titlebar-button configuration strings.
- **Dependencies:** Mixed C++/QML/CLI surfaces; numerous contextual strings (`@option:check`, `@info:tooltip`).
- **Integration role:** Localizes theme selection, titlebar button customization, and command-line theme-application feedback.
- **Risks:** Multiple fuzzy entries and at least one untranslated active string (`"Hide from screenshots and screen recordings"`). Also notable semantic inconsistency: window decoration tool message says “pointer theme” (likely upstream/source issue) and Swedish keeps old “markörtema”.
- **Study notes:** High-change file; useful for auditing regressions when new privacy/screencast-related controls are introduced.

### `sources/desktop/kwin/po/sv/kcm_kwinrules.po`
- **Purpose:** Swedish localization for Window Rules KCM (rule creation, matching, property actions, import/export).
- **Important symbols/config:** Rich property/action taxonomy in `rulesmodel.cpp` and `optionsmodel.cpp` (e.g., `Apply initially`, `Force`, `Do not affect`), many tooltips with behavior semantics.
- **Dependencies:** Deep dependence on C++ rule models and QML editor dialogs (`ui/RulesEditor.qml`, `ui/ValueEditor.qml`).
- **Integration role:** Critical for explaining advanced rule logic to users; translation quality directly affects correct rule setup.
- **Risks:** Some active strings remain untranslated (`msgstr ""` for items like “Match”, “Has parent window”, new privacy-control strings). Fuzzy markers indicate unresolved updates in behavior-heavy text.
- **Study notes:** Most semantically dense file in this set; prioritize for QA because mistranslation can cause configuration mistakes.

### `sources/desktop/kwin/po/sv/kcm_kwintabbox.po`
- **Purpose:** Swedish localization for task/window switcher (Alt+Tab) configuration and preview helper.
- **Important symbols/config:** Main/Alternative switcher profiles, filtering axes (desktop/activity/screen/minimization), visualization settings, shortcut labels.
- **Dependencies:** `main.ui`, `layoutpreview.cpp`, `shortcutsettings.cpp`, `main.cpp`.
- **Integration role:** Localizes both UX controls and preview/demo identifiers for switcher layouts.
- **Risks:** Several active untranslated strings in visualization/delay/show-screen section, yielding mixed Swedish/English UI.
- **Study notes:** Good coverage of both classic QWidget `.ui` and C++ action registration text.

### `sources/desktop/kwin/po/sv/kcm_kwinxwayland.po`
- **Purpose:** Swedish localization for XWayland security/compatibility policy UI (keystroke listening, mouse buttons, pointer/keyboard control).
- **Important symbols/config:** Radio/check options define security levels from prohibited to always allowed; strong warning copy about password/typing capture risks.
- **Dependencies:** `ui/main.qml` only, with substantial `kde-kuit-format` explanatory text.
- **Integration role:** Communicates security trade-offs for legacy X11 compatibility on Wayland sessions.
- **Risks:** Multiple new strings untranslated (`See Allowed Applications…`, allowlist page title/text, per-app denial tooltip), which are high-importance security UX labels.
- **Study notes:** Security-sensitive localization file; untranslated warning/control labels are higher impact than cosmetic misses.

### `sources/desktop/kwin/po/sv/kcm_virtualkeyboard.po`
- **Purpose:** Swedish localization for virtual keyboard KCM and visibility policy selector.
- **Important symbols/config:** Backend option `None`/“Do not use any virtual keyboard” and QML policy options (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`).
- **Dependencies:** `kcmvirtualkeyboard.cpp` and `ui/main.qml`.
- **Integration role:** Localizes input-method behavior settings for touch/tablet/mouse contexts.
- **Risks:** File appears stale (`PO-Revision-Date 2021`) relative to POT 2026; several new active strings are untranslated and one fuzzy context rename.
- **Study notes:** Likely needs full refresh pass due to age gap and new policy options.

### `sources/desktop/kwin/po/sv/kcmkwincommon.po`
- **Purpose:** Shared Swedish localization for common KWin KCM components (effect categories, scripted config errors).
- **Important symbols/config:** Category labels in `effectsmodel.cpp` and package/metadata error messages in `genericscriptedconfig.cpp`.
- **Dependencies:** Reused by multiple KCM modules that consume shared models/config loaders.
- **Integration role:** Centralized vocabulary for effect categories and generic script package error handling.
- **Risks:** One active untranslated error string (`"Error loading widget from %1: %2"`), which can degrade troubleshooting clarity.
- **Study notes:** Small but cross-cutting; changes here propagate widely.

### `sources/desktop/kwin/po/sv/kcmkwinscreenedges.po`
- **Purpose:** Swedish localization for Active Screen Edges/Corners and touch-edge gesture actions.
- **Important symbols/config:** Action enumerations (`No Action`, `Overview`, `Grid`, switcher toggles), edge activation delays/barriers, and multi-screen crossing behavior.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Localizes mapping between edge gestures and window-management actions.
- **Risks:** Some updated terminology (“mouse pointer” vs older “cursor”) includes fuzzy entries; partial inconsistency could remain across UI.
- **Study notes:** Good file for studying how a single KCM spans mouse edges and touch swipes with shared action catalogs.

### `sources/desktop/kwin/po/sv/kcmkwm.po`
- **Purpose:** Swedish localization for general KWin window behavior settings (focus, titlebar/window actions, movement/snapping, advanced policies, PiP).
- **Important symbols/config:** Large action matrices across `actions.ui`/`mouse.ui`; focus policy semantics in `windows.cpp`; placement/snap/focus-stealing options in `advanced.ui`, `focus.ui`, `moving.ui`, `pip.ui`.
- **Dependencies:** Mix of `.ui` forms and explanatory C++ descriptions; heavy reliance on stable option vocabulary.
- **Integration role:** Core localization for a high-traffic KCM controlling foundational window-manager behavior.
- **Risks:** High complexity and many similar strings increase risk of inconsistent terminology; historical obsolete blocks indicate significant long-term option churn.
- **Study notes:** Best candidate for terminology consistency auditing (e.g., activate/raise/lower/focus wording) across multiple tabs.

