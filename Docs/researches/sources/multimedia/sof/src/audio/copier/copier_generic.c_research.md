# Research: sources/multimedia/sof/src/audio/copier/copier_generic.c

Source group: `group-025742-d79d1d6b4cf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/copier/CMakeLists.txt`
- **Purpose**: Build selection for Copier sources in SOF audio tree.
- **Key config gates**:
  - Always adds `copier.c`, `copier_hifi.c`, `copier_generic.c`, `copier_host.c`, `copier_dai.c`.
  - Adds `copier_ipcgtw.c` only with `CONFIG_IPC4_GATEWAY`.
  - Adds `copier_gain.c` only with `CONFIG_COPIER_GAIN`.
- **Dependencies**: Kconfig symbols must align with these `CONFIG_*` toggles.
- **Integration role**: Controls which runtime features are physically linked.
- **Risks**: Mismatch between Kconfig naming (`COPIER_GAIN`) and build guard usage (`CONFIG_COPIER_GAIN`) can silently exclude gain logic if symbol mapping is wrong.
- **Study notes**: Verify generated autoconf symbol names and whether `CONFIG_COPIER_GAIN` is emitted from `config COPIER_GAIN`.

## FILE: `sources/multimedia/sof/src/audio/copier/Kconfig`
- **Purpose**: Feature switches for copier/DAI behavior under IPC4.
- **Important symbols**:
  - `COMP_COPIER` (default `y`, depends on `IPC_MAJOR_4`).
  - `COMP_DAI`, `COMP_DAI_GROUP`.
  - `COMP_DAI_STOP_TRIGGER_ORDER_REVERSE` (stop/pause ordering policy).
  - `COPIER_GAIN` (optional gain/mute/fade support).
- **Dependencies**: Includes `Kconfig.simd` via `rsource`.
- **Integration role**: Governs compilation paths and runtime behavior assumptions in copier/DAI code.
- **Risks**: `COMP_COPIER` hard dependency on IPC4 excludes IPC3 builds by design; stop-trigger order toggle may affect HW timing-sensitive paths.
- **Study notes**: Cross-check where `COMP_DAI_STOP_TRIGGER_ORDER_REVERSE` is consumed in DAI trigger paths.

## FILE: `sources/multimedia/sof/src/audio/copier/Kconfig.simd`
- **Purpose**: Select SIMD optimization tier for Copier implementation.
- **Important symbols**: `COPIER_HIFI_MAX`, `COPIER_HIFI_5`, `COPIER_HIFI_4`, `COPIER_HIFI_3`, `COPIER_HIFI_NONE`.
- **Dependencies**: Active only when `COMP_COPIER` is enabled.
- **Integration role**: Chooses Hifi intrinsic path vs generic C path (`copier_hifi.c` vs `copier_generic.c` compile conditionals).
- **Risks**: Wrong SIMD level for target ISA can produce build/runtime issues or performance regression.
- **Study notes**: Confirm `SOF_USE_HIFI(..., COPIER)` macro resolution pipeline.

## FILE: `sources/multimedia/sof/src/audio/copier/README.md`
- **Purpose**: High-level architectural and configuration overview of Copier.
- **Key points**: Copier bridges gateways (Host/DAI/IPC) and internal buffers, supports format conversion and optional gain behavior.
- **Config references**: Summarizes Kconfig, CMake, `copier.toml`, topology `.conf` usage and UUID defaults.
- **Integration role**: Orientation document linking source code to topology/IPC4 configuration artifacts.
- **Risks**: Doc can drift from code (e.g., newly added gateway types or config IDs).
- **Study notes**: Treat as map; verify all claims against `copier.c` and topology include files.

## FILE: `sources/multimedia/sof/src/audio/copier/copier.c`
- **Purpose**: Core Copier module adapter implementation (init/prepare/process/reset/free + IPC4 config handlers + endpoint ops).
- **Important symbols/functions**:
  - Lifecycle: `copier_init`, `copier_prepare`, `copier_process`, `copier_reset`, `copier_free`.
  - Routing setup: chooses host/DAI/IPC gateway create paths by `node_id.f.dma_type`.
  - Runtime config: `copier_set_sink_fmt`, `set_attenuation`, `set_chmap`, `copier_set_configuration`.
  - Telemetry/position: LLP getters, `copier_get_processed_data`, `copier_position`.
  - Trigger behavior: `copier_comp_trigger` updates stream start/end offsets in mailbox regs for host playback.
- **Dependencies**: Host/DAI/IPCGTW helper modules, IPC4 structs/enums, converter selection from `get_converter_func`, pipeline and buffer APIs.
- **Integration role**: Main orchestration layer between module_adapter interface and gateway-specific engines.
- **Risks**:
  - Complex state branching by component type/direction/endpoint count.
  - Channel-map update uses IRQ-off atomic block; correctness depends on strict pointer validity.
  - `copier_free` unconditionally calls mic privacy free under config guard; safety depends on proper setup assumptions.
  - Buffer ID→queue index mapping is critical; wrong ID convention breaks per-sink converter selection.
- **Study notes**: Trace full command flow for `IPC4_COPIER_MODULE_CFG_PARAM_CHANNEL_MAP` and `SET_SINK_FORMAT`; inspect error unwinding paths after partial endpoint creation.

## FILE: `sources/multimedia/sof/src/audio/copier/copier.h`
- **Purpose**: IPC4 Copier ABI/config definitions plus runtime `copier_data` state.
- **Important symbols**:
  - Pin constants: `IPC4_COPIER_MODULE_OUTPUT_PINS_COUNT=4`, `IPC4_COPIER_GATEWAY_PIN=0`.
  - Config IDs enum (`SET_SINK_FORMAT`, `LLP_READING`, `ATTENUATION`, `CHANNEL_MAP`, etc.).
  - Config structs: `ipc4_copier_module_cfg`, gateway cfg, sink format cfg, channel map cfg.
  - Runtime state: `struct copier_data` (endpoints, converters, counters, host/dai/ipcgtw pointers).
- **Dependencies**: IPC4 base/gateway/alh headers, SOF buffer/converter infrastructure, optional mic privacy notifier types.
- **Integration role**: Contract boundary between firmware component and host IPC/topology payloads.
- **Risks**:
  - Explicit note: bitfield ABI is non-portable.
  - Variable-length `gtw_cfg.config_data` handling can cause size/alignment bugs if config_length is wrong.
- **Study notes**: Keep host-driver ABI compatibility in sync; verify all config enum values map to handlers.

## FILE: `sources/multimedia/sof/src/audio/copier/copier.toml`
- **Purpose**: Module manifest/topology metadata for Copier instance capabilities and per-platform performance configs.
- **Important config**:
  - Module identity (`name`, `uuid`, `instance_count=32`, scheduling caps).
  - Pin descriptors and large `mod_cfg` tuples (CPS/IBS/OBS/CPC etc.) split by platform macros (`CONFIG_METEORLAKE`, `CONFIG_LUNARLAKE`, `CONFIG_SOC_ACE30/40`).
- **Dependencies**: Topology/tooling parser for this TOML schema and platform build flags.
- **Integration role**: Provides per-use-case resource/perf tuning inputs consumed during topology/module creation.
- **Risks**:
  - Dense numeric tables are error-prone and hard to audit.
  - Platform-guarded blocks can diverge over time.
- **Study notes**: Validate tuple field semantics against parser docs; consider script-based sanity checks for table consistency.

## FILE: `sources/multimedia/sof/src/audio/copier/copier_dai.c`
- **Purpose**: DAI-specific Copier backend for non-host gateways, including ALH multi-gateway handling.
- **Important symbols/functions**:
  - Gateway indexing/mapping: `copier_alh_assign_dai_index`, `copier_set_alh_multi_gtw_channel_map`.
  - Endpoint init/create/free: `copier_dai_init`, `copier_dai_create`, `copier_dai_free`.
  - Runtime ops: `copier_dai_prepare`, `copier_dai_params`, `copier_dai_trigger`, `copier_dai_reset`.
  - Multi-endpoint channel extraction helpers (`copy_single_channel_c16/c32`).
- **Dependencies**: `dai_common_*`, IPC4 DMA config blob parsers, gain module (`copier_gain_set_params`) for DMIC path.
- **Integration role**: Bridges Copier core and DAI infrastructure; handles gateway-type-specific setup and converter selection.
- **Risks**:
  - ALH multi-gateway blob parsing/index assignment is complex and platform-sensitive.
  - Channel copy functions rely on careful wrap accounting; subtle off-by-one issues can corrupt audio.
  - Partial init failure cleanup across multiple DAIs must stay correct.
- **Study notes**: Follow `copier_dai_params` for how DMA buffer format overrides IPC format assumptions; verify popcount/channel-mask constraints.

## FILE: `sources/multimedia/sof/src/audio/copier/copier_gain.c`
- **Purpose**: Gain control logic glue (parameter init, runtime state selection, DMA_CONTROL update path).
- **Important symbols/functions**:
  - `copier_gain_set_params` (base + DAI-type-specific fade/silence derivation).
  - `copier_gain_input` dispatcher by frame format.
  - `copier_gain_eval_state` (MUTE/TRANS/STATIC).
  - `copier_gain_dma_control` scans component list and applies gain update.
  - `copier_set_gain` copies Q10 coefficients and updates unity-gain flag.
- **Dependencies**: TLV parser, IPC subsystem component list, DMIC blob structures, generic/hifi per-format gain implementations.
- **Integration role**: Central control plane for updating gain behavior from IPC/runtime.
- **Risks**:
  - Global list scan by node/index assumes stable component list semantics.
  - Channel count misuse can over/under-copy gain coefficients.
  - Unsupported DAI types silently warn and may return `-ENODEV`.
- **Study notes**: Confirm DMA_CONTROL message format (`DMIC_SET_GAIN_COEFFICIENTS`) and locking assumptions around live updates.

## FILE: `sources/multimedia/sof/src/audio/copier/copier_gain.h`
- **Purpose**: Gain feature API, constants, state enums, and parameter struct for generic/HIFI implementations.
- **Important symbols**:
  - `MAX_GAIN_COEFFS_CNT`, Q-format shift constants, default fade constants.
  - Enums: `copier_gain_state`, `copier_gain_envelope_dir`.
  - `struct copier_gain_params` (SIMD/non-SIMD layout variants).
  - Runtime control struct: `gain_dma_control_data`.
- **Dependencies**: Conditional HIFI intrinsics types, IPC4/DAI headers.
- **Integration role**: Shared contract used by `copier_gain.c`, `copier_generic.c`, `copier_hifi.c`, and DAI host paths.
- **Risks**: Dual struct layout under compile-time SIMD flags requires all users to compile consistently.
- **Study notes**: Track Q10/Q15/Q31 conversions carefully when auditing numerical behavior.

## FILE: `sources/multimedia/sof/src/audio/copier/copier_generic.c`
- **Purpose**: Generic (non-HIFI) implementations for attenuation, gain sample processing, converter selection, and shared helper utilities.
- **Important symbols/functions**:
  - Gain/attenuation ops: `apply_attenuation`, `copier_gain_input16/32`, `copier_is_unity_gain`, fade/basic param setup.
  - Core parameter propagation: `copier_update_params`.
  - Multi-endpoint buffer creator: `create_multi_endpoint_buffer`.
  - Gateway direction resolver: `get_gateway_direction`.
  - Converter picker: `get_converter_func` with container/valid-bit/chmap/remap logic.
- **Dependencies**: PCM conversion APIs (`pcm_get_conversion_function`, `_vc_function`, remap), buffer/pipeline APIs.
- **Integration role**: Functional baseline used when no HIFI specialization selected; also hosts non-SIMD shared logic used broadly.
- **Risks**:
  - Converter selection rules are subtle (MSB handling, valid/container mismatch, chmap remap); wrong branch gives distorted audio.
  - `create_multi_endpoint_buffer` changes `dev->ipc_config.frame_fmt`, potentially affecting downstream assumptions.
- **Study notes**: Build test matrix around format combinations (S16/S24_4/S32, MSB/LSB, remap yes/no).

## FILE: `sources/multimedia/sof/src/audio/copier/copier_hifi.c`
- **Purpose**: HIFI-optimized attenuation and gain routines using Xtensa intrinsics.
- **Important symbols/functions**:
  - SIMD versions of `apply_attenuation`, `copier_gain_set_basic_params`, `copier_gain_set_fade_params`, `copier_gain_input16/32`, `copier_is_unity_gain`.
  - Internal helpers for vectorized load/multiply/store.
- **Dependencies**: Xtensa HIFI intrinsics (`xt_hifi3.h`) and compile-time `SOF_USE_HIFI(...)` selection.
- **Integration role**: High-performance alternative to generic path for selected DSP targets.
- **Risks**:
  - Intrinsic code is architecture-specific and harder to verify.
  - Tail/rest-sample handling is delicate; mistakes show as channel glitches.
- **Study notes**: Compare generic vs HIFI outputs for numerical equivalence under fade/mute/static states.

## FILE: `sources/multimedia/sof/src/audio/copier/copier_host.c`
- **Purpose**: Host-gateway backend for Copier, including host DMA callback processing and optional FPI sync grouping.
- **Important symbols/functions**:
  - Group sync (guarded): `add_to_fpi_sync_group`, `delete_from_fpi_sync_group`.
  - Creation/free: `copier_host_create`, `copier_host_free`.
  - DMA callback path: `copier_host_dma_cb` (position update, one-shot, attenuation, mic privacy processing).
  - Params adapter: `copier_host_params`.
  - Pipeline register init for playback offsets: `init_pipeline_reg`.
- **Dependencies**: `host_common_*` APIs, mailbox register API, TLV parsing, optional mic privacy and host DMA sync feature flags.
- **Integration role**: Reuses host component machinery to implement Copier host endpoint semantics.
- **Risks**:
  - Offset register handling is playback-only and index-bound by gateway ID.
  - Sync-group list notes cross-core usage without explicit locking; relies on IPC serialization assumptions.
- **Study notes**: Verify callback ordering between attenuation and mic privacy for intended UX/security behavior.

## FILE: `sources/multimedia/sof/src/audio/copier/copier_ipcgtw.c`
- **Purpose**: IPC gateway backend: in-band GET/SET/FLUSH data transfer between host mailbox and copier-connected buffer.
- **Important symbols/functions**:
  - Gateway registry: static `ipcgtw_list_head`, `find_ipcgtw_by_node_id`.
  - Data path: `copier_ipcgtw_process` command switch.
  - Setup/reset: `copier_ipcgtw_create`, `copier_ipcgtw_params` (buffer resize), `copier_ipcgtw_reset`, `copier_ipcgtw_free`.
  - Linear<->ring copy helpers for mailbox payload movement.
- **Dependencies**: IPC4 gateway blob formats, cache invalidate/writeback, component buffer APIs.
- **Integration role**: Enables host-controlled packetized access to copier stream buffers via global IPC commands.
- **Risks**:
  - Buffer may be absent pre-bind/pre-start; function intentionally soft-fails with 0 sizes.
  - Payload size clipping must stay aligned with mailbox max size and ring capacity.
  - Global gateway list correctness is critical for node_id routing.
- **Study notes**: Validate cache maintenance boundaries and payload struct offsets for all command variants.

## FILE: `sources/multimedia/sof/src/audio/copier/dai_copier.h`
- **Purpose**: Public interface for DAI copier backend and `dai_common_*` wrappers.
- **Important symbols**: DAI lifecycle ops, timestamp ops, params/copy/reset/trigger, multi-endpoint copy/unbind stubs for `CONFIG_LIBRARY`.
- **Dependencies**: `struct dai_data`, `struct comp_dev`, stream/timestamp types, compile-time Zephyr/library flags.
- **Integration role**: Contract between copier core and DAI implementation modules.
- **Risks**: Stubbed implementations under `CONFIG_LIBRARY` can mask missing runtime behavior in non-target builds.
- **Study notes**: Map each declared function to concrete implementation files for full call graph.

## FILE: `sources/multimedia/sof/src/audio/copier/host_copier.h`
- **Purpose**: Host backend shared types/API, especially `struct host_data` DMA/buffer/position state.
- **Important symbols**:
  - `struct host_data` fields for DMA channels, SG state, positions, reporting, callbacks, synchronization.
  - Host API: `host_common_new/free/prepare/reset/trigger/params/update`.
  - Copier host bindings: `copier_host_create/free/params/dma_cb`.
- **Dependencies**: DMA APIs (Zephyr/non-Zephyr split), notifier, IPC stream/config types.
- **Integration role**: Defines host-side execution context reused by Copier host path.
- **Risks**: Large mutable state struct increases coupling; direction/copy-type misconfiguration can break dataflow.
- **Study notes**: Focus on `source/sink` pointer assignment and period/host_position reporting logic in `host_common_*`.

## FILE: `sources/multimedia/sof/src/audio/copier/ipcgtw_copier.h`
- **Purpose**: IPC gateway copier ABI structs and backend function declarations.
- **Important symbols**:
  - `struct ipcgtw_data` (node_id→dev mapping and target buffer size).
  - IPC command header `ipc4_ipcgtw_cmd` and payload/reply structs.
  - Command enums: `GET_DATA`, `SET_DATA`, `FLUSH_DATA`.
  - Conditional stubs when `CONFIG_IPC4_GATEWAY` is disabled.
- **Dependencies**: IPC4 gateway node ID types, component/buffer infrastructure, list API.
- **Integration role**: Defines host<->firmware command contract for IPC gateway copier operations.
- **Risks**: Bitfield-packed IPC headers require strict layout compatibility.
- **Study notes**: Confirm host-side message builder uses exact bit widths and payload size semantics.

