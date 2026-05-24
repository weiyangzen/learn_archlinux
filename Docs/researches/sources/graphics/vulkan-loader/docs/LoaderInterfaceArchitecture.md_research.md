# Research: sources/graphics/vulkan-loader/docs/LoaderInterfaceArchitecture.md

Source group: `group-021902-4ff1df5ba367`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-loader/docs/LoaderApplicationInterface.md`

**Purpose**
- Application-facing guide for how apps should load Vulkan entry points, enable layers/extensions, and control loader behavior across Windows/Linux/macOS (with some Android notes).

**Important Symbols / Configuration**
- Core function loading paths: `vkGetInstanceProcAddr`, `vkGetDeviceProcAddr`.
- Loader library names/ABI:
  - Windows: `vulkan-1.dll`
  - Linux: link `libvulkan.so` (runtime `libvulkan.so.1` for `dlopen`)
  - macOS: `libvulkan.dylib` / `libvulkan.1.dylib`
- Layer/env controls: `VK_LAYER_PATH`, `VK_IMPLICIT_LAYER_PATH`, `VK_INSTANCE_LAYERS`.
- Extension/device selection env: `VK_LOADER_DISABLE_INST_EXT_FILTER`, `VK_LOADER_DEVICE_SELECT`, `VK_LOADER_DISABLE_SELECT`.

**Dependencies**
- Relies heavily on architecture and policy docs:
  - `LoaderInterfaceArchitecture.md`
  - `LoaderLayerInterface.md`
  - `LoaderDebugging.md`
- Assumes Vulkan headers/types and extension registration model (`vulkan.h` + Khronos extension process).

**Integration Role**
- Defines recommended app integration pattern: build app-side dispatch tables, use `vkGetDeviceProcAddr` for device calls to reduce loader/layer indirection.
- Clarifies loader-layer-driver call chain behavior, especially around instance broadcast vs device-specific dispatch.
- Provides practical layer ordering semantics (top-most near app, bottom-most near driver) and explicit/implicit/meta-layer behavior.

**Risks / Footguns**
- Static linking removed (except unsupported/tested macOS exception); bundling loader is strongly discouraged due to forward-compat and update risks.
- Enabling extension functions without enabling extensions first is undefined behavior.
- Unknown instance extensions are filtered by default; disabling filter can crash (`VK_LOADER_DISABLE_INST_EXT_FILTER`).
- Elevated privilege mode ignores path override env vars; debug behavior can differ from normal runs.
- Layer ordering mistakes can cause subtle behavioral conflicts.

**Study Notes**
- Best-practice takeaway: query instance-level via `vkGetInstanceProcAddr`, device-level via `vkGetDeviceProcAddr`, and keep per-object dispatch tables.
- For portability/reproducibility, prefer runtime installer/system loader updates over app-bundled loader binaries.
- Physical device ordering behavior changed after loader 1.3.204 (Linux sort consistency + explicit selection env var).

---

## `sources/graphics/vulkan-loader/docs/LoaderDebugging.md`

**Purpose**
- Operational troubleshooting playbook for desktop Vulkan loader failures, with logging and selective layer/driver isolation techniques.

**Important Symbols / Configuration**
- Primary debug knob: `VK_LOADER_DEBUG` with levels `error,warn,info,debug,layer,driver,all`.
- Layer triage filters: `VK_LOADER_LAYERS_DISABLE`, `VK_LOADER_LAYERS_ENABLE`, `VK_LOADER_LAYERS_ALLOW`.
- Driver triage filters: `VK_LOADER_DRIVERS_DISABLE`, `VK_LOADER_DRIVERS_SELECT`.
- Feature gates by loader/header version:
  - Layer/driver filtering: >= Vulkan headers 1.3.234
  - `VK_LOADER_LAYERS_ALLOW`: >= 1.3.262

**Dependencies**
- References behavior/spec details from:
  - `LoaderApplicationInterface.md`
  - `LoaderLayerInterface.md` (layer filtering)
  - `LoaderDriverInterface.md` (driver filtering)
  - `LoaderInterfaceArchitecture.md` debug env table

**Integration Role**
- Bridges conceptual loader architecture with concrete “what to set in env and what logs to expect”.
- Provides reproducible narrowing workflow:
  1. Enable warnings/info
  2. Switch to layer/driver-specific logging
  3. Disable broad sets
  4. Re-enable selectively with globs

**Risks / Footguns**
- Over-filtering can lead to zero active layers/drivers and apparent “hard failure”.
- `VK_LOADER_LAYERS_ENABLE` can force implicit layers on outside intended context; use `..._ALLOW` when you only want exemption from disable.
- Desktop-only guidance; explicitly not valid for Android loader.
- Doc has minor typo in cross-reference text (`LoaderDebugging.mg`), which can mislead quick navigation.

**Study Notes**
- The sample logs are highly valuable to learn expected search paths, bitness mismatch diagnostics, and callstack construction output.
- Treat this file as incident-response procedure rather than architecture reference.

---

## `sources/graphics/vulkan-loader/docs/LoaderDriverInterface.md`

**Purpose**
- Normative driver-facing contract for discovery, manifest format, loader-driver private APIs, negotiation, and policy requirements.

**Important Symbols / Configuration**
- Discovery env vars: `VK_DRIVER_FILES` (preferred), `VK_ICD_FILENAMES` (deprecated), `VK_ADD_DRIVER_FILES`.
- Driver filtering: `VK_LOADER_DRIVERS_SELECT`, `VK_LOADER_DRIVERS_DISABLE`.
- Private interface entry points:
  - `vk_icdGetInstanceProcAddr`
  - `vk_icdNegotiateLoaderICDInterfaceVersion`
  - `vk_icdGetPhysicalDeviceProcAddr`
  - `vk_icdEnumerateAdapterPhysicalDevices` (Windows sorting path)
- Direct loading extension: `VK_LUNARG_direct_driver_loading`.
- Manifest schema fields: `file_format_version`, `ICD.library_path`, `api_version`, optional `library_arch`, `is_portability_driver`.

**Dependencies**
- Cross-links to architecture, layer filtering semantics, and platform runtime behavior.
- Depends on `include/vulkan/vk_icd.h` conventions (`ICD_LOADER_MAGIC`, surface structs).
- Interacts with Vulkan core/extension APIs and WSI extension set.

**Integration Role**
- Core integration spec between loader and ICD-style drivers across Windows/Linux/macOS (plus Android differences).
- Defines compatibility behavior across interface versions 0–7, including legacy/modern negotiation paths.
- Explains mixed-driver extension handling, extension emulation expectations, and dispatch/table object layout constraints.

**Risks / Footguns**
- Incorrect manifest (`library_path`, bitness, stale uninstall artifacts) causes silent/non-obvious driver exclusion.
- Missing or wrong interface negotiation leads to driver rejection.
- Failing to provide physical-device proc resolution for unknown physical-device commands can cause crashes (misclassified as `VkDevice` calls).
- Elevated privilege mode suppresses env-based overrides; test matrix must include privileged/non-privileged paths.
- Version 5 semantics around `VK_ERROR_INCOMPATIBLE_DRIVER` can be mishandled by older driver logic.

**Study Notes**
- High-priority learning areas:
  1. Driver manifest correctness and search order per OS
  2. Interface negotiation lifecycle and fallback behavior
  3. Unknown extension handling (`vk_icdGetPhysicalDeviceProcAddr`)
  4. WSI surface ownership model (loader-managed vs driver-managed)
- Policy tables (`LDP_DRIVER_*`, `LDP_LOADER_*`) are effectively compliance checklists.

---

## `sources/graphics/vulkan-loader/docs/LoaderInterfaceArchitecture.md`

**Purpose**
- Top-level architecture map for loader/layer/driver/application interactions, shared terminology, and global environment-variable semantics.

**Important Symbols / Configuration**
- Core conceptual primitives:
  - Instance vs Device separation
  - Dispatch tables
  - Trampolines and terminators
- Security/elevation caveats: sensitive vars ignored when elevated (e.g., `VK_DRIVER_FILES`, layer path vars, XDG overrides).
- Central env-var catalog (active + deprecated), including newer filters:
  - `VK_LOADER_DEVICE_ID_FILTER`
  - `VK_LOADER_VENDOR_ID_FILTER`
  - `VK_LOADER_DRIVER_ID_FILTER`
  - `VK_LOADER_DISABLE_DYNAMIC_LIBRARY_UNLOADING`

**Dependencies**
- Acts as index/root for:
  - `LoaderApplicationInterface.md`
  - `LoaderLayerInterface.md`
  - `LoaderDriverInterface.md`
  - `LoaderDebugging.md`
- References Vulkan SDK tooling (`VkConfig`) and loader outputs/paths.

**Integration Role**
- Provides shared mental model used by all other docs.
- Defines cross-cutting filter behavior semantics (glob style, case-insensitive, priority ordering, comma lists), preventing inconsistent interpretation across layer/driver filters.
- Serves as canonical quick-reference for debug/runtime environment controls.

**Risks / Footguns**
- Misunderstanding instance/device call-chain distinction leads to wrong function loading strategy and performance/debug issues.
- Elevated privilege caveats can invalidate expected env-driven behavior in production/sandboxed contexts.
- Deprecated vars (`VK_ICD_FILENAMES`, `VK_INSTANCE_LAYERS`) still work, which can hide migration debt and create mixed behavior across environments.
- Some filter docs are broad; careless combinations can unintentionally hide all devices/drivers/layers.

**Study Notes**
- Treat as “map + glossary + env reference,” then dive into per-interface docs for implementation details.
- The env-var table is the fastest way to build a reproducible Vulkan runtime debugging checklist across platforms.

