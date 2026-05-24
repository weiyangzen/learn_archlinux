# Research: sources/desktop/kwin/src/plugins/colorblindnesscorrection/colorblindnesscorrectionconfig.kcfgc

Source group: `group-011291-12c2ba7dc203`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/colorblindnesscorrection/CMakeLists.txt`
- **Purpose**: Build wiring for KWin’s built-in `colorblindnesscorrection` effect.
- **Important symbols/config**:
  - `kwin_add_builtin_effect(colorblindnesscorrection)` registers as internal effect target.
  - `target_sources(...)` includes effect logic, entrypoint, and Qt resource bundle.
  - `kconfig_add_kcfg_files(...)` generates settings class from `.kcfgc`.
  - Links against `kwin` and `KF6::ConfigGui`.
- **Dependencies**: KWin effect build macros, KF6 ConfigGui, Qt resource system.
- **Integration role**: Connects code + config generation into KWin plugin build pipeline.
- **Risks**: Missing source/resource entries or wrong target linkage would fail build or runtime shader/resource loading.
- **Study notes**: Confirms this effect is compiled in-tree (not external plugin package).

### `sources/desktop/kwin/src/plugins/colorblindnesscorrection/colorblindnesscorrection.cpp`
- **Purpose**: Runtime implementation of colorblindness correction as an `OffscreenEffect`.
- **Important symbols/config**:
  - `Q_LOGGING_CATEGORY(...kwin_effect_colorblindnesscorrection...)` for diagnostics.
  - `ensureResources()` calls `Q_INIT_RESOURCE(colorblindnesscorrection)` because effect is static lib.
  - Constructor loads settings via `ColorBlindnessCorrectionSettings`, clamps `intensity` to `[0,1]`, then `loadData()`.
  - `loadData()`:
    - Selects defect matrix by `Mode` (Protanopia/Deuteranopia/Tritanopia).
    - Uses alternate shader for `Monochrome`.
    - Builds shader via `ShaderManager::generateShaderFromFile(...)`.
    - Sets uniforms (`intensity`, `defectMatrix`) except monochrome path.
    - Redirects current windows, applies shader, hooks `windowAdded/windowDeleted`.
  - `drawWindow(...)` adjusts saturation in monochrome mode before base draw.
  - `reconfigure(...)` reloads config on `ReconfigureAll`, disconnects/reconnects signals, unredirects old windows, reloads shader/state.
  - `requestedEffectChainPosition() = 98`.
- **Dependencies**: KWin `EffectsHandler`, `OffscreenEffect`, `ShaderManager/GLShader`, generated settings class, Qt math/types/signals.
- **Integration role**: Applies per-window post-processing shader in compositor pipeline for accessibility.
- **Risks**:
  - Shader load failure disables effect behavior (logged critical).
  - Hardcoded matrices/shader paths must match resource files.
  - Window lifetime tracking relies on proper `windowDeleted` signal handling.
  - Reconfigure churn could be expensive on large window sets (full re-redirect + repaint).
- **Study notes**: `provides(Contrast)` suggests it participates in contrast-related effect ordering/feature negotiation.

### `sources/desktop/kwin/src/plugins/colorblindnesscorrection/colorblindnesscorrection.h`
- **Purpose**: Class interface for the effect.
- **Important symbols/config**:
  - `ColorBlindnessCorrectionEffect : public OffscreenEffect`.
  - `enum Mode { Protanopia, Deuteranopia, Tritanopia, Monochrome }`.
  - Overrides: `isActive`, `provides`, `reconfigure`, `requestedEffectChainPosition`, `drawWindow`.
  - Slots: `correctColor(...)`, `slotWindowDeleted(...)`.
  - State: `m_mode`, `m_intensity`, `m_windows` (`unordered_set<EffectWindow*>`), `m_shader`.
- **Dependencies**: KWin effect API + GL shader manager.
- **Integration role**: Defines effect contract used by factory macro and compositor runtime.
- **Risks**: Raw window pointers in set require strict lifecycle cleanup (implemented via delete slot).
- **Study notes**: Defaults (`Protanopia`, intensity `1.0`) align with config defaults/fallback behavior.

### `sources/desktop/kwin/src/plugins/colorblindnesscorrection/colorblindnesscorrection.qrc`
- **Purpose**: Qt resource manifest for fragment shaders.
- **Important symbols/config**:
  - Prefix: `/effects/colorblindnesscorrection/`
  - Files: `shaders/colorblindnesscorrection.frag`, `shaders/monochrome.frag`.
- **Dependencies**: Qt RCC, shader loader paths in C++.
- **Integration role**: Makes shader assets accessible at `:/effects/...` runtime URLs.
- **Risks**: Path mismatch with C++ `fragPath` strings causes shader load failures.
- **Study notes**: Supports mode-based shader switching without filesystem dependency.

### `sources/desktop/kwin/src/plugins/colorblindnesscorrection/colorblindnesscorrectionconfig.kcfg`
- **Purpose**: Declarative settings schema for effect configuration.
- **Important symbols/config**:
  - Group: `Effect-colorblindnesscorrection`.
  - Entries:
    - `Mode` (`UInt`, default `0`).
    - `Intensity` (`Double`, default `1.0`).
  - `<kcfgfile arg="true"/>` indicates runtime-provided config file binding.
- **Dependencies**: KDE KConfigXT code generation.
- **Integration role**: Source-of-truth for persisted user config read by generated settings class.
- **Risks**: `Mode` is unchecked integer; invalid values rely on C++ switch default fallback.
- **Study notes**: Intensity is clamped in code, not schema.

### `sources/desktop/kwin/src/plugins/colorblindnesscorrection/colorblindnesscorrectionconfig.kcfgc`
- **Purpose**: KConfigXT generation directives.
- **Important symbols/config**:
  - `File=colorblindnesscorrectionconfig.kcfg`
  - `ClassName=ColorBlindnessCorrectionSettings`
  - `NameSpace=KWin`
  - `Singleton=true`
- **Dependencies**: `kconfig_add_kcfg_files(...)` in CMake.
- **Integration role**: Produces singleton settings API used by effect constructor/reconfigure.
- **Risks**: Renaming class/file without synchronizing C++ includes would break build.
- **Study notes**: Singleton usage simplifies effect-side reads but centralizes mutable config state.

### `sources/desktop/kwin/src/plugins/colorblindnesscorrection/main.cpp`
- **Purpose**: Effect factory/registration entrypoint.
- **Important symbols/config**:
  - `KWIN_EFFECT_FACTORY_SUPPORTED(ColorBlindnessCorrectionEffect, "metadata.json.stripped", return ColorBlindnessCorrectionEffect::supported();)`
- **Dependencies**: KWin factory macro system, metadata artifact, `supported()` static check.
- **Integration role**: Registers effect with KWin and gates activation to OpenGL compositing.
- **Risks**: Incorrect metadata filename or support predicate would prevent loading.
- **Study notes**: Minimal wrapper; real behavior is entirely in effect class.

### `sources/desktop/kwin/src/plugins/colorblindnesscorrection/metadata.json`
- **Purpose**: Plugin metadata and i18n display strings.
- **Important symbols/config**:
  - Category: `Accessibility`
  - `EnabledByDefault: false`
  - License: `GPL-2.0+`
  - Internal marker: `"org.kde.kwin.effect": { "internal": true }`
  - Localized `Name` and `Description` entries.
- **Dependencies**: KPlugin/KWin metadata loader.
- **Integration role**: Controls discoverability, labeling, default enablement, and internal classification.
- **Risks**: Metadata drift (name/category/license/default flags) can affect UX and policy/compliance.
- **Study notes**: Rich localization footprint indicates end-user surfaced setting despite internal effect status.

### `sources/desktop/kwin/src/plugins/colorblindnesscorrection/metadata.json.license`
- **Purpose**: License annotation file for metadata asset.
- **Important symbols/config**:
  - `SPDX-License-Identifier: CC0-1.0`
- **Dependencies**: SPDX tooling/compliance workflows.
- **Integration role**: Clarifies legal status of metadata licensing separate from code.
- **Risks**: Low runtime risk; compliance/documentation significance only.
- **Study notes**: Distinguishes metadata licensing from GPL code licensing.

