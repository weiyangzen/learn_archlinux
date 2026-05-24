# Research: sources/multimedia/sof/src/include/sof/audio/module_adapter/iadk/processing_module_factory_interface.h

Source group: `group-025883-352cde471f99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/iadk/adsp_stddef.h`
- Purpose: common IADK adapter baseline types/includes; bridges logging types and placement-new support.
- Important symbols/config: `AdspLogPriority`, `log_priority_e`, `AdspLogHandle`, C++ `intel_adsp::ModulePlaceholder`, placement `operator new(size_t, ModulePlaceholder*)`.
- Dependencies: `<module/module/logger.h>`, RTOS string headers, optional Zephyr util macros under `__ZEPHYR__`.
- Integration role: foundational header used by higher IADK C++ interfaces for type compatibility with SOF/module logger.
- Risks: placement `new` returns raw placeholder without checks; lifetime/size correctness is enforced elsewhere only.
- Study notes: this is mostly ABI/glue; track it when debugging module instantiation or logger handle type mismatches.

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/iadk/api_version.h`
- Purpose: defines IADK adapter API versioning and adapter-private buffer contract.
- Important symbols/config: `IADK_MODULE_API_{MAJOR,MIDDLE,MINOR}`, `IADK_MODULE_API_CURRENT_VERSION`, `IADK_MODULE_PASS_BUFFER_SIZE` (`320`).
- Dependencies: `MODULE_API_VERSION_ENCODE` from `<module/module/api_ver.h>`.
- Integration role: compile-time compatibility gate between SOF adapter and IADK headers; buffer size ties directly to `ModuleHandle` reserved area.
- Risks: changing `IADK_MODULE_PASS_BUFFER_SIZE` or version constants breaks binary/layout assumptions.
- Study notes: verify these constants first when bringing newer IADK drops or diagnosing adapter size asserts.

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/iadk/fixed_array.h`
- Purpose: lightweight non-owning fixed-length array facade with runtime length.
- Important symbols/config: template `intel_adsp::FixedArray<VALUE>`, methods `GetValue`, `operator[]`, `GetLength`, `Copy`.
- Dependencies: `<stddef.h>` and external `MIN` macro expectation.
- Integration role: used by settings APIs to expose typed arrays without ownership transfer.
- Risks: no bounds checks on index; `Copy` loop uses `int` vs `size_t`; depends on `MIN` availability from external headers.
- Study notes: treat as unsafe low-level view; callers must validate length before access.

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/iadk/iadk_module_adapter.h`
- Purpose: declares C++ adapter class converting `ProcessingModuleInterface` modules into SOF `ModuleInstance` behavior plus C wrappers.
- Important symbols/config: `dsp_fw::IadkModuleAdapter`, lifecycle methods (`Init/Prepare/Process/Reset/Free`), config methods (`SetConfiguration/GetConfiguration`), processing mode setters/getters, `STATIC_ASSERT(sizeof(IadkModuleAdapter) <= IADK_MODULE_PASS_BUFFER_SIZE, ...)`, C wrappers `iadk_wrapper_*`.
- Dependencies: IADK interfaces, SOF module interface types (`sof_source`, `sof_sink`, fragment enums), API version header.
- Integration role: key boundary between C SOF pipeline/codec_adapter and C++ IADK modules.
- Risks: strict size/layout contract; C/C++ ABI boundary around enums/references/pointers; fragmented config handling correctness is critical.
- Study notes: primary header for tracing call flow from SOF component ops into module methods.

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/iadk/module_initial_settings.h`
- Purpose: typed access model for module INIT settings from heterogeneous key-value items.
- Important symbols/config: key enum `ModuleInitialSettingsKey` (`LEGACY_STRUCT`, `IN_PINS_FORMAT`, `OUT_PINS_FORMAT`), template mapper `ModuleInitialSettingsItem<KEY>`, interface `ModuleInitialSettingsInterface::GetUntypedItem`, wrapper class `ModuleInitialSettings`, non-copyable nested `Array<VALUE>`.
- Dependencies: IPC4 base config structs, `FixedArray`, `adsp_stddef`.
- Integration role: decouples module code from raw IPC blob parsing while preserving typed pin-format access.
- Risks: uses reinterpret_cast from untyped memory; lifetime-sensitive non-owning views; deprecated legacy struct still present.
- Study notes: understand template specializations at file end; they define actual type mapping per key.

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/iadk/module_initial_settings_concrete.h`
- Purpose: concrete parser/accessor for INIT_INSTANCE IPC payload into `ModuleInitialSettingsInterface`.
- Important symbols/config: packed `BaseModuleCfgExt` (pin counts + arrays), `ModuleInitialSettingsConcrete`, `DeduceBaseModuleCfgExt`, `IsParsable`, `GetBaseModuleCfg`, `GetBaseModuleCfgExt`, fallback union `tmp_cfg_ext_`.
- Dependencies: `module_initial_settings.h`, `utilities/array.h` (`DwordArray`), compiler attributes, IPC4 pin structs.
- Integration role: converts raw IPC message to data consumed by module factory/create path.
- Risks: packed/variable-like struct with `input_pins[1]/output_pins[1]`; parser correctness and alignment assumptions are fragile; fallback synthesized config can diverge from real message semantics.
- Study notes: inspect implementation for bounds checks and how `nb_input_pins/nb_output_pins` are validated against max 8.

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/iadk/processing_module_factory_interface.h`
- Purpose: contract for module factory creation and prerequisite declaration.
- Important symbols/config: `PinEndpoint`, `FwdEvent`, `IoPinsInfo`, `ProcessingModuleFactoryInterface::ErrorCode` (`INVALID_IBS/OBS/CPC/SETTINGS`), `GetPrerequisites`, `Create`.
- Dependencies: module interface, system agent interface, prerequisites, initial settings.
- Integration role: entry point implemented by loadable modules so ADSP/SOF can instantiate and wire pins/events/memory pools.
- Risks: factory must provide valid pin endpoint arrays and memory pool sizing; bad prerequisites propagate to runtime failures.
- Study notes: `Create` is central for placement-new into system placeholder and exposing IO topology.

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/iadk/processing_module_interface.h`
- Purpose: core runtime interface modules implement for processing, control, and config exchange.
- Important symbols/config: `ProcessingMode`, `InputStreamBuffer`, `OutputStreamBuffer`, `ConfigurationFragmentPosition`, `ProcessingModuleInterface` virtual API (`Init/Delete/Process/Reset/Set/GetProcessingMode/Set/GetConfiguration`), nested `ErrorCode`, `DetectorModuleInterface` extension (`GetState`, `GetIdlePeriod`, `OnStreamState`).
- Dependencies: `system_error.h`, std integer/size types.
- Integration role: definitive ABI-like behavioral contract between module logic and adapter/system.
- Risks: heavy reliance on caller/callee conventions (buffer sizes, fragment semantics, response limits); no built-in safety checks; wrong fragment handling can corrupt config state.
- Study notes: this header encodes protocol rules in comments; treat comments as required contract, not optional guidance.

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/iadk/processing_module_prerequisites.h`
- Purpose: describes creation-time module prerequisites (alignment and pin/event counts).
- Important symbols/config: `StreamBufferAlignment` wrapper (`_4_BYTES`, `_8_BYTES`), `ProcessingModulePrerequisites` fields (`stream_buffer_alignment`, `input_pins_count`, `output_pins_count`, `event_count`).
- Dependencies: standard integer/size headers.
- Integration role: used by factory/system handshake before allocation/wiring.
- Risks: alignment encoded as small integral wrapper; invalid values possible via explicit constructor.
- Study notes: simple data-contract header; useful for validating module factory declarations.

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/iadk/system_agent.h`
- Purpose: concrete system mediator for module registration and startup orchestration.
- Important symbols/config: `intel_adsp::system::SystemAgent` implementing `SystemAgentInterface`, two `CheckIn` overloads, `GetSystemService`, `GetLogHandle`, C entry `system_agent_start`, extensive call-stack documentation.
- Dependencies: factory interface, system service, module/system types.
- Integration role: bridges loader/module entrypoint/factory creation and instantiates `IadkModuleAdapter` into module handle buffer.
- Risks: complex multi-step initialization sequence; fragile if placeholder size/address or instance mapping is wrong; heavy reinterpret_cast use for service/log handles.
- Study notes: the documented 7-step flow is key for debugging module load failures and adapter pointer handoff.

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/iadk/system_agent_interface.h`
- Purpose: abstract mediator API exposed to loadable modules/factories.
- Important symbols/config: forward declarations for module types, `SystemAgentInterface::ErrorCode::MODULE_CREATION_FAILURE`, virtual methods `CheckIn` (module), `CheckIn` (factory), `GetSystemService`, `GetLogHandle`, and extended `SystemAgentInterface2::CheckInDetector`.
- Dependencies: `system_service.h`, `system_error.h`, std types.
- Integration role: stable interface boundary for module registration independent of concrete `SystemAgent`.
- Risks: overloaded `CheckIn` signatures are easy to misuse; relies on opaque pointers and external lifetime guarantees.
- Study notes: read alongside `system_agent.h` to map abstract API to concrete behavior.

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/iadk/system_error.h`
- Purpose: common error-code wrapper and enum mapping to ADSP error constants.
- Important symbols/config: `intel_adsp::ErrorCode` with `Type=int`, enum (`NO_ERROR`, `INVALID_PARAMETERS`, `BUSY`, `FATAL_FAILURE`), conversion/comparison operators.
- Dependencies: `<module/iadk/adsp_error_code.h>`.
- Integration role: base error type inherited by other interfaces’ nested error types.
- Risks: implicit conversions can hide type mistakes; mutable protected `Value()` enables derived classes to modify raw code directly.
- Study notes: foundational for all interface error enums; check numeric ranges when extending custom errors.

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/iadk/system_service.h`
- Purpose: C/C++ bridge for system service type exposure.
- Important symbols/config: `typedef struct system_service AdspSystemService;`, C++ alias wrapper `struct SystemService : public AdspSystemService {}`; clang diagnostic guards for extern-C compatibility warning.
- Dependencies: `adsp_stddef.h`, ADSP error header, `native_system_service.h`.
- Integration role: gives C++ module code access to C-defined system service layout.
- Risks: inherits from C struct for type aliasing; ABI/layout stability depends on underlying `system_service`.
- Study notes: minimal header but central for service-function access through `SystemAgentInterface::GetSystemService()`.

