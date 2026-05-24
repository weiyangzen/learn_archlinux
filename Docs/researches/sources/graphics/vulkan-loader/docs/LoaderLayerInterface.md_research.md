# Research: sources/graphics/vulkan-loader/docs/LoaderLayerInterface.md

Source group: `group-021903-d97c243f79eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-loader/docs/LoaderLayerInterface.md`

**Purpose**
- Canonical contract between Vulkan loader and layers: discovery, activation, interface negotiation, call-chain wiring, manifest schema, and conformance policy.
- Defines cross-platform behavior and edge-case handling (unknown extensions, meta-layers, pre-instance interception, elevated privilege behavior).

**Important Symbols / Configuration**
- Core interface entrypoints:
  - `vkNegotiateLoaderLayerInterfaceVersion`
  - `vkGetInstanceProcAddr`, `vkGetDeviceProcAddr`
  - `vk_layerGetPhysicalDeviceProcAddr` (critical for unknown physical-device extension routing)
- Key structs/types (from `vk_layer.h`):
  - `VkNegotiateLayerInterface`
  - `VkLayerInstanceCreateInfo`, `VkLayerDeviceCreateInfo`
  - `VkLayerInstanceLink`, `VkLayerDeviceLink`
  - Dispatch tables (`VkLayerInstanceDispatchTable`, `VkLayerDispatchTable`)
- Discovery/config controls:
  - Search paths/registries per OS
  - Env vars: `VK_LAYER_PATH`, `VK_ADD_LAYER_PATH`, `VK_IMPLICIT_LAYER_PATH`, `VK_ADD_IMPLICIT_LAYER_PATH`
  - Layer filters: `VK_LOADER_LAYERS_ENABLE`, `VK_LOADER_LAYERS_DISABLE`, `VK_LOADER_LAYERS_ALLOW`, `VK_INSTANCE_LAYERS`
- Manifest keys of high impact:
  - `file_format_version`, `layer`/`layers`, `name`, `library_path`, `component_layers`
  - `enable_environment`/`disable_environment` (implicit layers)
  - `pre_instance_functions`, `library_arch`, `functions`

**Dependencies**
- Normatively tied to:
  - `LoaderInterfaceArchitecture.md`
  - `LoaderApplicationInterface.md`
  - `include/vulkan/vk_layer.h`
  - `include/vulkan/vk_dispatch_table_helper.h`
- OS dependencies:
  - Windows registry + PnP device class keys
  - Linux/macOS/Fuchsia path conventions and environment handling
- External tools/workflows:
  - VkConfig / VulkanTools meta-layer workflows (`VK_LAYER_LUNARG_override`)

**Integration Role**
- Serves as behavioral spec for loader codepaths and for third-party layer authors.
- Bridges discovery metadata (JSON manifests) with runtime chain construction (`vkCreateInstance` / `vkCreateDevice` link advancement and dispatch init).
- Encodes compatibility policy (LLP_LAYER_* and LLP_LOADER_*) that can guide validation/linting and regression tests.

**Risks / Failure Modes**
- Chain-link mishandling in `VkLayer*CreateInfo` can corrupt call chains/crash.
- Missing/incorrect `vk_layerGetPhysicalDeviceProcAddr` can misclassify unknown commands and cause `VkPhysicalDevice` vs `VkDevice` dispatch corruption.
- Object wrapping without complete extension coverage can cause undefined behavior.
- Duplicate layer names and nondeterministic directory iteration (`readdir`) can make activation order surprising.
- Security-sensitive path/env handling under elevated privileges; violating rules may allow unsafe binary injection.
- Meta-layer dependency/version mismatches disable layer unexpectedly.

**Study Notes**
- Treat this as spec-of-record for loader/layer ABI expectations and platform-specific search behavior.
- Cross-check implementation against policy tables (`LLP_*`) for test coverage gaps.
- Pay special attention to:
  - interface v2 negotiation flow,
  - unknown physical-device extension routing,
  - override meta-layer precedence and path replacement semantics,
  - manifest-version feature gates (1.1.2 pre-instance, 1.2.1 `library_arch`).

---

## `sources/graphics/vulkan-loader/docs/LoaderSettingsFile.md`

**Purpose**
- Introduces a JSON-based Loader Settings File intended to replace ad-hoc debug environment variables with centralized developer tooling control.
- Targeted controls include layer loading/ordering, logging, and driver availability.

**Important Symbols / Configuration**
- File name and container:
  - `vk_loader_settings.json`
  - top-level fields shown: `file_format_version`, `settings`
- Discovery locations:
  - Windows registry: `HKCU/HKLM\SOFTWARE\Khronos\Vulkan\LoaderSettings` (DWORD value name is path to settings file)
  - Unix-like paths: `$HOME/.local/share/vulkan/loader_settings.d/`, `$XDG_DATA_HOME/vulkan/loader_settings.d/`, `/etc/vulkan/loader_settings.d/`
- Elevated privilege behavior:
  - Windows: ignore HKCU source
  - Unix-like: secure querying for `$HOME` and `$XDG_DATA_HOME`

**Dependencies**
- Depends on loader platform discovery plumbing (registry/path scanning).
- Conceptually depends on existing layer/ICD manifest mechanisms (settings file may point to manifest paths).
- Intended integration with “Developer Control Panels” (e.g., Vulkan Configurator workflow).

**Integration Role**
- Appears to be a newer/early spec surface for persistent loader configuration external to process env vars.
- Sits above manifest discovery and likely influences effective layer/driver selection pipeline.

**Risks / Gaps**
- Document is incomplete: Per-application section, file format details, fields table, and behavior section are largely empty.
- High ambiguity risk for implementers/test authors until schema and precedence rules are fully defined.
- Potential conflict surface with existing env-var controls and elevated-privilege restrictions is not yet fully specified.

**Study Notes**
- Treat as draft/placeholder documentation, not sufficient as sole implementation reference.
- Next research targets should be actual loader source and JSON schema/parsing code for `vk_loader_settings.json` to recover real behavior and precedence.
- Verify whether `file_format_version: 1.0.1` is implemented or only documented.

