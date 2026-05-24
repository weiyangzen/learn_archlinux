# Research: sources/desktop/kwin/src/plugins/kscreen/kscreenconfig.kcfgc

Source group: `group-011343-ca8ec5a29728`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/kscreen/CMakeLists.txt`
- **Purpose**: Builds the internal KWin `kscreen` effect plugin from `kscreen.cpp` and `main.cpp`.
- **Important symbols/configuration**:
  - `set(kscreen_SOURCES ...)`
  - `kconfig_add_kcfg_files(kscreen_SOURCES kscreenconfig.kcfgc)` generates config access code from KConfig metadata.
  - `kwin_add_builtin_effect(kscreen ${kscreen_SOURCES})` registers as a built-in effect target.
  - `target_link_libraries(... kwin KF6::ConfigGui)` binds effect APIs + config GUI support.
- **Dependencies**: KWin build macros, KWin core lib, KF6 ConfigGui, generated `KscreenConfig`.
- **Integration role**: Build-system glue connecting source, generated config, and KWin effect registration.
- **Risks**: Missing/renamed kcfg files or macros breaks generation/link; dependency drift in KF6/KWin macros can fail build.
- **Study notes**: Follow `kwin_add_builtin_effect` and generated kcfg output to trace runtime loading + config path.

## FILE: `sources/desktop/kwin/src/plugins/kscreen/kscreen.cpp`
- **Purpose**: Implements a per-output fade-to-black/fade-in effect around DPMS state transitions.
- **Important symbols/configuration**:
  - `KscreenEffect` constructor: initializes config singleton, hooks signals.
  - `dpmsChanged(std::chrono::milliseconds)`: maps `Workspace::DpmsState` to fade state transitions.
  - `m_states: QHash<LogicalOutput*, ScreenState>` tracks per-screen `TimeLine` and `FadeOutState`.
  - Paint pipeline hooks: `prePaintScreen`, `postPaintScreen`, `prePaintWindow`, `paintWindow`.
  - State helpers: `setState`, `switchState`, `isActive`, `isScreenActive`.
- **Dependencies**: `Effect` API, `EffectsHandler`, `Workspace` (`dpmsStateChanged`), `LogicalOutput`, timeline math, generated `KscreenConfig`.
- **Integration role**: Runtime effect logic in KWin’s render chain; reacts to workspace DPMS events and mutates window opacity/brightness.
- **Risks**:
  - Pointer-keyed `m_states` relies on correct lifetime/signal ordering; mitigated by `screenRemoved` cleanup.
  - State machine must stay consistent across fast DPMS toggles; otherwise stuck faded/unfinished transitions possible.
  - Full-screen repaints (`addRepaintFull`) may be expensive during frequent transitions.
- **Study notes**: Validate behavior under multi-monitor hotplug + rapid sleep/wake; inspect `TimeLine::advance(data.view)` semantics for frame-time correctness.

## FILE: `sources/desktop/kwin/src/plugins/kscreen/kscreen.h`
- **Purpose**: Declares the `KscreenEffect` class and fade state model.
- **Important symbols/configuration**:
  - Overrides core effect hooks and `isActive()`.
  - `requestedEffectChainPosition() = 99` forces late-chain placement.
  - `FadeOutState` enum: `StateNormal`, `StateFadingOut`, `StateFadedOut`, `StateFadingIn`.
  - `ScreenState { TimeLine m_timeLine; FadeOutState m_state }`.
- **Dependencies**: KWin effect headers, timeline, Qt meta-object (`Q_OBJECT`), `LogicalOutput`.
- **Integration role**: Contract for plugin behavior in KWin compositor lifecycle.
- **Risks**: Raw pointer keying in `QHash` demands strict output-removal cleanup; chain position assumptions may conflict with other effects.
- **Study notes**: Compare chain position with other built-ins to confirm intended compositing order.

## FILE: `sources/desktop/kwin/src/plugins/kscreen/kscreen.kcfg`
- **Purpose**: Defines configurable settings schema for the effect.
- **Important symbols/configuration**:
  - Group: `Effect-kscreen`
  - Entry: `Duration` (`Int`, default `0`)
  - `<kcfgfile arg="true"/>` indicates runtime-provided config file argument.
- **Dependencies**: KDE KConfigXT code generation.
- **Integration role**: Source schema for generated `KscreenConfig` API used by the effect.
- **Risks**: `Duration` appears defined but not explicitly consumed in shown effect logic (possible dead/legacy setting unless used elsewhere).
- **Study notes**: Check generated class + metadata/UI paths to confirm whether `Duration` is wired into DPMS animation time.

## FILE: `sources/desktop/kwin/src/plugins/kscreen/kscreenconfig.kcfgc`
- **Purpose**: KConfigXT generation directives for `kscreen.kcfg`.
- **Important symbols/configuration**:
  - `ClassName=KscreenConfig`
  - `NameSpace=KWin`
  - `Singleton=true`
  - `Mutators=true`
- **Dependencies**: KConfig compiler tooling (`kconfig_add_kcfg_files` in CMake).
- **Integration role**: Produces the C++ config access class instantiated in `KscreenEffect`.
- **Risks**: Namespace/classname mismatch would break includes or singleton access patterns.
- **Study notes**: Inspect generated header/source to verify method names and default handling.

## FILE: `sources/desktop/kwin/src/plugins/kscreen/main.cpp`
- **Purpose**: Plugin factory entrypoint for the `KscreenEffect`.
- **Important symbols/configuration**:
  - `KWIN_EFFECT_FACTORY(KscreenEffect, "metadata.json.stripped")`
- **Dependencies**: KWin effect plugin macro system; metadata artifact generated/packaged at build.
- **Integration role**: Binds class to plugin metadata for KWin discovery/instantiation.
- **Risks**: Metadata filename mismatch (`metadata.json.stripped`) can prevent plugin registration/loading.
- **Study notes**: Trace build step that creates `.stripped` metadata and verify install path.

## FILE: `sources/desktop/kwin/src/plugins/kscreen/metadata.json`
- **Purpose**: Declares plugin metadata, localization, category, enablement, and internal flag.
- **Important symbols/configuration**:
  - `KPlugin.Name = "Kscreen"`, `Description`, many locale translations.
  - `EnabledByDefault: true`, `Category: "Appearance"`, `License: "GPL"`.
  - `org.kde.kwin.effect.internal: true` marks it internal.
- **Dependencies**: KDE plugin metadata consumption and KWin effect loader.
- **Integration role**: User/system-visible identity and loading policy for the effect.
- **Risks**: Localization or metadata key errors can degrade discoverability; `internal` limits external exposure by design.
- **Study notes**: Confirm how `internal: true` affects UI toggles/config surfaces in current KWin settings flows.

