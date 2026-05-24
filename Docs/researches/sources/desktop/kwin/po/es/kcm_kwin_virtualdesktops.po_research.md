# Research: sources/desktop/kwin/po/es/kcm_kwin_virtualdesktops.po

Source group: `group-010996-42f83f03db24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/es/kcm_animations.po`
- **Purpose:** Spanish localization for the KWin Animations KCM UI (global animation speed and per-effect animation selectors).
- **Important symbols/configuration:** Strings for `Global animation speed`, `Slow/Instant`, desktop animation categories, per-action selectors (`Window open/close`, `maximize`, `virtual desktop switching`), and `Configure…` tooltips.
- **Dependencies:** Bound to QML UI files (`ui/main.qml`, `ui/AnimationComboBox.qml`) and KDE i18n/kde-kuit formatting.
- **Integration role:** Drives localized labels/tooltips for animation controls in System Settings; affects user comprehension of behavior differences (especially GTK caveat).
- **Risks:** Terminology consistency risk (`Instant` vs translated form), and semantic precision risk in the GTK limitation tooltip.
- **Study notes:** Cross-check with related animation/effects PO files so naming for the same effects stays identical across KCMs.

## `sources/desktop/kwin/po/es/kcm_kwin_effects.po`
- **Purpose:** Spanish localization for KWin desktop effects module.
- **Important symbols/configuration:** Effect metadata labels (`Author`, `License`), `Configure…`, store action `Get New…`, filter controls, and unsupported-effects exclusion.
- **Dependencies:** QML components `ui/Effect.qml` and `ui/main.qml`; KDE “Get New” integration semantics.
- **Integration role:** Supports discoverability/configuration of effects and add-on acquisition flow.
- **Risks:** Ambiguity risk in “unsupported effects” wording if backend capability checks change.
- **Study notes:** Keep “Get New…” phrasing aligned with other KCMs for UX consistency.

## `sources/desktop/kwin/po/es/kcm_kwin_scripts.po`
- **Purpose:** Spanish localization for KWin Scripts management/import UI.
- **Important symbols/configuration:** Import dialog strings (`Import KWin Script`, `*.kwinscript`), success/error reporting, install/get-new/delete actions.
- **Dependencies:** C++ backend (`module.cpp`) plus QML front-end (`ui/main.qml`).
- **Integration role:** Localized lifecycle for script packages (install/import/remove) in KWin scripting subsystem.
- **Risks:** Error placeholder clarity (`%1`) is critical; mistranslation can hide actionable failure details.
- **Study notes:** Verify consistency between “script/guion” terminology and packaging docs.

## `sources/desktop/kwin/po/es/kcm_kwin_virtualdesktops.po`
- **Purpose:** Spanish localization for virtual desktops configuration.
- **Important symbols/configuration:** Desktop naming (`Desktop %1`), compositor save/query errors, grid rows, add/rename/remove, wrap navigation, per-screen switching, switch animation/OSD/layout indicators.
- **Dependencies:** `desktopsmodel.cpp` status/error paths and `ui/main.qml` controls.
- **Integration role:** User-facing editor for desktop topology and behavior in the workspace model.
- **Risks:** Concurrency warning string (“changed outside this app”) is critical for preventing accidental overwrite confusion.
- **Study notes:** Compare strings with overview/tabbox modules to keep desktop naming and switching terms unified.

## `sources/desktop/kwin/po/es/kcm_kwindecoration.po`
- **Purpose:** Spanish localization for window decoration/theme and titlebar button configuration.
- **Important symbols/configuration:** Button catalog (`Minimize`, `Keep above`, `Hide from screenshots...`), border size labels, titlebar behavior toggles, and CLI tool messaging in `kwin-applywindowdecoration.cpp`.
- **Dependencies:** QML UI, declarative button model, C++ KCM backend, and command-line apply utility.
- **Integration role:** Bridges theme selection, titlebar button layout, and scripted/theme application feedback.
- **Risks:** One notable semantic mismatch: success string says “pointer theme” while file context is window decoration; this may reflect upstream source inconsistency and should be monitored.
- **Study notes:** Validate that new privacy-related button wording remains identical to rules/menu strings in core `kwin.po`.

## `sources/desktop/kwin/po/es/kcm_kwinrules.po`
- **Purpose:** Spanish localization for per-window/per-application rules editor (matching + enforcement policies).
- **Important symbols/configuration:** Match modes (`Exact`, `Substring`, `Regex`), rule policies (`Apply initially`, `Force`, `Remember`, etc.), large property taxonomy (size/position, arrangement/access, appearance/fixes), import/export UI, and explanatory tooltips.
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, QML editor widgets.
- **Integration role:** Central UX layer for deterministic window behavior overrides and policy automation.
- **Risks:** High semantic-density tooltips; translation inaccuracies can cause misconfiguration with strong side effects (focus behavior, geometry, global shortcuts).
- **Study notes:** This file is a key reference for understanding KWin rule semantics; pair with `rulesettings.kcfg` entries in `kwin.po` for full model mapping.

## `sources/desktop/kwin/po/es/kcm_kwintabbox.po`
- **Purpose:** Spanish localization for task/window switcher (Alt+Tab) configuration.
- **Important symbols/configuration:** Switching mode (`Recently used` vs `Stacking order`), filtering dimensions (desktop/activity/screen/minimization), shortcut labels, visual options (highlight, effect, delay, target screen), and alternate profile (`Main`/`Alternative`).
- **Dependencies:** `main.ui`, `main.cpp`, `layoutpreview.cpp`, and shortcut settings backend.
- **Integration role:** Defines localized controls for navigation policy and visualization of task switching.
- **Risks:** Translation of directional/shortcut labels must remain unambiguous to avoid shortcut misinterpretation.
- **Study notes:** Cross-reference with `tabbox` action strings in `kwin.po` to ensure exact command-name consistency.

## `sources/desktop/kwin/po/es/kcm_kwinxwayland.po`
- **Purpose:** Spanish localization for Legacy X11 app support/security tuning under XWayland.
- **Important symbols/configuration:** Keystroke listening levels (`Prohibited` → `Always allowed`), mouse button listening, pointer/keyboard control permissions, allowlist management, and risk warnings.
- **Dependencies:** QML UI with security-oriented explanatory texts and permission list management.
- **Integration role:** User-facing security-compatibility policy surface for legacy app input capture/control.
- **Risks:** Security messaging precision is critical; weak wording could cause unsafe choices.
- **Study notes:** Treat as policy UI tied to threat model; compare with EIS permission prompts in `kwin.po` for conceptual alignment.

## `sources/desktop/kwin/po/es/kcm_virtualkeyboard.po`
- **Purpose:** Spanish localization for virtual keyboard provider and activation conditions.
- **Important symbols/configuration:** Provider `None`, disable description, and trigger policy options (`Never`, touch/tablet, touch/tablet/mouse).
- **Dependencies:** `kcmvirtualkeyboard.cpp` and `ui/main.qml`.
- **Integration role:** Minimal but important input-method behavior configuration under Wayland/KWin session.
- **Risks:** Policy labels are compact; mistranslation can alter expected activation behavior.
- **Study notes:** Track interaction with session input-method startup options exposed in `main_wayland.cpp` strings (`kwin.po`).

## `sources/desktop/kwin/po/es/kcmkwincommon.po`
- **Purpose:** Shared Spanish localization for common KWin KCM components and effect metadata/config loader errors.
- **Important symbols/configuration:** Desktop effect category names, development team attribution, and scripted-config load/metadata errors.
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Reused vocabulary/error surface across multiple KWin settings modules.
- **Risks:** Shared terminology drift would propagate inconsistencies to many UIs.
- **Study notes:** Use as canonical category glossary for effects-related translation checks.

## `sources/desktop/kwin/po/es/kcmkwinscreenedges.po`
- **Purpose:** Spanish localization for screen edge and touch edge action configuration.
- **Important symbols/configuration:** Edge actions (`Peek at Desktop`, `Overview`, `Grid`, switcher toggles), edge/corner trigger behavior, delays/cooldowns, desktop switching edge mode, and multi-screen barriers.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Maps physical pointer/touch gestures at boundaries to workspace actions.
- **Risks:** Edge/corner barrier descriptions are operationally important in multi-monitor setups; ambiguity can degrade usability.
- **Study notes:** Compare action labels with corresponding effect/action names in `kwin.po` for one-to-one wording.

## `sources/desktop/kwin/po/es/kcmkwm.po`
- **Purpose:** Spanish localization for classic KWin window behavior module (focus, mouse/titlebar actions, movement/snap, advanced placement, PiP behavior).
- **Important symbols/configuration:** Extensive click/wheel action matrices, modifier selection (`Meta`/`Alt`), focus policies and stealing prevention levels, snap-zone pixel configs, virtual desktop activation behavior.
- **Dependencies:** Multiple UI forms (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`), `main.cpp`, and explanatory `windows.cpp` text.
- **Integration role:** Core user policy layer for how windows activate, raise, move, snap, and react to input.
- **Risks:** Very high translation complexity; incorrect phrasing can invert behavior expectations (especially focus policies and raise/activate combinations).
- **Study notes:** Pair with runtime action names in `kwin.po` to map config options to actual command behavior.

## `sources/desktop/kwin/po/es/kwin.po`
- **Purpose:** Main Spanish catalog for KWin runtime, plugins, debugging tools, command actions, errors, and schemas.
- **Important symbols/configuration:**  
  - Backend/runtime: Wayland/X11 startup flags, output labels, XWayland crash notices.  
  - Color/graphics: ICC profile validation failures, OpenGL/PipeWire/screencast errors.  
  - Debug tooling: full input event taxonomy, device/button/key names, debug console tabs.  
  - UX/actions: window menu commands, move/resize/tiling/screen/desktop actions, kill dialogs.  
  - Effects/plugins: overview/grid/windowview/mouse/zoom/night light/translucency/etc.  
  - Rules schema: `rulebooksettingsbase.kcfg` and `rulesettings.kcfg` labels for persisted rule properties.
- **Dependencies:** Broad cross-module dependency on KWin core C++ sources, QML/Qt UI files, and plugin configs.
- **Integration role:** Primary l10n surface for end-user runtime interactions and operational diagnostics across KWin.
- **Risks:** Largest blast radius; inconsistencies here directly impact accessibility of debugging, security prompts, and window-management commands.
- **Study notes:** This file is the authoritative glossary for KWin concepts; use it to normalize terminology in all KCM-specific PO files.

