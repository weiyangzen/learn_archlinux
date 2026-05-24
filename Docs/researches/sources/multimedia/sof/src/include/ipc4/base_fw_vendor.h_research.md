# Research: sources/multimedia/sof/src/include/ipc4/base_fw_vendor.h

Source group: `group-025857-c779e7f7a3ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/include/ipc4/aec.h`
- **Purpose:** IPC4 AEC module config ABI wrapper.
- **Key symbols/config:** `struct sof_ipc4_aec_config` (`base_cfg`, `reference_fmt`, `output_fmt`, `cpc_low_power_mode`), `IPC4_AEC_SET_EXT_FMT`.
- **Dependencies/integration:** Uses IPC4 base/audio format types from [`base-config.h`]; consumed by module init/large-config flows.
- **Risks:** ABI is packed/bitfield-oriented and explicitly non-portable; host/FW struct drift will break compatibility.
- **Study notes:** Track where `IPC4_AEC_SET_EXT_FMT` is handled to understand runtime reformat behavior.

### `sources/multimedia/sof/src/include/ipc4/alh.h`
- **Purpose:** ALH/SoundWire gateway addressing and multi-gateway config ABI.
- **Key symbols/config:** `IPC4_ALH_DAI_INDEX_OFFSET`, `IPC4_ALH_DAI_INDEX(x)`, `IPC4_ALH_MULTI_GTW_BASE`, `is_multi_gateway()`, `ipc4_alh_multi_gtw_cfg`, `sof_alh_configuration_blob`, `get_alh_config_size()`.
- **Dependencies/integration:** Depends on `gateway.h` node IDs/attributes and SoC Kconfig branches for DAI index math.
- **Risks:** `count` must be bounded by `IPC4_ALH_MAX_NUMBER_OF_GTW`; bad `count` can overrun variable-sized payload interpretation.
- **Study notes:** Verify all call sites validate `count` before using `get_alh_config_size()`.

### `sources/multimedia/sof/src/include/ipc4/ams_helpers.h`
- **Purpose:** Helper API declarations for AMS producer/consumer registration and payload prep.
- **Key symbols/config:** `ams_helper_register_*`, `ams_helper_unregister_*`, `ams_helper_prepare_payload`; gated by `CONFIG_AMS`.
- **Dependencies/integration:** Depends on `sof/lib/ams.h`, `ams_msg.h`, `comp_dev`; connects components to AMS message bus.
- **Risks:** APIs disappear when `CONFIG_AMS` is off; callers must be guarded or compile-path-safe.
- **Study notes:** Trace UUID lifecycle (`ams_uuid_id`) to confirm registration/unregistration pairing.

### `sources/multimedia/sof/src/include/ipc4/base-config.h`
- **Purpose:** Bridge between IPC4 base/audio format structs and SOF runtime stream/buffer/source/sink formats.
- **Key symbols/config:** `ipc4_base_module_cfg_to_stream_params`, `ipc4_audio_format_to_stream_params`, `ipc4_update_{buffer,source,sink}_format`.
- **Dependencies/integration:** Pulls core IPC4 types from `module/ipc4/base-config.h`; used by module/gateway setup paths.
- **Risks:** Header is declaration-only; correctness depends on implementation parity with IPC4 format semantics.
- **Study notes:** Review implementations for channel map/sample-container edge cases.

### `sources/multimedia/sof/src/include/ipc4/base_fw.h`
- **Purpose:** Main IPC4 BaseFW command/parameter ABI and payload structures.
- **Key symbols/config:** Large enums (`ipc4_basefw_params`, `ipc4_fw_config_params`, `ipc4_hw_config_params`), limits (`IPC4_MAX_*`), payload structs for perf/time/resource/scheduler/library/logging.
- **Dependencies/integration:** Central contract for host-driver `<->` firmware global control, discovery, telemetry, power, and diagnostics.
- **Risks:** Extensive bitfields/flexible arrays/packed structs are brittle across compilers and versions; many IDs are externally fixed.
- **Study notes:** Keep a cross-reference map: param ID -> handler -> payload struct -> notification/response path.

### `sources/multimedia/sof/src/include/ipc4/base_fw_vendor.h`
- **Purpose:** Vendor extension hooks for BaseFW config/modules/DMA control.
- **Key symbols/config:** `basefw_vendor_*` APIs; Intel-specific implementation under `CONFIG_IPC4_BASE_FW_INTEL`; inline stubs otherwise.
- **Dependencies/integration:** Called by generic base_fw code when parameter handling is vendor-specific.
- **Risks:** Non-Intel stubs return `IPC4_UNKNOWN_MESSAGE_TYPE` for some ops; callers must handle gracefully. Include-order dependency for status constants is implicit.
- **Study notes:** Identify which param IDs are delegated to vendor hooks vs generic handlers.

### `sources/multimedia/sof/src/include/ipc4/detect_test.h`
- **Purpose:** Parameter IDs for Detect Test / keyword model test module.
- **Key symbols/config:** `IPC4_DETECT_TEST_SET_MODEL_BLOB`, `...SET_CONFIG`, `...GET_CONFIG`.
- **Dependencies/integration:** Used by module LARGE_CONFIG set/get flows.
- **Risks:** IDs start at `1` and are protocol-visible; renumbering breaks host tooling.
- **Study notes:** Confirm struct layout for `sof_detect_test_config` in corresponding module headers/implementation.

### `sources/multimedia/sof/src/include/ipc4/dmic.h`
- **Purpose:** IPC4 DMIC gateway/config blob ABI.
- **Key symbols/config:** `dmic_global_cfg`, `dmic_channel_cfg`, `dmic_fir_cfg`, `dmic_pdm_ctrl_cfg`, `dmic_config_blob`, `dmic_config_data`, gain-coefficient constants.
- **Dependencies/integration:** Combines `ipc4_gateway_attributes` with DMIC driver register programming fields.
- **Risks:** Multiple zero-length arrays and bitfields require strict serialization order; malformed blobs are high risk.
- **Study notes:** Validate parser assumptions for `channel_ctrl_mask`/`pdm_ctrl_mask` and FIR coefficient ownership (`reuse_fir_from_pdm`).

### `sources/multimedia/sof/src/include/ipc4/error_status.h`
- **Purpose:** Shared IPC4 status/error code namespace.
- **Key symbols/config:** `enum ipc4_status`, `IPC4_IXC_STATUS_BITS`, `IPC4_MAX_STATUS`.
- **Dependencies/integration:** Used in reply headers and return paths across module/global IPC handlers.
- **Risks:** Numeric values are ABI-stable; changing existing codes breaks host-side decoding.
- **Study notes:** Map common runtime failures (`*_INVALID_*`, gateway errors, module load errors) to emitting code paths.

### `sources/multimedia/sof/src/include/ipc4/fw_reg.h`
- **Purpose:** Mailbox “FW registers” shared-memory layout for host-visible runtime state.
- **Key symbols/config:** `ipc4_fw_registers` and sub-structs (`fsr`, `fps`, pipeline/peakvol/LLP slots), `IPC4_FW_REGS_ABI_VER`.
- **Dependencies/integration:** Consumed by host driver polling/telemetry for ROM/FW status, timing, pipeline offsets, and gateway LLP counters.
- **Risks:** Fixed-size slot arrays and packed alignment are ABI-critical; layout change requires ABI version coordination.
- **Study notes:** Check producers for slot index bounds (`*_MAX_*_SLOTS`) and correctness of SNDW+EVAD split.

### `sources/multimedia/sof/src/include/ipc4/gateway.h`
- **Purpose:** Generic IPC4 gateway addressing/types/attributes/config wrappers.
- **Key symbols/config:** `ipc4_connector_node_id` union, gateway class enum, `ipc4_gateway_attributes`, `ipc4_ipc_gateway_config_blob`, `ipc4_gateway_type`, `ipc4_direction_type`.
- **Dependencies/integration:** Base type layer reused by DMIC/SSP/ALH and module/gateway management code.
- **Risks:** Aliased enum values (ALH legacy vs SNDW) can confuse classification if code assumes uniqueness.
- **Study notes:** Track node-id encode/decode helpers and call-site assumptions around `v_index` meaning per gateway class.

### `sources/multimedia/sof/src/include/ipc4/handler.h`
- **Purpose:** Public entry points for IPC4 userspace message handling and compound-message synchronization.
- **Key symbols/config:** `ipc4_user_process_module_message`, `ipc4_user_process_glb_message`, `ipc_compound_*`, `ipc_wait_for_compound_msg`.
- **Dependencies/integration:** Ties IPC message dispatch to reply lifecycle and compound operation coordination.
- **Risks:** Header references `uint32_t`, `bool`, `struct ipc_msg` without local includes/forward decl for all types; relies on includer context.
- **Study notes:** Review compound pre/post/done semantics for race/timeout handling.

### `sources/multimedia/sof/src/include/ipc4/header.h`
- **Purpose:** Core IPC4 message header/request/reply definitions and control/notification payload helpers.
- **Key symbols/config:** `ipc4_message_request`, `ipc4_message_reply`, global message type enum, control param IDs (`200..202`), `sof_ipc4_control_msg_payload`, `sof_ipc4_notify_module_data`.
- **Dependencies/integration:** Fundamental wire format used by all IPC4 command paths.
- **Risks:** Bitfield layout portability and strict field-width semantics are critical; bad packing breaks host/FW interoperability.
- **Study notes:** Keep a decode cheat-sheet for `primary`/`extension` fields by message target/type.

### `sources/multimedia/sof/src/include/ipc4/kpb.h`
- **Purpose:** IPC4 KPB module config declarations.
- **Key symbols/config:** `ipc4_kpb_module_cfg` (base-only), `KP_BUF_CFG_FM_MODULE`, `KP_BUF_CLIENT_MIC_SELECT`.
- **Dependencies/integration:** Uses base module config and module large-config parameter IDs.
- **Risks:** Comments indicate ID compatibility constraints; IDs must remain stable.
- **Study notes:** Locate handlers for fast-mode and mic-select params to understand runtime behavior.

### `sources/multimedia/sof/src/include/ipc4/logging.h`
- **Purpose:** API surface for IPC4 log control.
- **Key symbols/config:** `SOF_IPC4_LOGGING_MTRACE_PAGE_SIZE`, `ipc4_logging_enable_logs()`, `ipc4_logging_shutdown()`.
- **Dependencies/integration:** Called from BaseFW `IPC4_ENABLE_LOGS` handling and FW shutdown flows.
- **Risks:** Header uses `bool`/`uint32_t` types without local includes; include-order sensitivity.
- **Study notes:** Check fragmentation semantics (`first_block`, `last_block`, `data_offset_or_size`) against base_fw logging payload definitions.

### `sources/multimedia/sof/src/include/ipc4/module.h`
- **Purpose:** IPC4 module-message ABI: lifecycle, config, large-config, bind/unbind, power state, library load.
- **Key symbols/config:** message type enum (`SOF_IPC4_MOD_*`), all module IPC structs, `VENDOR_CONFIG_PARAM`, `ipc4_extended_param_id`, ID helper macros (`IPC4_COMP_ID`, `IPC4_MOD_ID`, etc.).
- **Dependencies/integration:** Core contract for module instance management and inter-module graph wiring.
- **Risks:** Complex optional payload chaining in `ipc4_module_init_instance`; flexible-array parsing mistakes can corrupt state.
- **Study notes:** Build per-command field maps (required bits, payload presence, response struct) for easier debugging.

### `sources/multimedia/sof/src/include/ipc4/notification.h`
- **Purpose:** IPC4 notification types, event payloads, and send/helper declarations.
- **Key symbols/config:** notification/event/resource enums, `ipc4_notification_header`, voice/watchdog notifications, `ipc4_resource_event_data_notification`, send helper prototypes.
- **Dependencies/integration:** Used by runtime error/perf/resource reporting from FW to host.
- **Risks:** Event payload union is fixed-size and overloaded by event type; mismatch between `event_type` and payload interpretation is a common failure mode.
- **Study notes:** Trace notification mask update path (`ipc4_update_notification_mask`) and where each event is gated.

### `sources/multimedia/sof/src/include/ipc4/pipeline.h`
- **Purpose:** IPC4 pipeline management ABI (create/delete/state/query/context/chain DMA).
- **Key symbols/config:** `ipc4_pipeline_*` structs/enums, priorities/states, ext payload/object types, `ipc4_chain_dma`.
- **Dependencies/integration:** Drives task/module orchestration and stream-level state transitions.
- **Risks:** Multi-pipeline state change ordering is behaviorally important (documented in comments); wrong order can cause xruns/unstable transitions.
- **Study notes:** Confirm handlers honor `multi_ppl` + `sync_stop_start` semantics and report failing pipeline IDs correctly.

### `sources/multimedia/sof/src/include/ipc4/probe.h`
- **Purpose:** IPC4 probing/injection/extraction definitions and probe module config.
- **Key symbols/config:** probe op IDs (`IPC4_PROBE_MODULE_*`), `probe_dma`, `probe_point_id_t`, `probe_point`, `sof_ipc_probe_info_params`, `ipc4_probe_module_cfg`, `PROBE_LOGGING_BUFFER_ID`.
- **Dependencies/integration:** Supports runtime observability and injection via dedicated probe DMA/gateway paths.
- **Risks:** Tight bit allocations in `probe_point_id` (module/instance/type/index) and shared payload unions make validation essential.
- **Study notes:** Inspect how stream tags are allocated/returned for extraction vs injection.

### `sources/multimedia/sof/src/include/ipc4/ssp.h`
- **Purpose:** IPC4 SSP/I2S gateway configuration blob and clock/DMA control layout.
- **Key symbols/config:** `ipc4_ssp_config`, `ipc4_ssp_mclk_config`, start/stop control bitfields, `ipc4_ssp_dma_control` union, `ipc4_ssp_configuration_blob`.
- **Dependencies/integration:** Consumed by gateway DMA control / copier attach flows to program SSP link interfaces.
- **Risks:** Union-based optional control data is context-dependent and not self-describing; parser and producer must agree exactly.
- **Study notes:** Cross-check how MCLK/SCLK warm-up/stop controls are applied relative to gateway attach/detach lifecycle.

