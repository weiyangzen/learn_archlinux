# Research: sources/desktop/kwin/src/kcms/options/kwinoptions_kdeglobals_settings.kcfgc

Source group: `group-011269-6be9b8a21655`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/kcms/options/AUTHORS`
- **Purpose:** Historical attribution for the KWin options KCM and early kcontrol conversion.
- **Important symbols/config:** No runtime symbols; includes legacy maintainer emails and bug-report pointer (`bugs.kde.org`).
- **Dependencies/integration:** Documentation-only; not part of build/runtime.
- **Risks/study notes:** Contact info is archival and likely stale; treat as provenance, not support channel list.

### `sources/desktop/kwin/src/kcms/options/CMakeLists.txt`
- **Purpose:** Build definition for the `kcm_kwinoptions` plugin.
- **Important symbols/config:** `TRANSLATION_DOMAIN="kcmkwm"`, source lists, `ki18n_wrap_ui`, `kconfig_add_kcfg_files`, `qt_add_dbus_interface`, `kcoreaddons_add_plugin`, `kcmutils_generate_module_data`.
- **Dependencies:** Qt DBus, `KF6::KCMUtils`, `KF6::I18n`, `KF6::WindowSystem`, `kwin`, KConfig/KCM codegen outputs.
- **Integration role:** Wires UI `.ui` + `.kcfg` schema into generated settings classes and installs module under System Settings qwidgets namespace.
- **Risks/study notes:** Build depends on generated headers/classes staying in sync with `.ui` object names and `.kcfg` entries.

### `sources/desktop/kwin/src/kcms/options/ChangeLog`
- **Purpose:** Legacy pre-git change history (1998–1999 era).
- **Important symbols/config:** Mentions historical modules/options (titlebar, focus, decoration lists, CtrlTab, AltTab mode, etc.).
- **Dependencies/integration:** None at runtime.
- **Risks/study notes:** Useful only for historical intent; many referenced files/options likely evolved or moved.

### `sources/desktop/kwin/src/kcms/options/Messages.sh`
- **Purpose:** Translation extraction helper script.
- **Important symbols/config:** Runs `$EXTRACTRC` over `*.ui`, then `$XGETTEXT *.cpp` into `$podir/kcmkwm.pot`.
- **Dependencies:** KDE i18n tooling environment variables and gettext toolchain.
- **Integration role:** Feeds l10n pipeline for UI strings and C++ i18n calls.
- **Risks/study notes:** Assumes execution from module directory and expected env vars set by build/l10n tooling.

### `sources/desktop/kwin/src/kcms/options/actions.ui`
- **Purpose:** Form for inactive inner-window actions plus modifier+mouse actions on inner/titlebar/frame.
- **Important symbols/config:** `kcfg_CommandWindow{1,2,3,Wheel}`, `kcfg_CommandAllKey`, `kcfg_CommandAll{1,2,3,Wheel}`.
- **Dependencies:** Qt Designer widget bindings; KConfigXT naming convention (`kcfg_*`) maps to generated settings.
- **Integration role:** Used by `KWindowActionsConfig` (`mouse.cpp`) as one KCM tab.
- **Risks/study notes:** Combo item order must match enum choice order in `.kcfg` to avoid wrong value mapping.

### `sources/desktop/kwin/src/kcms/options/advanced.ui`
- **Purpose:** Form for placement policy, app position-remembering, and virtual desktop activation behavior.
- **Important symbols/config:** `kcfg_Placement`, `kcfg_AllowKDEAppsToRememberWindowPositions`, `kcfg_ActivationDesktopPolicy`.
- **Dependencies:** Bound to both `kwinrc` settings and `kdeglobals` setting class.
- **Integration role:** Used by `KAdvancedConfig`; platform logic in C++ controls visibility of KDE globals option on X11 only.
- **Risks/study notes:** UI presents “Do nothing” for activation behavior while schema appears to define only two enum choices; verify binding behavior for third entry.

### `sources/desktop/kwin/src/kcms/options/focus.ui`
- **Purpose:** Form for focus policy, delays, focus stealing prevention, raise behavior, and multiscreen focus.
- **Important symbols/config:** `windowFocusPolicy` (manual mapping), `kcfg_DelayFocusInterval`, `kcfg_FocusStealingPreventionLevel`, `kcfg_ClickRaise`, `kcfg_AutoRaise`, `kcfg_AutoRaiseInterval`, `kcfg_SeparateScreenFocus`.
- **Dependencies:** Qt signals defined in `.ui` (e.g., toggle `AutoRaise` enabling/disabling other widgets); C++ supplements logic.
- **Integration role:** Used by `KFocusConfig` with custom load/save mapping for extra policy variants.
- **Risks/study notes:** `windowFocusPolicy` is not direct `kcfg_*`; it relies on manual translation to two backend fields (`FocusPolicy`, `NextFocusPrefersMouse`), so regressions can happen if index order changes.

### `sources/desktop/kwin/src/kcms/options/kcm_kwinoptions.json`
- **Purpose:** KPlugin metadata for System Settings discovery, naming, categorization, and search keywords.
- **Important symbols/config:** `KPlugin` block, translated `Name`/`Description`, `X-DocPath`, extensive localized keywords, `X-KDE-OnlyShowOnQtPlatforms: ["wayland"]`.
- **Dependencies:** KDE plugin loader and System Settings indexing.
- **Integration role:** Controls module visibility, icon, docs link, and searchability.
- **Risks/study notes:** Wayland-only visibility is explicit here; verify intended behavior versus X11-specific options still present in UI (hidden conditionally in code).

### `sources/desktop/kwin/src/kcms/options/kwinoptions_kdeglobals_settings.kcfg`
- **Purpose:** KConfigXT schema for one `kdeglobals`-backed option.
- **Important symbols/config:** Group `General`, entry `AllowKDEAppsToRememberWindowPositions` default `true`.
- **Dependencies:** KConfigXT code generation via corresponding `.kcfgc`.
- **Integration role:** Used by `KAdvancedConfig` in addition to `kwinrc` settings.
- **Risks/study notes:** Cross-file semantics matter: this key is consumed outside KWin (noted in code comment as kxmlgui behavior).

### `sources/desktop/kwin/src/kcms/options/kwinoptions_kdeglobals_settings.kcfgc`
- **Purpose:** Codegen config for `KWinOptionsKDEGlobalsSettings`.
- **Important symbols/config:** `ClassName`, `Mutators=true`, `DefaultValueGetters=true`, `ParentInConstructor=true`.
- **Dependencies:** `options.h` include and KConfigXT generator.
- **Integration role:** Produces class used in `main.cpp` / `windows.cpp`.
- **Risks/study notes:** Generated API shape (mutators/default getters) is assumed by module code.

### `sources/desktop/kwin/src/kcms/options/kwinoptions_settings.kcfg`
- **Purpose:** Main KConfigXT schema for `kwinrc` window behavior/actions.
- **Important symbols/config:** Groups `Windows` and `MouseBindings`; defines focus, snapping, placement, titlebar/mouse commands, PiP options.
- **Dependencies:** Bound to UI via `kcfg_*` names and manual mappings in C++.
- **Integration role:** Canonical source for generated `KWinOptionsSettings`.
- **Risks/study notes:** Several enum identifiers contain apparent typos (`MaxmizeRestore`, `IncreaseOpactiy`) that become ABI/config tokens; changing them requires migration care.

### `sources/desktop/kwin/src/kcms/options/kwinoptions_settings.kcfgc`
- **Purpose:** Codegen config for `KWinOptionsSettings`.
- **Important symbols/config:** Same generation flags as kdeglobals variant; includes `options.h`.
- **Dependencies:** KConfigXT generator and schema file.
- **Integration role:** Produces central settings class shared across all submodules/tabs.
- **Risks/study notes:** Any schema change impacts generated enum names used directly in C++ logic.

### `sources/desktop/kwin/src/kcms/options/main.cpp`
- **Purpose:** Top-level KCM plugin implementation and tab composition.
- **Important symbols/config:** `K_PLUGIN_CLASS_WITH_JSON(KWinOptions, "kcm_kwinoptions.json")`, submodule instances (`KFocusConfig`, `KTitleBarActionsConfig`, etc.), DBus reload signal `org.kde.KWin.reloadConfig`.
- **Dependencies:** Qt Widgets, Qt DBus, KF6 KCModule framework, generated settings classes, sub-config classes in `mouse.*`/`windows.*`.
- **Integration role:** Orchestrates load/save/defaults, aggregates `needsSave`/default states, conditionally adds PiP tab via `KWIN_WAYLAND_SUPPORT_XX_PIP_V1`.
- **Risks/study notes:** Save order and unmanaged state aggregation are hand-coded; conditional PiP tab means behavior differs by env var, not purely by platform metadata.

### `sources/desktop/kwin/src/kcms/options/main.h`
- **Purpose:** Declarations for `KWinOptions` and `KActionsOptions` KCModule classes.
- **Important symbols/config:** Tab/submodule pointers, `updateUnmanagedState()` slot, overrides for `load/save/defaults`.
- **Dependencies:** KCModule, QTabWidget, forward declarations of all sub-config/settings classes.
- **Integration role:** Defines ownership graph used in `main.cpp`.
- **Risks/study notes:** Raw pointers rely on Qt parent ownership; safe if parenting remains consistent.

### `sources/desktop/kwin/src/kcms/options/mouse.cpp`
- **Purpose:** Lightweight wrappers binding mouse/titlebar action UIs to settings.
- **Important symbols/config:** `KWinMouseConfigForm`, `KWinActionsConfigForm`, `KTitleBarActionsConfig::initialize`, `KWindowActionsConfig::initialize`, `addConfig`.
- **Dependencies:** Generated UI headers and `KWinOptionsSettings`.
- **Integration role:** Provides two tabs in main KCM: titlebar actions and inner/frame actions.
- **Risks/study notes:** `setupUi(parent)` is used instead of `setupUi(this)`; works because parent passed as `widget()`, but it is a subtle pattern worth verifying during refactors.

### `sources/desktop/kwin/src/kcms/options/mouse.h`
- **Purpose:** Declarations for mouse/titlebar action form and KCModule wrapper classes.
- **Important symbols/config:** Form classes inherit `Ui::*`; config classes store `m_ui` and `m_settings`.
- **Dependencies:** KCModule, KLocalizedString, generated `ui_actions.h` and `ui_mouse.h`.
- **Integration role:** Interface layer consumed by `main.cpp`.
- **Risks/study notes:** Declares `isDefaults()` / `isSaveNeeded()` in `KWindowActionsConfig` but implementation is not visible in provided cpp; verify if inherited behavior is intended or if dead declarations exist elsewhere.

### `sources/desktop/kwin/src/kcms/options/mouse.ui`
- **Purpose:** UI for titlebar/frame actions and maximize button behavior.
- **Important symbols/config:** `kcfg_TitlebarDoubleClickCommand`, `kcfg_CommandTitlebarWheel`, active/inactive titlebar command combos, `kcfg_DoubleClickBorderToMaximize`, maximize button click command combos.
- **Dependencies:** KConfigXT auto-binding to `MouseBindings`/`Windows` schema entries.
- **Integration role:** Backing form for `KTitleBarActionsConfig`.
- **Risks/study notes:** Many similar combo lists duplicate enum ordering constraints; accidental reorder can silently change persisted semantics.

### `sources/desktop/kwin/src/kcms/options/moving.ui`
- **Purpose:** UI for snap zones and overlap-only snapping behavior.
- **Important symbols/config:** `kcfg_BorderSnapZone`, `kcfg_WindowSnapZone`, `kcfg_CenterSnapZone`, `kcfg_SnapOnlyWhenOverlapping`.
- **Dependencies:** KConfigXT bindings to `Windows` group.
- **Integration role:** Backing form for `KMovingConfig`.
- **Risks/study notes:** UI duplicates numeric bounds from schema; schema remains source of truth for validation.

### `sources/desktop/kwin/src/kcms/options/pip.ui`
- **Purpose:** UI for picture-in-picture placement defaults.
- **Important symbols/config:** `kcfg_PictureInPictureHomeCorner`, `kcfg_PictureInPictureMargin`.
- **Dependencies:** KConfigXT enum `Qt::Corner` choices and int margin entry.
- **Integration role:** Backing form for optional `KPipConfig` tab.
- **Risks/study notes:** Tab is runtime-gated by env var; UI may be present in source but unavailable in most sessions unless flag is set.

### `sources/desktop/kwin/src/kcms/options/windows.cpp`
- **Purpose:** Core behavior logic for focus, advanced, moving, and PiP KCM submodules.
- **Important symbols/config:** Focus policy index constants; custom mapping between 6 UI focus options and backend enum+`NextFocusPrefersMouse`; dynamic explanatory text; multiscreen visibility; X11-only option visibility; enum itemData mapping strings.
- **Dependencies:** Qt app/screen APIs, Qt DBus headers, KWindowSystem, generated settings classes, generated DBus interface header include.
- **Integration role:** Implements non-trivial policy logic not expressible via pure `kcfg_*` binding.
- **Risks/study notes:** Manual index/string mappings are brittle; mismatch between UI combo order and enum constants can cause incorrect writes. Also includes `kwin_effects_interface.h` but no visible use in provided snippet (potential stale dependency).

### `sources/desktop/kwin/src/kcms/options/windows.h`
- **Purpose:** Declarations for forms and KCModule wrappers implemented in `windows.cpp`.
- **Important symbols/config:** `KFocusConfig` custom slots (`focusPolicyChanged`, `updateMultiScreen`, `updateDefaultIndicator`), plus `KMovingConfig`, `KAdvancedConfig`, `KPipConfig`.
- **Dependencies:** KCModule, QWidget, generated UI headers (`ui_advanced.h`, `ui_focus.h`, `ui_moving.h`, `ui_pip.h`).
- **Integration role:** Public/compile-time interface for main module composition.
- **Risks/study notes:** Contains several unused forward declarations (legacy clutter), signaling gradual evolution from older implementations.

