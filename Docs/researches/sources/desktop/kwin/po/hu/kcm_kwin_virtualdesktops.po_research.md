# Research: sources/desktop/kwin/po/hu/kcm_kwin_virtualdesktops.po

Source group: `group-011033-d8dcdb08706b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/hu/kcm_animations.po`
- **Purpose:** Hungarian localization for the KWin Animations KCM (global animation speed and per-effect animation choices).
- **Important symbols/config:** `ui/main.qml` labels/tooltips for speed (`Slow`, `Instant`) and effect groups; `ui/AnimationComboBox.qml` includes `None`.
- **Dependencies:** KWin KCM QML UI, KDE i18n (`kde-format`, `kde-kuit-format`), effect metadata names passed as `%1`.
- **Integration role:** Provides runtime UI text for Plasma System Settings -> window/desktop animation controls.
- **Risks:** Low; no obvious untranslated current entries in shown snippet.
- **Study notes:** Includes GTK compatibility warning text, so this PO documents cross-toolkit behavior expectations.

### `sources/desktop/kwin/po/hu/kcm_kwin_effects.po`
- **Purpose:** Localization for the Desktop Effects KCM list/filter/configure UI.
- **Important symbols/config:** `Get New…`, `Configure Filter`, `Exclude unsupported effects`, per-effect author/license tooltip in `ui/Effect.qml`.
- **Dependencies:** KNewStuff flow (`Get New…`), QML effect list, effect metadata (`Author`, `License`).
- **Integration role:** Text layer for browsing/enabling/configuring effect plugins.
- **Risks:** Medium-low; many historical obsolete strings indicate UI evolution and potential translator drift.
- **Study notes:** Active strings are short; most complexity is now in removed `#~` legacy entries.

### `sources/desktop/kwin/po/hu/kcm_kwin_scripts.po`
- **Purpose:** Localization for KWin Scripts KCM, including import/install/delete flows.
- **Important symbols/config:** `module.cpp` import filter `*.kwinscript`, success/failure messages with `%1`, `Install from File…`, `Get New…`, `Delete…`.
- **Dependencies:** Backend script install/uninstall service (error strings surfaced directly), QML front-end actions.
- **Integration role:** User-facing messaging for script package lifecycle operations.
- **Risks:** Low; active messages are mostly translated and parameterized correctly.
- **Study notes:** Error text is backend-driven and can expose service-level failures verbatim.

### `sources/desktop/kwin/po/hu/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for Virtual Desktops KCM (layout, naming, switching behavior, OSD/animation).
- **Important symbols/config:** `desktopsmodel.cpp` compositor error strings; `ui/main.qml` rows, add/rename/remove, wrap navigation, per-screen switching, OSD/animation toggles.
- **Dependencies:** KWin compositor/DBus-facing desktop model; QML controls for desktop grid/state.
- **Integration role:** Communicates both configuration and runtime conflict/error states (external changes warning).
- **Risks:** Medium-high; visible unfinished translation state (`#, fuzzy`, empty `msgstr` for “Cancel rename”, “Switch desktops independently for each screen”).
- **Study notes:** Contains concurrency/conflict warning (“changed outside this settings application”), important for settings overwrite semantics.

### `sources/desktop/kwin/po/hu/kcm_kwindecoration.po`
- **Purpose:** Localization for Window Decoration KCM and CLI helper (`kwin-applywindowdecoration`).
- **Important symbols/config:** Titlebar button names from `buttonsmodel.cpp`, border size labels (`utils.cpp`), theme apply/list/error messages, titlebar button configuration UI.
- **Dependencies:** Decoration themes (Aurorae), declarative plugin models, CLI utility for applying theme, QML config pages.
- **Integration role:** Bridges theme management, titlebar button composition, and command-line session theme switching.
- **Risks:** Medium; some new security/privacy button strings are untranslated, plus fuzzy string around “pointer theme” wording suggests possible upstream copy mismatch or translation lag.
- **Study notes:** File mixes KCM UI and standalone tool messages; useful for tracing both GUI and CLI user paths.

### `sources/desktop/kwin/po/hu/kcm_kwinrules.po`
- **Purpose:** Localization for advanced per-window rule editor (matching, property overrides, import/export).
- **Important symbols/config:** `optionsmodel.cpp` rule modes (`Apply initially`, `Remember`, `Force`, etc.); `rulesmodel.cpp` extensive property taxonomy and tooltips; `RulesEditor.qml` property/value editing flows.
- **Dependencies:** KWin rules engine, model/view bindings in QML, window property detection helper.
- **Integration role:** Core user-facing layer for deterministic window behavior customization across matching criteria and effect scopes.
- **Risks:** High; multiple fuzzy/untranslated active entries (e.g., noun `Match`, `Has parent window`, `Hide from screenshots...`) and some awkward translated guidance text can affect clarity in a high-complexity UI.
- **Study notes:** Richest semantic file in this group; good source for understanding KWin’s rule model and override precedence.

### `sources/desktop/kwin/po/hu/kcm_kwintabbox.po`
- **Purpose:** Localization for task/window switcher (Alt+Tab) settings and layout preview tooling.
- **Important symbols/config:** `layoutpreview.cpp` preview CLI args/options; `main.ui` filtering/sorting/scope controls; visualization options and delay/screen-target settings; shortcut action names in `shortcutsettings.cpp`.
- **Dependencies:** Tabbox switcher QML layouts/effects, global shortcut system, desktop effect availability.
- **Integration role:** Controls switcher behavior, candidate window set, and rendering strategy.
- **Risks:** Medium-high; several new active strings remain untranslated or fuzzy (delay/show-screen/tooltips and screen options).
- **Study notes:** Includes both user KCM and developer-facing preview command semantics in one PO.

### `sources/desktop/kwin/po/hu/kcm_kwinxwayland.po`
- **Purpose:** Localization for XWayland security/compatibility policy UI.
- **Important symbols/config:** Radio groups for keystroke listening tiers, mouse button listening, pointer/keyboard control permissions, allowed-apps management page.
- **Dependencies:** XWayland permission/control policy framework, app allowlist UI and identity assumptions.
- **Integration role:** Exposes critical trust boundary settings between Wayland session security and legacy X11 compatibility.
- **Risks:** High; many current strings are untranslated/fuzzy, including security warnings, which can reduce user comprehension of high-impact choices.
- **Study notes:** Text is policy-heavy and risk-communication-heavy; translation quality here directly impacts safe configuration decisions.

### `sources/desktop/kwin/po/hu/kcm_virtualkeyboard.po`
- **Purpose:** Localization for virtual keyboard KCM selection and show-policy behavior.
- **Important symbols/config:** Backend option `None`; UI selector “Show Virtual Keyboard” and mode options (`Never`, touch/tablet/mouse combinations).
- **Dependencies:** Virtual keyboard provider discovery and KWin input-mode policy.
- **Integration role:** Governs when on-screen keyboard appears and which provider is used.
- **Risks:** Medium-high; very old PO revision date vs newer POT, with multiple new strings untranslated/fuzzy.
- **Study notes:** Good indicator of translation lag in newer Wayland/input UX settings.

### `sources/desktop/kwin/po/hu/kcmkwincommon.po`
- **Purpose:** Shared localization for common KWin KCM components (effect categories, scripted config loader errors).
- **Important symbols/config:** Effect category headers (`Accessibility`, `Appearance`, etc.); `genericscriptedconfig.cpp` metadata/path/widget load errors.
- **Dependencies:** Shared effects model and generic scripted config loader used by multiple KCMs.
- **Integration role:** Provides cross-module terminology consistency and shared error messages.
- **Risks:** Medium; at least one active error string (`Error loading widget from %1: %2`) untranslated.
- **Study notes:** Small file but high reuse value; inconsistencies here propagate across multiple KCMs.

### `sources/desktop/kwin/po/hu/kcmkwinscreenedges.po`
- **Purpose:** Localization for screen edge/corner and touch-edge actions KCM.
- **Important symbols/config:** Action enum labels in `main.cpp`/`touch.cpp`; timing/barrier controls in `main.ui`; touch swipe trigger description in `touch.ui`.
- **Dependencies:** Edge-action dispatcher, overview/grid/window-switch integrations, multi-screen pointer barrier logic.
- **Integration role:** User controls for hot corners, edge gestures, and edge-crossing ergonomics.
- **Risks:** Medium; active fuzzy entries around “pointer” wording and some tooltip text may need polish for consistency.
- **Study notes:** File captures both mouse-edge and touch-edge modalities, useful for comparing input-path parity.

### `sources/desktop/kwin/po/hu/kcmkwm.po`
- **Purpose:** Large localization file for general window behavior KCM (focus, titlebar/window actions, movement/snap, advanced, PiP).
- **Important symbols/config:** `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; action enums (activate/raise/lower/move/resize/menu), focus policies, snap zones, placement policies.
- **Dependencies:** Core KWin window management policy engine, input handling, virtual desktop behavior, PiP placement settings.
- **Integration role:** Central policy surface for day-to-day WM behavior; touches many subsystems and user workflows.
- **Risks:** Medium; mostly translated, but breadth and complexity make terminology consistency critical, and new PiP strings appear still untranslated.
- **Study notes:** Best single PO in this set for understanding KWin’s behavioral model and user-configurable policy matrix.

