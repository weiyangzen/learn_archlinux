# Research: sources/multimedia/sof/src/include/module/module/system_service.h

Source group: `group-025864-306a93f9df77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/include/module/module/api_ver.h`
- Purpose: Defines the SOF loadable-module API version encoding and the build-info structure embedded into module binaries.
- Important symbols/configuration: `MODULE_API_VERSION_ENCODE(a,b,c)` packs 3x10-bit version fields into `uint32_t`; `SOF_MODULE_API_BUILD_INFO_FORMAT` is `0x80000000`; current version is `5.0.1` via `SOF_MODULE_API_{MAJOR,MIDDLE,MINOR}_VERSION`; `union sof_module_api_version` exposes packed/full views.
- Integration role: `DECLARE_LOADABLE_MODULE_API_VERSION(name)` emits `struct sof_module_api_build_info` into `.buildinfo` section so loader/runtime can verify compatibility.
- Dependencies: `<stdint.h>` only; consumed by module build/link flow and SOF loader-side parsing.
- Risks: Comment says “Api version 5.0.0” while constants define `5.0.1` (documentation drift risk); bitfield layout can be compiler/ABI-sensitive if reused across incompatible toolchains.
- Study notes: Pay attention to section naming conventions (`.buildinfo`) and how loader discovers/parses this metadata.

## `sources/multimedia/sof/src/include/module/module/base.h`
- Purpose: Core data structures shared between module code and module-adapter/runtime code (`processing_module`, `module_data`, config containers).
- Important symbols/configuration: `module_get_private_data`/`module_set_private_data`; `module_ext_init_data` (IPC payload pointers valid only during `init()`); `module_config` with IPC4-specific fields under `#if CONFIG_IPC_MAJOR_4`; `enum module_processing_type`.
- Integration role: `struct processing_module` is the primary handle passed into module callbacks from `module_interface`; it carries module-private state plus runtime pipeline context.
- Dependencies: `interface.h`, `../ipc4/base-config.h`, C std headers; internal fields gated by `SOF_MODULE_API_PRIVATE`; optional userspace fields under `CONFIG_USERSPACE`.
- Risks: Header mixes public module-facing and SOF-internal fields (explicitly marked temporary), so ABI/API boundary is fragile; many fields are conditionally compiled, increasing config-specific behavior divergence.
- Study notes: The long `dp_startup_delay` comment documents critical DP-vs-LL timing semantics; understanding this is key for underrun debugging.

## `sources/multimedia/sof/src/include/module/module/interface.h`
- Purpose: Defines the module callback contract (`struct module_interface`) and related config/data enums/structures.
- Important symbols/configuration: fragment enums (`module_cfg_fragment_position`), processing mode enum, stream buffer structs, `union config_param_id_data` (16-bit value + 14-bit id packing), full callback table in `struct module_interface`.
- Integration role: Module implementations provide this vtable; module adapter/pipeline runtime invokes lifecycle/config/process/bind/trigger hooks.
- Dependencies: Forward declarations for `processing_module`, `sof_source`, `sof_sink`, `bind_info`; `SOF_MODULE_API_PRIVATE` enables extra endpoint-only ops.
- Risks: Exactly one processing path is expected (`process` vs deprecated `process_audio_stream`/`process_raw_data`); `trigger` may run in LL context, so slow operations can cause realtime impact.
- Study notes: “deprecated” paths remain present for compatibility; migration toward direct module API/pipeline model is implied by comments.

## `sources/multimedia/sof/src/include/module/module/llext.h`
- Purpose: Convenience macros for declaring LLEXT module manifests and embedding module API build-info for loadable extensions.
- Important symbols/configuration: `SOF_LLEXT_MODULE_MANIFEST(...)`, `SOF_LLEXT_AUX_MANIFEST(...)`, and `SOF_LLEXT_BUILDINFO` (emits `.mod_buildinfo` object with current API version).
- Integration role: Used by loadable module sources to generate manifest entries consumed by SOF manifest/loader logic.
- Dependencies: Assumes manifest struct/types (`.module`, `SOF_MAN_MOD_TYPE_*`) and attributes (`__section`, `__used`) are defined in included build context.
- Risks: `entry` is cast to `uint32_t`, which assumes 32-bit entry-point representation; section name differs from `api_ver.h` macro (`.mod_buildinfo` vs `.buildinfo`), so tooling must handle both conventions.
- Study notes: Compare this with generic `api_ver.h` macros to understand legacy/new metadata section usage.

## `sources/multimedia/sof/src/include/module/module/logger.h`
- Purpose: Declares logging priority levels and opaque log-sender handle type for module logging APIs.
- Important symbols/configuration: `enum log_priority` from `L_CRITICAL` through `L_DEBUG`, plus sentinel `L_MAX`; forward declaration `struct log_handle`.
- Integration role: Consumed by `system_service.log_message()` API; modules pass priority and handle, without direct log-handle internals.
- Dependencies: None besides consumers including this header.
- Risks: Enum ordering defines implicit priority mapping; changing order/value would break log interpretation compatibility.
- Study notes: Opaque `log_handle` enforces logging through service API rather than direct struct access.

## `sources/multimedia/sof/src/include/module/module/system_service.h`
- Purpose: Defines the ADSP-provided system-service interface (vtable) available to modules: logging, safe memory ops, notifications, and extension interface lookup.
- Important symbols/configuration: `RESTRICT` macro for Xtensa; `notification_params`, `module_event_notification`; enums for notification targets/types and extended `interface_id`s; `struct system_service` function pointers.
- Integration role: Acts as host/runtime service boundary for modules, especially IADK-style modules needing platform services beyond DSP algorithm code.
- Dependencies: `logger.h`, `../iadk/adsp_error_code.h`, C std headers; opaque `notification_handle` and `system_service_iface`.
- Risks: API is function-pointer based, so null/mismatched implementations at runtime are failure points; payload size/offset handling in notifications is error-prone; target/type enums are protocol-coupled to FW/IPC definitions.
- Study notes: `get_interface()` indicates extensible subsystem-specific APIs (e.g., inference, SDCA, KPB); useful entry point when mapping module-to-platform capability dependencies.

