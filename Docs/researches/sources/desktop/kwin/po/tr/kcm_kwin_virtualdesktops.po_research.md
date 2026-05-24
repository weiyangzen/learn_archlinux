# Research: sources/desktop/kwin/po/tr/kcm_kwin_virtualdesktops.po

Source group: `group-011194-ed2dc1c66de4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/tr/kcm_animations.po`
- **Purpose:** Turkish localization for the KWin Animations KCM (global speed + per-effect animation selectors).
- **Important symbols/config:** `Global animation speed`, `Slow`, `Instant`, per-effect labels (open/close, maximize, minimize, fullscreen, desktop peek, virtual desktop switching), `Configure…`, `More effects settings`.
- **Dependencies:** Referenced UI files `ui/main.qml`, `ui/AnimationComboBox.qml`; uses KDE i18n contexts (`@label:listbox`, `@info:tooltip`, etc.) and KUIT markup (`<interface>`).
- **Integration role:** Supplies user-facing strings for animation policy controls in Plasma System Settings.
- **Risks/study notes:** GTK caveat text is critical UX guidance; markup and case consistency in translated inline `<interface>` terms must be preserved exactly.

### `sources/desktop/kwin/po/tr/kcm_kwin_effects.po`
- **Purpose:** Turkish strings for desktop effects browser/configuration KCM.
- **Important symbols/config:** `Get New…`, `Configure Filter`, `Exclude unsupported effects`, effect metadata tooltip (`Author`, `License`), `Configure…`.
- **Dependencies:** `ui/main.qml`, `ui/Effect.qml`; connected to effect metadata model and KNewStuff flow.
- **Integration role:** Localizes effect discovery/filter/configure UI.
- **Risks/study notes:** `PO-Revision-Date` (2024-03-01) is much older than `POT-Creation-Date` (2025-11-17), so new upstream strings may be missing or stale; several obsolete (`#~`) entries indicate ongoing UI churn.

### `sources/desktop/kwin/po/tr/kcm_kwin_scripts.po`
- **Purpose:** Localization for KWin script management (import/install/remove).
- **Important symbols/config:** Import file dialog (`*.kwinscript`), success/failure messages with `%1`, uninstall error text, `Install from File…`, `Get New…`, `Delete…`.
- **Dependencies:** Backend `module.cpp` and frontend `ui/main.qml`.
- **Integration role:** Bridges scripted extension lifecycle messaging between backend service results and KCM UI.
- **Risks/study notes:** Placeholder/newline formatting in error strings is operationally important; wrong formatting can hide root-cause errors.

### `sources/desktop/kwin/po/tr/kcm_kwin_virtualdesktops.po`
- **Purpose:** Turkish localization for virtual desktop count/layout/navigation settings.
- **Important symbols/config:** Row count, add/rename/remove desktop, wrap navigation, per-screen switching, animation/OSD toggles, external-change overwrite warning, compositor error messages.
- **Dependencies:** `desktopsmodel.cpp`, `ui/main.qml`.
- **Integration role:** User-facing layer for compositor-backed virtual desktop model and save/apply workflow.
- **Risks/study notes:** Error strings around compositor connection/save/request paths are key diagnostics; conflict warning text indicates potential concurrent state edits.

### `sources/desktop/kwin/po/tr/kcm_kwindecoration.po`
- **Purpose:** Localization for window decoration theme/border/titlebar button configuration plus CLI helper messaging.
- **Important symbols/config:** Titlebar button names (menu, minimize, maximize, close, keep above/below, hide from screenshots), border size labels, theme apply/list/resolve errors, `Configure Titlebar Buttons…`, `Get New…`.
- **Dependencies:** `declarative-plugin/buttonsmodel.cpp`, `kcm.cpp`, `kwin-applywindowdecoration.cpp`, QML UI files, `utils.cpp`.
- **Integration role:** Central i18n surface for decoration KCM and the apply helper tool.
- **Risks/study notes:** One string says “Successfully applied the pointer theme” in a window-decoration tool context; likely source-string inconsistency worth upstream audit.

### `sources/desktop/kwin/po/tr/kcm_kwinrules.po`
- **Purpose:** Localization for advanced per-window/per-app rule editor (matching + behavior enforcement).
- **Important symbols/config:** Match modes (`Exact`, `Substring`, `Regex`), policy modes (`Apply initially`, `Apply now`, `Remember`, `Do not affect`, `Force`, `Force temporarily`), large property taxonomy (size/position, arrangement/access, appearance/fixes), import/export `.kwinrule`.
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, multiple QML editors.
- **Integration role:** Exposes KWin rule engine semantics and guardrails to end users.
- **Risks/study notes:** Dense explanatory tooltips and KUIT markup are semantically critical; mistranslation can cause harmful rule scope (e.g., “Unimportant” class matching everything).

### `sources/desktop/kwin/po/tr/kcm_kwintabbox.po`
- **Purpose:** Localization for task/window switcher (Alt+Tab) behavior and visualization settings.
- **Important symbols/config:** Main/Alternative switchers, sorting modes, filters (desktop/activity/screen/minimization), shortcut labels, visual effect selection, delay and display screen options.
- **Dependencies:** `layoutpreview.cpp`, `main.cpp`, `main.ui`, `shortcutsettings.cpp`.
- **Integration role:** Provides all labels/tooltips for configuring navigation model and switcher presentation.
- **Risks/study notes:** Includes warning that focus policy can limit navigation; cross-module dependency with focus settings should be considered in UX testing.

### `sources/desktop/kwin/po/tr/kcm_kwinxwayland.po`
- **Purpose:** Localization for XWayland security/compatibility controls.
- **Important symbols/config:** Keystroke listening levels, mouse-button listening, pointer/keyboard control permissions, allowed-app list management, strong security warnings.
- **Dependencies:** `ui/main.qml`; tied to XWayland permission/control subsystem.
- **Integration role:** Communicates risk tradeoffs for legacy X11 behavior under Wayland.
- **Risks/study notes:** Security warning text is high-stakes; ambiguity here can cause unsafe user choices. Permission model explicitly notes unverifiable app identities.

### `sources/desktop/kwin/po/tr/kcm_virtualkeyboard.po`
- **Purpose:** Localization for virtual keyboard selection and auto-show behavior.
- **Important symbols/config:** Keyboard provider `None`, policy options `Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`.
- **Dependencies:** `kcmvirtualkeyboard.cpp`, `ui/main.qml`.
- **Integration role:** Minimal control surface for input-method behavior policy in KWin settings.
- **Risks/study notes:** Small file but behavior labels are policy-defining; mislabeling directly affects accessibility/usability on touch/tablet setups.

### `sources/desktop/kwin/po/tr/kcmkwincommon.po`
- **Purpose:** Shared/common localization for KWin KCM components (effect categories and scripted config errors).
- **Important symbols/config:** Effect category headers, team attribution, package metadata/`metadata.json`/missing-file errors, widget load error.
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Common string pool reused by multiple KWin settings modules.
- **Risks/study notes:** Backend error strings are diagnostic anchors; translation should preserve file/path placeholders (`%1`, `%2`) exactly.

### `sources/desktop/kwin/po/tr/kcmkwinscreenedges.po`
- **Purpose:** Localization for screen-edge and touch-edge triggers plus barrier behavior.
- **Important symbols/config:** Edge actions (peek desktop, lock, KRunner, Present Windows variants, Overview/Grid, window switching), activation/reactivation delays, desktop-switch-on-edge policy, corner/edge barriers and units.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** UI text for gesture/edge-trigger mapping and multi-screen pointer dynamics.
- **Risks/study notes:** Timing/barrier labels directly influence perceived responsiveness; translation clarity matters for multi-monitor ergonomics and accidental triggers.

### `sources/desktop/kwin/po/tr/kcmkwm.po`
- **Purpose:** Large localization set for general KWin window behavior KCM (focus, titlebar/mouse actions, movement snapping, advanced placement, PiP).
- **Important symbols/config:** Focus policies, focus stealing levels, click/hover raise policies, titlebar/frame mouse action matrices, modifier key choice (Meta/Alt), snap zones (`px`), placement strategies, virtual desktop activation behavior, PiP corner/margin.
- **Dependencies:** Multiple UI/forms (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`), plus `main.cpp`, `windows.cpp`.
- **Integration role:** Core localization layer for broad window-management policy configuration.
- **Risks/study notes:** Very high semantic density; long explanatory HTML/KUIT strings and policy distinctions are easy to mistranslate and can invert behavior expectations. Also note `POT` (2026-05-12) newer than `PO` revision (2025-08-02), suggesting potential untranslated drift.

