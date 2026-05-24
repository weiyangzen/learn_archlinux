# Research: sources/multimedia/sof/src/include/ipc/header-intel-cavs.h

Source group: `group-025855-09396dc9c354`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/include/ipc/channel_map.h`
- **Purpose:** Defines IPC payloads for channel remapping/mixing transforms (one-to-many and many-to-one).
- **Important symbols/config:** `sof_ipc_channel_map` (`ch_index`, `ext_id`, `ch_mask`, `ch_coeffs[]` in Q2.30), `sof_ipc_stream_map` (`num_ch_map`, `ch_map[]`).
- **Dependencies:** `<ipc/header.h>`, `<sof/compiler_attributes.h>`, `<stdint.h>`.
- **Integration role:** Used when host sends per-channel transform maps tied to an external target (`ext_id` like pipeline/DAI).
- **Risks:** Flexible array sizing and `ch_mask`/coeff count must match exactly; skipped channels are implicitly zero-filled by transform function.
- **Study notes:** Coefficient ordering is bit-order dependent (LSB-set mask bit maps to first coefficient).

## `sources/multimedia/sof/src/include/ipc/compress_params.h`
- **Purpose:** Large codec capability/config schema for compressed audio encode/decode IPC.
- **Important symbols/config:** codec IDs (`SND_AUDIOCODEC_*`), profiles/modes/formats bitmasks, `snd_codec_desc`, `snd_codec`, codec-specific option structs + `union snd_codec_options`.
- **Dependencies:** `<stdint.h>` only (self-contained type/macro catalog).
- **Integration role:** Shared contract for compressed stream setup/capability exchange between host and firmware.
- **Risks:** Same bit values reused across codec-specific profile/mode domains (must interpret by codec ID); packed ABI structs require strict version-aware parsing.
- **Study notes:** Includes both encoder and decoder option branches; comments document intended semantic constraints better than types do.

## `sources/multimedia/sof/src/include/ipc/control.h`
- **Purpose:** IPC control plane for runtime controls (volume/enum/switch/binary) and control-originated events.
- **Important symbols/config:** `enum sof_ipc_chmap`, `sof_ipc_ctrl_data` (type/cmd/index, segmented transfer fields, union payload), `sof_ipc_comp_event`, `sof_ipc_ctrl_event_type`.
- **Dependencies:** `<ipc/header.h>`, `<ipc/stream.h>`, `<kernel/header.h>`, `<stdint.h>`.
- **Integration role:** Carries control GET/SET payloads and DSP->host control notifications.
- **Risks:** Uses zero-length arrays in union for C compatibility workaround; `num_elems` meaning changes by control type (elements vs bytes).
- **Study notes:** `msg_index` + `elems_remaining` indicate chunked/large-control transfer support.

## `sources/multimedia/sof/src/include/ipc/dai-amd.h`
- **Purpose:** AMD-specific DAI hardware parameter payloads.
- **Important symbols/config:** `sof_ipc_dai_acpdmic_params`, `sof_ipc_dai_acp_params`, `sof_ipc_dai_acp_sdw_params`.
- **Dependencies:** `<ipc/header.h>`, `<stdint.h>`.
- **Integration role:** Variant payload branch for `sof_ipc_dai_config` union in generic DAI IPC.
- **Risks:** Several reserved fields imply ABI growth points; host/fw must agree on which AMD DAI type maps to which struct.
- **Study notes:** Minimal field sets (rate/channels/slots) indicate most policy is elsewhere.

## `sources/multimedia/sof/src/include/ipc/dai-imx.h`
- **Purpose:** i.MX DAI configuration payloads for ESAI/SAI/MICFIL.
- **Important symbols/config:** `sof_ipc_dai_esai_params`, `sof_ipc_dai_sai_params`, `sof_ipc_dai_micfil_params`.
- **Dependencies:** `<ipc/header.h>`, `<stdint.h>`.
- **Integration role:** Platform branch in generic DAI config union for NXP targets.
- **Risks:** Many clock/TDM knobs; invalid combinations (mclk/fsync/bclk/slots) likely fail later, not by type system.
- **Study notes:** ESAI and SAI structs are effectively parallel layouts, simplifying host-side serialization paths.

## `sources/multimedia/sof/src/include/ipc/dai-intel.h`
- **Purpose:** Intel DAI payloads and SSP/DMIC-specific control bits.
- **Important symbols/config:** SSP quirk bits (`SOF_DAI_INTEL_SSP_QUIRK_*`), clock-control flags, `sof_ipc_dai_ssp_params`, `sof_ipc_dai_hda_params`, `sof_ipc_dai_alh_params`, `sof_ipc_dai_dmic_params` + per-PDM controller struct.
- **Dependencies:** `<ipc/header.h>`, `<stdint.h>`; uses `BIT()` macro from wider build headers.
- **Integration role:** Main Intel hardware branch for DAI_CONFIG IPC.
- **Risks:** DMIC timing/clock ranges are hardware-sensitive; comments describe bounds but enforcement is runtime-dependent.
- **Study notes:** DMIC config is versioned (`driver_ipc_version`) and heavily documented, indicating historical ABI evolution.

## `sources/multimedia/sof/src/include/ipc/dai-mediatek.h`
- **Purpose:** MediaTek AFE DAI configuration payload.
- **Important symbols/config:** `sof_ipc_dai_afe_params` (channels/rate/format/stream_id + reserved).
- **Dependencies:** `<ipc/header.h>`, `<stdint.h>`.
- **Integration role:** MediaTek branch in generic DAI config union.
- **Risks:** Uses `__attribute__((packed))` without explicit `aligned(4)` unlike most siblings; consumers must tolerate that exact layout.
- **Study notes:** Compact schema suggests AFE-specific details are encoded in `dai_format`/driver-side policy.

## `sources/multimedia/sof/src/include/ipc/dai.h`
- **Purpose:** Cross-platform DAI IPC contract and format/flag taxonomy.
- **Important symbols/config:** `SOF_DAI_FMT_*`, inversion/provider masks, `SOF_DAI_CONFIG_FLAGS_*`, `enum sof_ipc_dai_type`, `struct sof_ipc_dai_config` with hardware-specific union.
- **Dependencies:** platform headers (`dai-intel.h`, `dai-imx.h`, `dai-mediatek.h`, `dai-amd.h`), plus `<ipc/header.h>`, `<stddef.h>`, `<stdint.h>`.
- **Integration role:** Single entry structure for DAI configuration command (`SOF_IPC_DAI_CONFIG`).
- **Risks:** `flags` has ABI-versioned semantics (3.19/3.20 notes); quirk extraction macro depends on correct bit packing.
- **Study notes:** `SOF_DAI_CONFIG_HW_SPEC_OFFSET` supports generic parsing by locating union payload offset.

## `sources/multimedia/sof/src/include/ipc/debug.h`
- **Purpose:** Debug IPC for memory-usage reporting (ABI 3.18 tagged).
- **Important symbols/config:** `enum sof_ipc_dbg_mem_zone`, `sof_ipc_dbg_mem_usage_elem`, `sof_ipc_dbg_mem_usage`.
- **Dependencies:** `<ipc/header.h>`, `<stdint.h>`.
- **Integration role:** Payload for debug command path (`SOF_IPC_DEBUG_MEM_USAGE` defined in header.h).
- **Risks:** Zone IDs are protocol values; host tools must track ABI additions.
- **Study notes:** `num_elems + elems[]` makes this a variable-length telemetry frame.

## `sources/multimedia/sof/src/include/ipc/header-intel-cavs.h`
- **Purpose:** Intel cAVS low-level IPC register bit definitions (primary/secondary registers).
- **Important symbols/config:** target/response/type bits (`CAVS_IPC_MSG_TGT`, `CAVS_IPC_RSP`, `CAVS_IPC_TYPE_*`), module message types (`CAVS_IPC_MOD_*`), SetD0ix secondary bits.
- **Dependencies:** `<rtos/bit.h>` for `BIT()`/`MASK()`.
- **Integration role:** Encodes/decode transport-layer command words for Intel module IPC paths.
- **Risks:** Register-level bit misuse can route messages incorrectly (global vs module, request vs response).
- **Study notes:** Distinguishes cAVS 1.5 vs 1.8+ mapping while keeping common symbolic interface.

## `sources/multimedia/sof/src/include/ipc/header.h`
- **Purpose:** Core IPC ABI-neutral command/header definitions and global command IDs.
- **Important symbols/config:** ABI-major include switch (`CONFIG_IPC_MAJOR_3/4`), message type/cmd macros, `sof_ipc_cmd_hdr`, `sof_ipc_reply`, `sof_ipc_compound_hdr`, `SOF_IPC_MSG_MAX_SIZE`.
- **Dependencies:** `<stdint.h>` plus ABI-specific `<ipc3/header.h>` or `<ipc4/header.h>`.
- **Integration role:** Central include every IPC payload builds on.
- **Risks:** Compile-time ABI-major selection is critical; wrong major changes struct expectations/protocol behavior.
- **Study notes:** Extensive comments define compatibility rules (grow-at-end/reserved fields) that govern safe ABI evolution.

## `sources/multimedia/sof/src/include/ipc/info.h`
- **Purpose:** Firmware boot/version/ready IPC structures and optional extended info blocks.
- **Important symbols/config:** build flags (`SOF_IPC_INFO_*`), `sof_ipc_fw_version`, `sof_ipc_fw_ready`, ext block types (`SOF_IPC_EXT_*`), window/CC/probe/user-ABI extension structs.
- **Dependencies:** `<ipc/header.h>`, `<ipc/stream.h>`, `<stdint.h>`.
- **Integration role:** Firmware-to-host discovery during boot and capability advertisement.
- **Risks:** Variable append-only ext data requires robust iteration/parsing by `ext_hdr.type` and size.
- **Study notes:** `src_hash` exists specifically for FW/topology compatibility checking.

## `sources/multimedia/sof/src/include/ipc/pm.h`
- **Purpose:** Power-management IPC payloads (context save/restore, core enable, gating policy).
- **Important symbols/config:** `sof_ipc_pm_ctx(_elem)`, `sof_ipc_pm_core_config`, `sof_ipc_pm_gate`, PM gate flags (`SOF_PM_PPG`, `SOF_PM_PCG`, `SOF_PM_NO_TRACE`).
- **Dependencies:** `<ipc/header.h>`, `<ipc/stream.h>`, `<stdint.h>`.
- **Integration role:** Host controls DSP PM transitions and context operations.
- **Risks:** Context elements include host addresses/sizes; mismatched buffer layout can corrupt suspend/resume flows.
- **Study notes:** `SOF_PM_PG_STREAMING` mirrors similar intent in cAVS SetD0ix bits, showing cross-layer PM signaling alignment.

## `sources/multimedia/sof/src/include/ipc/probe.h`
- **Purpose:** Probe IPC front door selecting ABI3 vs ABI4 probe definitions.
- **Important symbols/config:** unconditional include of `probe_dma_frame.h`, conditional include of `<ipc4/probe.h>` or `<ipc3/probe.h>`.
- **Dependencies:** build flag `CONFIG_IPC_MAJOR_4`.
- **Integration role:** Keeps probe users include-stable while ABI major changes underneath.
- **Risks:** Behavior/types differ by ABI major; shared code must guard assumptions.
- **Study notes:** This file is a dispatch shim, not a protocol definition itself.

## `sources/multimedia/sof/src/include/ipc/probe_dma_frame.h`
- **Purpose:** Wire format for extracted probe audio packets over compressed PCM.
- **Important symbols/config:** `struct probe_data_packet`, `PROBE_EXTRACT_SYNC_WORD`, packed bitfield encoding masks/shifts for `format`.
- **Dependencies:** `<rtos/bit.h>`.
- **Integration role:** Data-plane framing for probe extraction streams consumed by host tooling.
- **Risks:** Format encoding is manual bit packing; decoder bugs are likely if masks/shifts diverge.
- **Study notes:** Sample-rate field enumerates fixed canonical rates plus `0xF` fallback for non-listed values.

## `sources/multimedia/sof/src/include/ipc/stream.h`
- **Purpose:** Stream setup/control/position IPC schemas for PCM-like paths.
- **Important symbols/config:** rate masks (`SOF_RATE_*`), `sof_ipc_host_buffer`, `sof_ipc_stream_params`, `sof_ipc_pcm_params(_reply)`, `sof_ipc_stream_posn`, timestamp validity/sync flags.
- **Dependencies:** `<module/ipc/stream.h>`, `<ipc/header.h>`, `<stdint.h>`.
- **Integration role:** Main runtime streaming control plane between host and DSP.
- **Risks:** `ext_data_length` + trailing `data[]` and channel map arrays require strict size accounting; timestamp flags must be honored before using fields.
- **Study notes:** `sample_valid_bytes` vs `sample_container_bytes` cleanly separates precision from transport width.

## `sources/multimedia/sof/src/include/ipc/topology.h`
- **Purpose:** Topology construction IPC types: components, buffers, pipelines, and links.
- **Important symbols/config:** `enum sof_comp_type`, base `sof_ipc_comp`, typed component structs (host/dai/volume/src/asrc/process...), pipeline structs (`sof_ipc_pipe_new`, connect/free/ready), memory caps/flags.
- **Dependencies:** `<ipc/header.h>`, `<stdint.h>`.
- **Integration role:** Host uses these to instantiate DSP graph/pipeline topology.
- **Risks:** Multiple variable/flexible payload patterns (`process.data[]`, UUID ext data) and many reserved fields mean ABI-size handling is essential.
- **Study notes:** `SOF_MEM_CAPS_LOWEST_INVALID` is an explicit validation boundary marker.

## `sources/multimedia/sof/src/include/ipc/trace.h`
- **Purpose:** Trace DMA config/position IPC, trace filter updates, and panic metadata structures.
- **Important symbols/config:** `sof_ipc_dma_trace_params(_ext)`, `sof_ipc_dma_trace_posn`, filter element/type flags, `sof_ipc_trace_filter`, panic codes/masks, `sof_ipc_panic_info`.
- **Dependencies:** `<ipc/header.h>`, `<ipc/stream.h>`, `<stdint.h>`.
- **Integration role:** Runtime observability/control channel (trace transport + selective verbosity + crash info).
- **Risks:** Deprecated vs extended trace param structs coexist; users must choose correct command/struct pairing.
- **Study notes:** Panic code format combines magic + subtype, enabling quick validity checks.

## `sources/multimedia/sof/src/include/ipc/xtensa.h`
- **Purpose:** Xtensa-specific DSP oops/crash register dump payload.
- **Important symbols/config:** `ARCHITECTURE_ID`, `sof_ipc_dsp_oops_xtensa` with architecture/platform headers plus exception/register fields and trailing `ar[]`.
- **Dependencies:** `<ipc/header.h>`, `<stdint.h>`.
- **Integration role:** Post-mortem debug data contract for Xtensa targets.
- **Risks:** Variable tail (`ar[]`) size depends on context; parsers must trust header sizes and architecture ID.
- **Study notes:** Reuses generic oops headers from `header.h`, then appends Xtensa register state block.

