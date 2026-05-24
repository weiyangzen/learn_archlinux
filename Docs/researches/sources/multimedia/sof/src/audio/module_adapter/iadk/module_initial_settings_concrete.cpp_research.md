# Research: sources/multimedia/sof/src/audio/module_adapter/iadk/module_initial_settings_concrete.cpp

Source group: `group-025773-c20232c0181b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/audio/module_adapter/iadk/README.md`

- **Purpose**: Describes the IADK adapter layer that lets SOF’s C-style `module_adapter` host external C++ IADK processing modules (`ProcessingModuleInterface`) without changing third-party binaries.
- **Important symbols/configuration**: `IadkModuleAdapter`, `ProcessingModuleInterface`, `system_agent_start()`, `create_instance`, `ModuleInitialSettingsConcrete`, `InputStreamBuffer`/`OutputStreamBuffer`.
- **Dependencies**: SOF module adapter pipeline APIs (`source_get_data`, `sink_get_buffer`, release/commit APIs), IADK class interface, dynamic module entrypoint contract.
- **Integration role**: Defines lifecycle and dataflow boundaries:
  - init path via IPC `INIT_INSTANCE` -> System Agent -> factory/create -> adapter check-in
  - process path via SOF buffer abstractions -> IADK stream buffers -> module `Process()`
- **Risks**: Adapter correctness is tightly coupled to ABI/contract assumptions (IPC blob layout, pin counts, stream buffer size/consumption semantics).
- **Study notes**: Good map of architecture and control flow; use it as the index before reading `system_agent.cpp` and `module_initial_settings_concrete.cpp`.

---

### FILE: `sources/multimedia/sof/src/audio/module_adapter/iadk/iadk_module_adapter.cpp`

- **Purpose**: Implements the C++ adapter and C wrappers that bridge SOF module callbacks to IADK `ProcessingModuleInterface` methods.
- **Important symbols/configuration**:
  - Adapter methods: `IadkModuleAdapter_Init/Prepare/Process/SetConfiguration/GetConfiguration/Reset/Free`
  - C wrappers: `iadk_wrapper_*` exported for SOF C callback tables
  - Placement `operator new` overloads for `InputStreamBuffer` and `OutputStreamBuffer`
  - Compile-time pin limits: `INPUT_PIN_COUNT`, `OUTPUT_PIN_COUNT`
- **Dependencies**: `source_api.h`, `sink_api.h`, IADK types (`InputStreamBuffer`, `OutputStreamBuffer`, `ConfigurationFragmentPosition`, `ProcessingMode`), errno (`-ENODATA` mapping).
- **Integration role**: Core runtime bridge in processing path:
  - pulls available source bytes and free sink space
  - wraps buffers into IADK stream objects
  - calls `processing_module_.Process(...)`
  - releases/commits consumed/produced sizes back to SOF queues
- **Risks**:
  - No local bounds check against `INPUT_PIN_COUNT`/`OUTPUT_PIN_COUNT` in `Process`; relies on upstream correctness.
  - On early return during source/sink acquisition, previously acquired buffers are not explicitly unwound in this function.
  - Non-zero IADK `Process()` return is collapsed to `-ENODATA`, which may lose specific error meaning.
- **Study notes**: This file is the operational glue layer; behavior of consumption/production sizes is critical for underrun/overrun and pipeline stability.

---

### FILE: `sources/multimedia/sof/src/audio/module_adapter/iadk/module_initial_settings_concrete.cpp`

- **Purpose**: Parses `INIT_INSTANCE` IPC payloads into module initial settings, supporting both legacy (`BaseModuleCfg` only) and compound (`BaseModuleCfg` + `BaseModuleCfgExt` + pin formats) forms.
- **Important symbols/configuration**:
  - `ModuleInitialSettingsConcrete::ModuleInitialSettingsConcrete`
  - `DeduceBaseModuleCfgExt(in_pins_count, out_pins_count)`
  - `GetUntypedItem(key, length)`
  - `CompoundCfg` layout and size checks
  - `#pragma pack(4)` documents required packing intent
- **Dependencies**: IADK config structs (`BaseModuleCfg`, `BaseModuleCfgExt`, `InputPinFormat`, `OutputPinFormat`, `AudioFormat`), `DwordArray`, secure copy `memcpy_s`.
- **Integration role**: Normalizes host IPC config into a structure the factory can consume during System Agent creation, including synthetic `BaseModuleCfgExt` when missing.
- **Risks**:
  - Message size validation is strict equality; any tolerated extensions would currently fail parsing.
  - Computed size uses `nb_output_pins * sizeof(InputPinFormat)` (not `OutputPinFormat`), which is suspicious and worth verification.
  - `GetUntypedItem` assumes `cfg_ext_` exists for pin-format keys; safe only if `DeduceBaseModuleCfgExt` has already been called.
- **Study notes**: This is the key compatibility shim between old/new init payload formats and pin metadata inference.

---

### FILE: `sources/multimedia/sof/src/audio/module_adapter/iadk/system_agent.cpp`

- **Purpose**: Registers and orchestrates dynamic IADK module instantiation in SOF via a System Agent and factory-based creation flow.
- **Important symbols/configuration**:
  - `SystemAgent` fields: module/core/instance/log handles, `module_handle_`, `module_size_`
  - `SystemAgent::CheckIn(...)` overloads (module + factory paths)
  - `AdspSystemService system_service_` function table binding to native service shims
  - `system_agent_start(...)` and `create_instance_f` entrypoint contract
  - Placement `operator new` for `ModuleHandle`
- **Dependencies**: IADK system interfaces (`system_service.h`, `system_agent_interface.h`), SOF native service adapters, `ModuleInitialSettingsConcrete`, `IadkModuleAdapter`.
- **Integration role**: Entry bridge from SOF loader/IPC into third-party module binary:
  - validates prerequisite pin counts (including hungry-RT-sink workaround)
  - derives/extents init settings
  - asks module factory to create/check-in adapter
  - returns opaque adapter pointer to SOF
- **Risks**:
  - Returns `-1` for pin-count validation failure without richer diagnostics.
  - `reinterpret_cast`-heavy handoff (`obfuscated_*` pointers) increases ABI fragility and debugging difficulty.
  - Explicit extra `Init()` call on module placeholder after `Create()` may duplicate init depending on factory behavior (needs contract confirmation).
- **Study notes**: This file defines the lifecycle contract boundary with external binary modules; pairing it with README sequence diagrams gives a complete creation-path model.

