# Research: sources/input/fcitx5/src/modules/imselector/imselector.conf.in.in

Source group: `group-022618-84bcd1dd72bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/fcitx5/src/modules/imselector/CMakeLists.txt`
- **Purpose**: Builds and installs the `imselector` Fcitx5 addon module and its translated addon metadata file.
- **Important build symbols/config**:
  - `add_fcitx5_addon(imselector imselector.cpp)` creates addon target from `imselector.cpp`.
  - `target_link_libraries(imselector Fcitx5::Core)` binds module to Fcitx core API.
  - `configure_file(... @ONLY)` injects variables (e.g. `@PROJECT_VERSION@`, `@FCITX_ADDON_TYPE@`) into config template.
  - `fcitx5_translate_desktop_file(...)` processes translatable desktop-style metadata.
  - Install destinations depend on `FCITX_INSTALL_ADDONDIR` and `FCITX_INSTALL_PKGDATADIR`.
- **Dependencies**: Fcitx CMake helper macros/functions and `Fcitx5::Core`.
- **Integration role**: Packaging bridge between C++ addon binary and runtime addon descriptor consumed by Fcitx addon manager.
- **Risks**:
  - Wrong install dirs break runtime discovery.
  - Template/config generation errors can make addon unloadable despite successful compile.
- **Study notes**: Follow generated `imselector.conf` in build tree to understand final runtime metadata.

## `sources/input/fcitx5/src/modules/imselector/imselector.conf.in.in`
- **Purpose**: Template for runtime addon manifest (`imselector.conf`).
- **Important symbols/config**:
  - `[Addon]`: declares `Name`, `Comment`, `Category=Module`, `Library=libimselector`, `OnDemand=False`, `Configurable=True`.
  - `Version=@PROJECT_VERSION@`, `Type=@FCITX_ADDON_TYPE@` are build-time substitutions.
  - `[Addon/Dependencies]`: `core:@PROJECT_VERSION@` pins dependency on matching core version.
- **Dependencies**: Fcitx addon loader expects this schema/keys.
- **Integration role**: Enables addon discovery, metadata display, dependency validation.
- **Risks**:
  - Library name mismatch (`libimselector`) prevents load.
  - Incorrect dependency versioning can cause startup disablement.
- **Study notes**: Compare with other module `.conf.in.in` files for common required keys and optional knobs.

## `sources/input/fcitx5/src/modules/imselector/imselector.cpp`
- **Purpose**: Implements interactive and hotkey-based input-method selection addon behavior.
- **Important symbols/config**:
  - Helper `selectInputMethod(...)` overloads:
    - by `uniqueName` sets IM, resets selector UI state, shows IM info.
    - by `index` resolves current group item and delegates.
  - `IMSelectorCandidateWord` (`CandidateWord` subclass): candidate entry that selects its bound IM when activated.
  - `IMSelector` constructor wires event handlers:
    - `Default` key phase: trigger popup via `triggerKey` / `triggerKeyLocal`.
    - `PreInputMethod` key phase: direct N-th switch via `switchKey` / `switchKeyLocal`.
    - reset hooks on focus-out/reset/switch-IM events.
    - modal candidate-navigation handler when selector state is enabled.
  - `trigger(...)` builds `CommonCandidateList` from current IM group, vertical layout, selection keys `1..0`, cursor pre-positioned at current IM.
  - `IMSelectorFactory` + `FCITX_ADDON_FACTORY_V2` registers addon entrypoint.
- **Dependencies**:
  - Fcitx event system (`watchEvent`, `EventType`, phases).
  - Input method APIs (`InputMethodManager`, `InputMethodEntry`).
  - Input panel/candidate infrastructure (`CommonCandidateList`, paging/cursor interfaces).
  - Per-input-context property storage via `FactoryFor<IMSelectorState>`.
- **Integration role**: Sits between global key events and IM manager, providing a lightweight IM switcher UI and direct index switching.
- **Risks**:
  - Event-phase interactions can conflict with other modules if key filtering is too aggressive.
  - `keyEvent.filter()` while enabled makes selector modal; bugs in reset paths could trap handling.
  - Index-based switching depends on stable current-group ordering.
  - Empty/missing IM entries are partially guarded; behavior relies on manager consistency.
- **Study notes**:
  - Track state transitions of `IMSelectorState::enabled_` to reason about modal lifetime.
  - Validate key precedence against other addons using `PreInputMethod` and `Default` phases.
  - Candidate paging/navigation reuses global config bindings; useful for UX consistency.

## `sources/input/fcitx5/src/modules/imselector/imselector.h`
- **Purpose**: Declares addon config schema, per-context state, and `IMSelector` addon class interface.
- **Important symbols/config**:
  - `FCITX_CONFIGURATION(IMSelectorConfig, ...)` defines options:
    - `TriggerKey`, `TriggerKeyLocal`.
    - `SwitchKey`, `SwitchKeyLocal` with tooltip annotations explaining N-th mapping.
    - All constrained by `KeyConstrainFlag::AllowModifierLess`.
  - `IMSelectorState : InputContextProperty`:
    - `enabled_` modal flag.
    - `reset()` clears panel and updates UI/preedit.
  - `IMSelector : AddonInstance`:
    - Config accessors + persistence (`setConfig` writes `conf/imselector.conf`).
    - `reloadConfig()`, `trigger(...)`.
    - Core members: event handler list, `Instance*`, config, selection key list, property factory.
- **Dependencies**:
  - Fcitx config system (`configuration.h`, INI parser/save APIs).
  - Fcitx addon and UI APIs (`AddonInstance`, `InputPanel`, `Instance`).
  - i18n macros (`_()`).
- **Integration role**: Contract layer linking runtime implementation (`.cpp`) to Fcitx addon/config framework.
- **Risks**:
  - Persisting config in `setConfig` assumes writable config path.
  - Raw pointer `Instance *instance_` assumes lifecycle managed externally by Fcitx core.
- **Study notes**:
  - Useful entrypoint for understanding configurable key surfaces before diving into event logic.
  - `FactoryFor<IMSelectorState>` is central for per-input-context isolation.

