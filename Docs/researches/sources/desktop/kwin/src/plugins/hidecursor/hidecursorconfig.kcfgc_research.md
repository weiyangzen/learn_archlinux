# Research: sources/desktop/kwin/src/plugins/hidecursor/hidecursorconfig.kcfgc

Source group: `group-011329-281b9c69708a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/hidecursor/CMakeLists.txt`
- **Purpose**: Builds the `hidecursor` built-in KWin effect and, conditionally, its KCM config module.
- **Important build symbols**
  - `kwin_add_builtin_effect(hidecursor)`: registers effect target in KWin’s plugin/effect build system.
  - `kconfig_add_kcfg_files(...)`: generates `HideCursorConfig` from `hidecursorconfig.kcfg(c)`.
  - `kwin_add_effect_config(kwin_hidecursor_config ...)`: builds the settings UI module exposed in KWin settings.
  - `if (KWIN_BUILD_KCMS)`: gates config UI build.
- **Dependencies**
  - Runtime effect: `kwin`, `KF6::ConfigGui`.
  - Config module: `KF6::KCMUtils`, `KF6::CoreAddons`, `KF6::I18n`, `KF6::XmlGui`, `KWinEffectsInterface`.
- **Integration role**: Connects code, generated config skeleton, and optional KCM into KWin’s effect/plugin infrastructure.
- **Risks**: Build/config mismatch if `kcfg` generation or `KWIN_BUILD_KCMS` toggles diverge from packaging expectations.
- **Study notes**: Trace CMake macros (`kwin_add_builtin_effect`, `kwin_add_effect_config`) in KWin’s top-level CMake modules to understand install paths and plugin metadata handling.

---

### `sources/desktop/kwin/src/plugins/hidecursor/hidecursor.cpp`
- **Purpose**: Implements cursor auto-hide behavior based on inactivity and typing events.
- **Important symbols/logic**
  - `HideCursorEffect` ctor installs `InputEventSpy`, configures single-shot `QTimer`, loads config, calls `reconfigure`.
  - `reconfigure(...)`: reads config (`InactivityDuration`, `HideOnTyping`), resets timer/cursor visibility.
  - `activity()`: common handler for pointer/tablet activity; shows cursor and restarts inactivity timer.
  - `keyboardKey(...)`: hides cursor only for text-like key presses (`key < 0x01000000`) with no/shift modifiers, when enabled.
  - `showCursor()` / `hideCursor()`: guard on `m_cursorHidden` before calling `effects->showCursor()/hideCursor()`.
- **Dependencies**
  - KWin input/event systems: `InputEventSpy`, `input()`, pointer/tablet/keyboard event types.
  - KWin effect handler global `effects`.
  - Generated config class `HideCursorConfig`.
  - Qt: `QTimer`, signal/slot connect.
- **Integration role**: A passive effect (`isActive() == false`) that hooks global input events and controls compositor cursor visibility.
- **Risks**
  - No explicit `uninstallInputEventSpy` in destructor (may rely on framework teardown semantics).
  - Hiding-on-typing intentionally excludes functional keys; edge cases with IME/composed input may still vary by platform/input stack.
  - Timer and cursor state transitions depend on event delivery correctness.
- **Study notes**: Verify lifecycle guarantees for `installInputEventSpy` in KWin core; confirm whether spy auto-unregisters on object destruction.

---

### `sources/desktop/kwin/src/plugins/hidecursor/hidecursor.h`
- **Purpose**: Declares effect class and state for hide-cursor behavior.
- **Important symbols**
  - `class HideCursorEffect : public Effect, public InputEventSpy`.
  - Overrides for pointer/tablet/keyboard handlers and `reconfigure`, `isActive`.
  - State: `m_inactivityDuration`, `m_hideOnTyping`, `m_cursor`, `m_cursorHidden`, `m_inactivityTimer`.
- **Dependencies**: KWin effect API, input spy API, Qt object system (`Q_OBJECT`) and timer.
- **Integration role**: Interface contract between plugin factory and runtime effect logic.
- **Risks**: `m_inactivityDuration`/`m_hideOnTyping` are not in-class initialized; correctness depends on constructor/reconfigure always running before event handling.
- **Study notes**: Check whether KWin can dispatch input callbacks before initial `reconfigure` completes (likely no, but worth confirming).

---

### `sources/desktop/kwin/src/plugins/hidecursor/hidecursor_config.cpp`
- **Purpose**: Implements KCM UI logic for configuring inactivity timeout and typing behavior.
- **Important symbols/logic**
  - `K_PLUGIN_CLASS(KWin::HideCursorEffectConfig)`: exports KCModule plugin.
  - `InactivityDurationComboBox` adds `duration` property bridge for KConfig binding.
  - `HideCursorEffectConfig` constructor:
    - initializes config skeleton with `KWIN_CONFIG`.
    - sets up UI.
    - injects custom combobox as `kcfg_InactivityDuration` with property mapping `kcfg_property=duration`.
    - populates duration choices `{0,1,5,10,15,30,60}` with i18n strings.
    - preserves unknown existing duration by appending dynamic item.
    - binds config via `addConfig(...)`.
  - `save()`: persists settings and calls D-Bus `reconfigureEffect("hidecursor")`.
- **Dependencies**
  - KDE frameworks: `KCModule`, `KPluginFactory`, i18n helpers (`i18nc`, `i18np`), KConfigSkeleton-generated class.
  - D-Bus interface: `OrgKdeKwinEffectsInterface`.
- **Integration role**: UI/controller layer ensuring runtime effect reloads immediately after config save.
- **Risks**
  - Runtime D-Bus call assumes KWin effect service path/name stability.
  - Custom property binding (`duration`) is critical; mismatch would break config sync silently.
- **Study notes**: Good example of adapting nonstandard widget value type into KConfig by `kcfg_property`.

---

### `sources/desktop/kwin/src/plugins/hidecursor/hidecursor_config.h`
- **Purpose**: Declares config module and custom combobox used for kcfg binding.
- **Important symbols**
  - `InactivityDurationComboBox` with `Q_PROPERTY(uint duration ...)` and `durationChanged`.
  - `HideCursorEffectConfig : KCModule` with overridden `save()`.
  - `Ui::HideCursorEffectConfig m_ui`.
- **Dependencies**: Qt widgets/signals, KDE KCModule API, generated UI header.
- **Integration role**: Type-safe declarations consumed by KCM implementation and MOC.
- **Risks**: Signal/property naming must match kcfg expectations set in cpp (`kcfg_property="duration"`).
- **Study notes**: `KActionCollection` forward declaration appears unused in this file slice.

---

### `sources/desktop/kwin/src/plugins/hidecursor/hidecursor_config.ui`
- **Purpose**: Base Qt Designer form for the KCM settings panel.
- **Important UI elements**
  - `QFormLayout formLayout`.
  - Row 0 label: “Hide pointer on inactivity:” (field widget injected at runtime).
  - Row 1 checkbox `kcfg_HideOnTyping` bound directly by naming convention.
- **Dependencies**: Processed by `ki18n_wrap_ui`, consumed by `Ui::HideCursorEffectConfig`.
- **Integration role**: Static layout scaffold; dynamic combobox insertion completes row 0 at runtime.
- **Risks**: If runtime insertion fails, inactivity setting UI is missing while checkbox still appears.
- **Study notes**: The inactivity control is intentionally not declared in `.ui` to use custom property-backed combobox class.

---

### `sources/desktop/kwin/src/plugins/hidecursor/hidecursorconfig.kcfg`
- **Purpose**: Declares persisted configuration schema for the effect.
- **Important config entries (group `Effect-hidecursor`)**
  - `InactivityDuration` (`UInt`, default `0`): seconds before hide on inactivity (`0` meaning disabled/never in UI logic).
  - `HideOnTyping` (`Bool`, default `true`): enable hide on qualifying keyboard input.
- **Dependencies**: KDE KConfigXT code generation (`kcfgc`), consumed by runtime effect and KCM.
- **Integration role**: Single source of truth for defaults and key names.
- **Risks**: Renaming group/entry keys would break existing user config compatibility unless migration is handled.
- **Study notes**: `kcfgfile arg="true"` indicates config file path is supplied externally when instantiating skeleton.

---

### `sources/desktop/kwin/src/plugins/hidecursor/hidecursorconfig.kcfgc`
- **Purpose**: KConfigXT codegen instructions for `hidecursorconfig.kcfg`.
- **Important symbols**
  - `ClassName=HideCursorConfig`
  - `NameSpace=KWin`
  - `Singleton=true`
- **Dependencies**: `kconfig_add_kcfg_files(...)` in CMake.
- **Integration role**: Produces generated config accessor used by both effect and KCM.
- **Risks**: Singleton pattern simplifies access but can hide lifecycle/order assumptions.
- **Study notes**: Any schema change requires regeneration through build system; no handwritten config parser here.

---

### `sources/desktop/kwin/src/plugins/hidecursor/main.cpp`
- **Purpose**: Effect plugin entrypoint/factory registration.
- **Important symbols**
  - `KWIN_EFFECT_FACTORY(HideCursorEffect, "metadata.json.stripped")`.
- **Dependencies**: KWin plugin macro system and stripped metadata artifact from build.
- **Integration role**: Binds runtime class to plugin metadata so KWin can discover/load effect.
- **Risks**: Metadata filename mismatch would prevent load/discovery.
- **Study notes**: Minimal file by design; all behavior lives in `hidecursor.cpp`.

---

### `sources/desktop/kwin/src/plugins/hidecursor/metadata.json`
- **Purpose**: Plugin metadata for discovery, categorization, localization, and settings linkage.
- **Important fields**
  - `KPlugin.Name`: “Hide Cursor” (many localized variants).
  - `KPlugin.Description`: feature summary (localized).
  - `Category`: `Accessibility`.
  - `EnabledByDefault`: `false`.
  - `License`: `GPL`.
  - `X-KDE-ConfigModule`: `kwin_hidecursor_config` (links to KCM target from CMake).
- **Dependencies**: KPlugin metadata loader, KWin effect manager, build step that generates `metadata.json.stripped`.
- **Integration role**: User-facing identity + controls whether config module is exposed for this effect.
- **Risks**
  - `X-KDE-ConfigModule` must match built KCM plugin id/target wiring.
  - Translation key/value quality impacts UX but not runtime logic.
- **Study notes**: Localization coverage is broad; operationally key fields are `Name`, `Description`, `EnabledByDefault`, and config-module hook.

