# Research: sources/graphics/vulkan-loader/loader/unknown_ext_chain_gas_aarch.S

Source group: `group-021917-74798191644f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-loader/loader/trampoline.c`

**Purpose**
- Implements Vulkan loader-exported core entrypoints and trampolines.
- Owns critical control flow for instance/device proc lookup, instance/device lifecycle, physical-device enumeration/wrapping, and a very large set of direct dispatch forwarders (core 1.0 through 1.4 shown).

**Important symbols and configuration**
- `vkGetInstanceProcAddr`: enforces spec-era behavior split for global entrypoints (legacy vs 1.3+ behavior using `app_api_version` and instance validity).
- `vkGetDeviceProcAddr`: special-cases loader-owned commands (`DestroyDevice`, `GetDeviceQueue`, `AllocateCommandBuffers`) and version-gates `vkGetDeviceQueue2`.
- Pre-instance chain builders:
  - `vkEnumerateInstanceExtensionProperties`
  - `vkEnumerateInstanceLayerProperties`
  - `vkEnumerateInstanceVersion`
  - These build a linked call chain from implicit layers plus terminator.
- `vkCreateInstance`: central orchestration path:
  - loader init/locking, debug messenger/callback bootstrap, settings load, layer/env filtering, ICD scan, portability-enumeration checks, extension validation, dispatch table allocation, layer activation, and create-chain execution.
  - Comprehensive error-path teardown of partially initialized resources.
- `vkDestroyInstance`: reverse teardown plus debug-callback swap logic.
- `vkEnumeratePhysicalDevices` / `vkEnumeratePhysicalDeviceGroups`: optional env-based filtering and wrapper creation for returned handles.
- Repeated dispatch wrappers: pattern is validate handle via loader dispatch lookup, then forward to dispatch table; many abort intentionally on invalid handles.

**Dependencies**
- Internal loader subsystems: allocation, logging, env/settings, layer/ICD scanning, dispatch table lookup, extension bookkeeping, debug utils/report, WSI.
- Synchronization and process-wide state: `loader_lock`, `once_init`, global loader instance lists.
- Terminator and layer-chain functions from other loader compilation units.

**Integration role**
- This is the ABI-facing “front door” for most Vulkan calls in loader builds.
- Bridges application-visible handles to loader-managed wrapped objects and onward to layer/ICD dispatch chains.
- Preserves compatibility behavior and policy decisions (validation logging, portability rules, extension enable semantics).

**Risks**
- Very large hand-maintained forwarder surface: regression risk when new entrypoints/aliases are added.
- Heavy use of intentional `abort()` on invalid dispatchable handles can hard-crash misbehaving apps by design.
- Correctness depends on strict handle wrapping/unwrapping and dispatch-table integrity.
- Subtle behavior branches (API version, extension alias selection, environment filters) are easy to break in refactors.

**Study notes**
- Focus first on these flows: `vkGetInstanceProcAddr` behavior split, `vkCreateInstance` success/error paths, and physical-device wrapping/filtering.
- Then treat the mass of wrappers as a reusable pattern: validate dispatch pointer -> call through table -> set dispatch on newly returned dispatchables where needed (`VkQueue`, command buffers, etc.).
- Cross-read with loader terminator/layer-chain code to fully understand who owns each stage of create/enumerate dispatch.

---

## `sources/graphics/vulkan-loader/loader/unknown_ext_chain_gas_aarch.S`

**Purpose**
- Assembly trampolines/terminators for unknown device and physical-device extension calls on ARM.
- Forwards calls without creating a stack frame, so unknown argument layouts remain untouched.

**Important symbols and configuration**
- Feature macros:
  - BTI support (`BTI_C`, `BTI_J`) via `__ARM_FEATURE_BTI_DEFAULT`.
  - PAC audit note flag via `__ARM_FEATURE_PAC_DEFAULT`.
- Dual architecture paths: `AARCH_64` and `AARCH_32`.
- Core macros generating symbol families:
  - `PhysDevExtTramp N`: unwrap physical device tramp handle, jump via instance dispatch table slot.
  - `PhysDevExtTermin N`: terminator-side unwrap and ICD dispatch jump; logs + intentional null jump crash if unsupported.
  - `DevExtTramp N`: device extension dispatch jump.
- Massive unrolled instantiation (`0..249`) creates fixed banks of exported tramp functions.
- ELF metadata sections:
  - `.note.GNU-stack`
  - optional `.note.gnu.property` for BTI/PAC capability notes.

**Dependencies**
- `gen_defines.asm` for all structure-offset constants (`PHYS_DEV_OFFSET_*`, `DISPATCH_OFFSET_*`, etc.).
- Loader C-side symbol `loader_log_asm_function_not_supported`.
- Assumes exact binary layout of loader structs and dispatch tables.

**Integration role**
- Low-level glue used when extension signatures are not known at compile-time in C trampoline code.
- Enables generic chain forwarding for extension entrypoints while still performing required handle unwrapping and dispatch indirection.
- Complements higher-level C trampoline machinery in `trampoline.c`.

**Risks**
- Offset/layout drift is catastrophic: wrong loads/branches can crash or dispatch to invalid targets.
- Fixed capacity (250 generated slots) is a hard limit tied to surrounding generator/build assumptions.
- Intentional crash path on missing ICD function is explicit behavior.
- Assembly is architecture-sensitive and harder to debug/review than C dispatch paths.

**Study notes**
- Read one generated instance of each macro type (`Tramp`, `Termin`, `DevExt`) and then generalize; the rest are indexed replicas.
- Verify how `x16`/`br` (AArch64) and `bx` (AArch32) choices align with BTI/call-chain expectations.
- Cross-check with generated offset headers and extension-dispatch table construction code to confirm index mapping end-to-end.

