# Research: sources/multimedia/sof/src/include/sof/audio/rtnr/rtnr.h

Source group: `group-025888-e05e20e906ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/include/sof/audio/rtnr/rtnr.h`

**Purpose**
- Declares the SOF-side interface and private state for an RTNR (Realtek noise-reduction) processing component.
- Bridges SOF audio/module abstractions to an external RTNR processing library via function pointers and memory/logging hooks.

**Important symbols / configuration**
- `struct audio_stream_rtnr`: RTNR-internal stream view (buffer pointers, `size/avail/free`, format, rate/channels, overrun/underrun policy).
- `typedef rtnr_func`: processing callback signature:
  - inputs: `processing_module *mod`, source stream array, sink stream, frame count.
- `RTNR_MAX_SOURCES = 1`: only one microphone source supported in this interface.
- `struct comp_data`: main RTNR component private state:
  - model/config: `model_handler`, `sof_rtnr_config config`
  - formats/rates/channels: `source_format`, `sink_format`, `ref_format`, `source_channel`, `reference_channel`, `sink_rate`, `source_rate`
  - runtime controls: `process_enable`, `process_sample_rate`, `reconfigure`, `ref_active`, `ref_shift`, `ref_32bits`
  - processing binding: `rtnr_func`, opaque engine handle `rtk_agl`
  - stream wrappers: `sources_stream[]`, `sink_stream`
- SOF redirection hooks for RTNR lib:
  - `rtnr_printf(...)`
  - `rtk_rballoc(...)`, `rtk_rfree(...)`
- Stub helpers to map SOF streams <-> RTNR stream wrapper:
  - `rtnr_copy_from_sof_stream`, `rtnr_copy_to_sof_stream`

**Dependencies**
- SOF module/audio framework headers (`module_adapter`, `component`, `platform`)
- IPC/audio format types (`ipc/stream.h`, `enum sof_ipc_frame`)
- User RTNR config ABI (`user/rtnr.h`)
- Standard integer/bool types.

**Integration role**
- This header is a contract layer:
  - SOF pipeline/module code uses `comp_data`.
  - RTNR vendor library calls back into SOF-compatible alloc/free/log functions.
  - Processing path is abstracted via `rtnr_func`, enabling different implementations (real/stub) behind same component state.

**Risks / caveats**
- Single-source hard limit (`RTNR_MAX_SOURCES 1`) constrains future multi-mic expansion.
- Heavy pointer-based ring-buffer state in `audio_stream_rtnr` is sensitive to wrap/size consistency bugs.
- Multiple format/rate/channel fields increase reconfiguration mismatch risk if not synchronized.
- `void *rtk_agl` is opaque and weakly typed; lifecycle/ownership errors are possible.

**Study notes**
- Follow where `comp_data.rtnr_func` is assigned to identify real vs stub execution path.
- Trace `rtnr_copy_*` usage to understand data layout conversions and frame accounting.
- Inspect implementations of `rtk_rballoc/rtk_rfree` for memory region/capability policy.
- Correlate `sof_rtnr_config` fields (from `user/rtnr.h`) with runtime flags (`process_enable`, `reconfigure`, `ref_*`).

