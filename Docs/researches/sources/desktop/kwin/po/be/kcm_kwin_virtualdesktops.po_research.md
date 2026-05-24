# Research: sources/desktop/kwin/po/be/kcm_kwin_virtualdesktops.po

Source group: `group-010954-b6c5047872be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/be/kcm_kwin_effects.po`
- **Purpose:** Belarusian localization for KWin Effects KCM UI (effect metadata, configure actions, filtering, “Get New…”).
- **Important symbols/config:** `ui/Effect.qml`, `ui/main.qml`; placeholders `%1/%2` in author/license block; `msgctxt` used for button/tooltip disambiguation.
- **Dependencies/integration:** Feeds translated strings into QML KCM; integrates with effect discovery/install flow (“Get New…”).
- **Risks:** Obsolete `#~` entries show UI churn; potential terminology drift if old hints/options reappear.
- **Study notes:** Verify placeholder ordering and newline preservation in `"Author: %1\nLicense: %2"`.

### `sources/desktop/kwin/po/be/kcm_kwin_scripts.po`
- **Purpose:** Localization for KWin Scripts KCM (import/install/uninstall scripts, list actions).
- **Important symbols/config:** `module.cpp` import flow, error/success messages, `*.kwinscript` filter, UI actions in `ui/main.qml`.
- **Dependencies/integration:** Tied to script install service and file dialog filtering.
- **Risks:** One `#, fuzzy` entry on file filter; mismatch risk between expected filter text and translated string.
- **Study notes:** Check `%1` placeholders in install/uninstall messages and keep script-extension wording exact.

### `sources/desktop/kwin/po/be/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for Virtual Desktops KCM (layout, naming, switching behavior, compositor save/load errors).
- **Important symbols/config:** `desktopsmodel.cpp` error/status messages; pluralized `Desktop %1`; options like wrap-around, per-screen switching, animations, OSD.
- **Dependencies/integration:** Directly reflects compositor interaction and QML settings UI.
- **Risks:** Untranslated/empty `msgstr` present (e.g., “Cancel rename”, “Switch desktops independently for each screen”); several `fuzzy` flags.
- **Study notes:** Belarusian plural forms are configured; validate plural coverage for desktop labels and dynamic `%1` rows.

### `sources/desktop/kwin/po/be/kcm_kwindecoration.po`
- **Purpose:** Localization for Window Decoration KCM and helper CLI messages.
- **Important symbols/config:** Button role names in `declarative-plugin/buttonsmodel.cpp`; border-size labels in `utils.cpp`; theme-apply CLI text in `kwin-applywindowdecoration.cpp`; titlebar config UI.
- **Dependencies/integration:** Used by QML KCM, decoration theme manager, and command-line apply tool.
- **Risks:** Multiple `fuzzy`/empty strings (notably screenshot-hiding button texts). One source string says “pointer theme” in this module context, worth upstream sanity check.
- **Study notes:** Ensure consistency for “window menu” naming and long warning/help text clarity.

### `sources/desktop/kwin/po/be/kcm_kwinrules.po`
- **Purpose:** Localization for KWin Window Rules editor (matching criteria, rule actions, import/export).
- **Important symbols/config:** `rulesmodel.cpp` property taxonomy; `optionsmodel.cpp` rule-application modes (`Apply initially`, `Force`, `Remember`, etc.); file format `*.kwinrule`; extensive KUIT tooltips.
- **Dependencies/integration:** Core text layer for rule authoring UI and rule serialization workflows.
- **Risks:** Some new fields are fuzzy/untranslated (e.g., “Window tag”, “Has parent window”, screenshot-hiding rule). High complexity increases semantic mistranslation risk.
- **Study notes:** Prioritize correctness of nuanced behavior descriptions (focus stealing/protection, geometry overrides), since these strings are effectively user guidance.

### `sources/desktop/kwin/po/be/kcm_kwintabbox.po`
- **Purpose:** Localization for task/window switcher (Alt+Tab) settings and preview tooling.
- **Important symbols/config:** `layoutpreview.cpp` CLI args and mock app names; `main.ui` filtering/sorting/shortcuts/visualization options; `shortcutsettings.cpp` action names.
- **Dependencies/integration:** Connects KCM UI, shortcut registration labels, and QML layout preview path handling.
- **Risks:** Many untranslated empty strings in newly added preview/visualization options; one fuzzy “Peek at Desktop”.
- **Study notes:** Review newer UX terms (“Peek at Desktop”, delay/show-screen controls) for consistent vocabulary with other KWin modules.

### `sources/desktop/kwin/po/be/kcm_kwinxwayland.po`
- **Purpose:** Localization for XWayland compatibility/security settings (keystroke listening, mouse buttons, pointer/keyboard control).
- **Important symbols/config:** Radio groups for security levels; allowed-apps management dialog text; strong warning copy.
- **Dependencies/integration:** Security-sensitive KCM for legacy X11 behavior under Wayland.
- **Risks:** Large number of untranslated empty strings, including critical warnings and permission semantics; high user-safety impact if unclear.
- **Study notes:** This file should be prioritized for completion/review due to security decision text.

### `sources/desktop/kwin/po/be/kcm_virtualkeyboard.po`
- **Purpose:** Localization for virtual keyboard selection and show-policy behavior.
- **Important symbols/config:** `kcmvirtualkeyboard.cpp` provider “None”; `ui/main.qml` selector and trigger-mode options.
- **Dependencies/integration:** KCM used by input-method/virtual keyboard stack selection.
- **Risks:** New visibility policy options are untranslated; one fuzzy selector label.
- **Study notes:** Ensure policy distinctions (“Never” vs touch/tablet/mouse triggers) are explicit and concise.

### `sources/desktop/kwin/po/be/kcmkwincommon.po`
- **Purpose:** Shared localization for common KWin KCM components (effect categories, scripted config errors).
- **Important symbols/config:** `effectsmodel.cpp` category headers; `genericscriptedconfig.cpp` metadata/file validation errors.
- **Dependencies/integration:** Reused across multiple KWin KCMs; foundational for consistent labels/error handling.
- **Risks:** At least one untranslated error (`Error loading widget from %1: %2`), which may surface raw English in shared paths.
- **Study notes:** Keep category naming aligned with module-specific files to avoid cross-KCM wording drift.

### `sources/desktop/kwin/po/be/kcmkwinscreenedges.po`
- **Purpose:** Localization for screen-edge and touch-edge trigger actions, edge barriers, delays, and desktop switching behavior.
- **Important symbols/config:** Action list in `main.cpp`/`touch.cpp`; configuration widgets in `main.ui` and `touch.ui`; delay/barrier units (`ms`, `px`).
- **Dependencies/integration:** Bridges edge gesture/corner trigger engine with KCM UI.
- **Risks:** Several fuzzy entries around “cursor”→“pointer” terminology; consistency matters across input-related modules.
- **Study notes:** Validate translated action names against other KWin modules (Overview, Grid, Present Windows) for uniform UX language.

### `sources/desktop/kwin/po/be/kcmkwm.po`
- **Purpose:** Localization for core KWin window behavior KCM (focus, mouse/titlebar actions, movement/snap, advanced placement, PiP options).
- **Important symbols/config:** Extensive `kcfg_*` option labels across `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; explanatory text in `windows.cpp`.
- **Dependencies/integration:** Central configuration surface for window manager behavior; interacts with focus policy, snapping, desktop behavior, and window controls.
- **Risks:** Very large surface area; some fuzzy/new untranslated strings (including Picture-in-picture labels). A few wording/typo quality issues may reduce clarity.
- **Study notes:** Because this file encodes policy semantics, review should focus on precision of action verbs (activate/raise/lower/focus) and consistency with `kcm_kwinrules.po` terminology.

