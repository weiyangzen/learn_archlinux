# Research: sources/graphics/vulkan-validation-layers/layers/vulkan/generated/feature_requirements_helper.h

Source group: `group-022074-b2855fb8c09e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/feature_requirements_helper.h`
- **Purpose**: Generated feature abstraction layer for Vulkan Validation Layers; centralizes feature bits as a single `vkt::Feature` enum across core versions and extensions.
- **Important symbols/config**:  
  - `enum class vkt::Feature`: very large canonical list of feature toggles (core + extension aliases).  
  - `struct FeatureAndName { VkBool32* feature; const char* name; }`: returns writable feature slot + human-readable name.  
  - `AddFeature(APIVersion api_version, vkt::Feature feature, void** inout_pnext_chain)`: finds or appends required feature structs in a `pNext` chain and enables the selected bit.
- **Dependencies**: `vk_api_version.h`, Vulkan C headers, and generated implementation from `feature_requirements.py`.
- **Integration role**: Lets validation/tests request features via enum instead of hand-building version/extension-specific `VkPhysicalDevice*Features*` chains.
- **Risks**: Enum drift vs generator/spec updates can break feature mapping; `inout_pnext_chain` mutation is pointer-sensitive and easy to misuse if caller owns conflicting chain memory/lifetime.
- **Study notes**: Track how one `vkt::Feature` may map to multiple structs (core promotion paths), and inspect generated `.cpp` for exact struct selection logic.

## FILE: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/gpuav_offline_spirv.h`
- **Purpose**: Declaration-only registry of embedded offline SPIR-V modules used by GPU-assisted validation and command validation passes.
- **Important symbols/config**:  
  - `*_size` + `*[]` pairs for each shader blob (`instrumentation_*`, `validation_cmd_*`, `setup_*`).  
  - `*_function_N_offset` constants for specific instrumentation entry/helper function locations in SPIR-V.
- **Dependencies**: `<cstdint>` plus generated definition unit from `generate_spirv.py` output (likely `.cpp` with actual arrays).
- **Integration role**: Provides compile-time accessible shader bytecode for runtime instrumentation insertion and validation dispatch without external shader files.
- **Risks**: Offset constants must stay in sync with GLSL function order; stale generated artifacts can silently mis-target instrumentation. Large embedded blobs can affect build/link size.
- **Study notes**: Correlate each blob name to the pass that consumes it (descriptor OOB, ray tracing, shared memory race, etc.) and verify where offsets are used during patch/injection.

## FILE: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/legacy.cpp`
- **Purpose**: Generated implementations of legacy/deprecation warning hooks for Vulkan commands plus extension legacy metadata lookup.
- **Important symbols/config**:  
  - `Instance::PreCallValidate*` / `Device::PreCallValidate*`: issue one-time warnings when older commands are used despite newer core version or replacement extension availability.  
  - Function-local `static bool reported`: suppresses repeated warnings per hook.  
  - `GetExtensionData(vvl::Extension)`: maps extensions to `Reason::{Promoted,Obsoleted,Superseded}` and replacement target (`vvl::Version` or `vvl::Extension`).
- **Dependencies**: `legacy.h`, validation base classes/logging (`LogWarning`, `ErrorObject`, `extensions`, `api_version`), generated enums/types from VVL core.
- **Integration role**: Non-blocking policy layer in validation pipeline; educates users toward modern APIs and supports extension-legacy diagnostics.
- **Risks**:  
  - `reported` is global per process/function, so warnings may disappear for later devices/instances and reduce per-object visibility.  
  - Unsynchronized writes to `reported` can be a potential multithreaded data-race concern.  
  - Legacy mapping quality depends entirely on generator/spec table freshness.
- **Study notes**: Group warnings by theme (`legacy-gpdp2`, `deprecation-sync2`, `legacy-buffer-commands`, `legacy-descriptor-sets`, `legacy-dynamicrendering`, `legacy-renderpass2`) to understand migration guidance strategy.

## FILE: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/legacy.h`
- **Purpose**: Generated interface for legacy validation module: data types, extension-legacy query API, and hook declarations for instance/device pre-call validation.
- **Important symbols/config**:  
  - `enum class Reason` and `struct ExtensionData`.  
  - `GetExtensionData(vvl::Extension)`.  
  - `class legacy::Instance` and `class legacy::Device` inheriting `vvl::BaseInstance`/`vvl::BaseDevice` with many overridden `PreCallValidate*` methods.
  - `ValidateLegacyExtensions(...)` and note that support checks are intentionally not fully performed (enabled-state focused).
- **Dependencies**: Vulkan headers, `chassis/validation_object.h`, and manual complement in `legacy_manual.cpp` for selected routines (`CreateInstance`, `CreateDevice`).
- **Integration role**: Declares the hook surface that the chassis dispatch uses; `legacy.cpp` supplies generated bodies, manual file supplies custom logic.
- **Risks**: Large override surface must stay synchronized with chassis signatures; generator churn can cause ABI/override mismatches if partial regen occurs.
- **Study notes**: Treat as contract file; compare with `legacy.cpp` and `legacy_manual.cpp` to see generated-vs-manual split and full warning behavior.

