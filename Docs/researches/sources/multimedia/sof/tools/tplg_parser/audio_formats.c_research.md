# Research: sources/multimedia/sof/tools/tplg_parser/audio_formats.c

Source group: `group-026224-42548f5c8cfb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/tools/tplg_parser/CMakeLists.txt`
- **Purpose:** Builds and installs `sof_tplg_parser` as static/shared C library for SOF topology parsing.
- **Important config/symbols:** `CONFIG_LIBRARY_STATIC`, `CONFIG_IPC4` -> `-DCONFIG_IPC_MAJOR_3/4`; sources list is the parser module surface.
- **Dependencies:** SOF source headers (`src/include`, `src/audio`, host/platform/posix includes), copied ALSA `asoc.h`, `libm`, `uuid-registry.cmake`.
- **Integration role:** Central build wiring for all parser units and exported headers under `include/tplg_parser`.
- **Risks:** Hardcoded `/usr/include/alsa/sound/uapi/asoc.h` harms portability; IPC4 compile define exists while several source IPC4 builders are still TODO.

## FILE: `sources/multimedia/sof/tools/tplg_parser/asrc.c`
- **Purpose:** Parses/builds ASRC component payloads for topology widgets.
- **Important config/symbols:** `asrc3_tokens`, `asrc4_tokens`, `asrc_ipc[]`, `tplg_new_asrc()`.
- **Dependencies:** Token engine (`tplg_create_object`, `tplg_create_controls`), SOF IPC structs (`sof_ipc_comp_asrc`, `ipc4_asrc_module_cfg`).
- **Integration role:** Converts widget private vendor tokens into ASRC IPC object, then parses attached controls.
- **Risks:** IPC4 builder is TODO (`asrc_ipc4_build` no initialization), so IPC4 ASRC objects may be structurally incomplete.

## FILE: `sources/multimedia/sof/tools/tplg_parser/audio_formats.c`
- **Purpose:** Parses IPC4 per-pin audio format capabilities from widget private data.
- **Important config/symbols:** `ipc4_*_audio_format_tokens`, `tplg_parse_widget_audio_formats()`, `sof_ipc4_available_audio_format`.
- **Dependencies:** `sof_parse_token_sets()`, `tplg_context/current_comp_info`, IPC4 format structs.
- **Integration role:** Shared helper used by multiple IPC4 component builders (mixer/process/pga/buffer) to fill format metadata.
- **Risks:** On parse failure after allocations, allocated pin format arrays are not freed; token-driven counts can cause large allocations if malformed input is accepted.

## FILE: `sources/multimedia/sof/tools/tplg_parser/buffer.c`
- **Purpose:** Parses/builds buffer component objects (IPC3) and IPC4 copier-like buffer config path.
- **Important config/symbols:** `buffer_tokens`, `buffer_ipc3_build()`, `buffer_ipc4_build()`, `tplg_new_buffer()`.
- **Dependencies:** IPC3 `sof_ipc_buffer`; IPC4 `ipc4_copier_module_cfg`; audio format parser helper.
- **Integration role:** Creates buffer/copy endpoint object and sets IPC message metadata for graph connectivity.
- **Risks:** IPC4 token set is empty and relies only on builder side effects; type naming (`_copier` param) indicates coupling/ambiguity between buffer and copier semantics.

## FILE: `sources/multimedia/sof/tools/tplg_parser/control.c`
- **Purpose:** Reads widget kcontrols and exposes/dispatches control objects plus private payload pointers.
- **Important config/symbols:** `tplg_get_single_control()`, `tplg_create_controls()`, control type switch on `ctl_hdr->ops.info`.
- **Dependencies:** Binary stream reader `tplg_get*` helpers, ALSA topology control structs, optional callback `ctx->ctl_cb`.
- **Integration role:** Common control parser used by mixer/src/asrc/process/pga flows.
- **Risks:** Unsupported control types are hard errors; `rctl` copy stores the final parsed control only (not all), which is easy to misuse downstream.

## FILE: `sources/multimedia/sof/tools/tplg_parser/dai.c`
- **Purpose:** Parses/builds DAI component configuration.
- **Important config/symbols:** `sof_dais[]`, `find_dai()`, `dai_tokens`, `dai_ipc[]`, `tplg_new_dai()`.
- **Dependencies:** SOF DAI enums, token parser callbacks, IPC component structs.
- **Integration role:** Maps topology string DAI names (`SSP/HDA/DMIC`) into IPC enums and emits component object.
- **Risks:** Unknown DAI strings map silently to `SOF_DAI_INTEL_NONE`; IPC4 path is TODO (tokens + builder empty).

## FILE: `sources/multimedia/sof/tools/tplg_parser/graph.c`
- **Purpose:** Parses and materializes graph routes between widgets/components.
- **Important config/symbols:** `tplg_create_graph()` (IPC3 connect msg), `tplg_parse_graph()` (IPC4 route list), `tplg_route_info`.
- **Dependencies:** DAPM graph elements, component lists (`tplg_comp_info`), SOF list helpers.
- **Integration role:** Connects component IDs (IPC3) or component pointers (IPC4) to form pipeline topology edges.
- **Risks:** `strcat()` on `pipeline_string` has no bounds checks; missing source/sink resolution is runtime error.

## FILE: `sources/multimedia/sof/tools/tplg_parser/host.c`
- **Purpose:** Parses/builds host PCM component objects.
- **Important config/symbols:** `pcm_tokens`, `pcm_ipc3_build()`, `pcm_ipc[]`, `tplg_new_pcm()`.
- **Dependencies:** SOF host IPC structs, common component tokens.
- **Integration role:** Creates host-side endpoint component with direction and pipeline binding.
- **Risks:** IPC4 host support is TODO; limited token surface (`SOF_TKN_PCM_DMAC_CONFIG`) may omit required IPC4-era metadata.

## FILE: `sources/multimedia/sof/tools/tplg_parser/mixer.c`
- **Purpose:** Parses/builds mixer component and associated controls.
- **Important config/symbols:** `mixer_ipc3_tokens`, `mixer_ipc3_build()`, `mixer_ipc4_build()`, `tplg_new_mixer()`.
- **Dependencies:** Common component/ext UUID tokens, control parser, IPC4 audio format parser helper.
- **Integration role:** Standard mixer object constructor for both IPC generations; IPC4 relies on format parsing instead of explicit token groups.
- **Risks:** IPC4 descriptor has `NULL` token groups, so behavior depends entirely on builder and generic object parser loop assumptions.

## FILE: `sources/multimedia/sof/tools/tplg_parser/object.c`
- **Purpose:** Generic object-construction engine from IPC descriptors and token groups.
- **Important config/symbols:** `tplg_create_object()`, `sof_topology_module_desc`, `tplg_is_valid_priv_size()`, `sof_parse_tokens()`.
- **Dependencies:** `tplg_context` widget private arrays, token parsing helpers, per-module builder callbacks.
- **Integration role:** Core dispatcher used by nearly every `tplg_new_*` function to parse vendor arrays and finalize IPC objects.
- **Risks:** Applies each token group for each private array block, so malformed/ambiguous arrays can yield repeated/partial writes; strict size validation depends on correct array metadata.

## FILE: `sources/multimedia/sof/tools/tplg_parser/pcm.c`
- **Purpose:** Extracts FE PCM metadata and links PCM caps to host widgets.
- **Important config/symbols:** `tplg_parse_pcm()`, `tplg_pcm_info`, `pcm->caps[0/1].name` matching with `stream_name`.
- **Dependencies:** PCM blob reader `tplg_get_pcm()`, widget list traversal, SOF list API.
- **Integration role:** Builds logical PCM map (`name/id/playback_host/capture_host`) for later route/control orchestration.
- **Risks:** Appends PCM info even if playback/capture host match fails (potential partially-populated entries).

## FILE: `sources/multimedia/sof/tools/tplg_parser/pga.c`
- **Purpose:** Parses/builds gain/volume (PGA) components for IPC3 and IPC4 peak-volume config.
- **Important config/symbols:** `pga_ipc3_tokens`, `pga_ipc4_tokens`, `pga_ipc3_build()`, `SOF_IPC4_VOL_ZERO_DB`, `IPC4_ALL_CHANNELS_MASK`.
- **Dependencies:** Control parsing (`tplg_get_single_control`), TLV gain fields, math (`pow`, `round`), IPC4 format parser helper.
- **Integration role:** IPC3 computes min/max linear gain from TLV scale; IPC4 sets channel scope and tokenized ramp/target fields.
- **Risks:** Uses magic check `ctl->ops.get != 256` to detect volume control; conversion math and type widths can be sensitive to malformed control metadata.

## FILE: `sources/multimedia/sof/tools/tplg_parser/pipeline.c`
- **Purpose:** Parses/builds pipeline scheduler metadata.
- **Important config/symbols:** `sched_tokens`, `pipeline4_tokens`, `pipeline_ipc[]`, `tplg_new_pipeline()`.
- **Dependencies:** SOF pipeline IPC struct (`sof_ipc_pipe_new`), generic object creator.
- **Integration role:** Emits pipeline creation payload (period/priority/core/etc. for IPC3; core + id for IPC4).
- **Risks:** IPC4 currently parses only core token; missing scheduling fields may limit fidelity vs IPC3.

## FILE: `sources/multimedia/sof/tools/tplg_parser/process.c`
- **Purpose:** Parses/builds generic processing components and merges bytes control payload into process config blob.
- **Important config/symbols:** `ipc3_process[]` maps string type -> process enum -> comp type; `process_append_data3/4`; `tplg_new_process()`.
- **Dependencies:** Control parser helpers, ABI header stripping (`sof_abi_hdr`), IPC process structs.
- **Integration role:** Handles EQ/MUX/DEMUX/KPB/etc. component typing and private firmware config payload assembly.
- **Risks:** `process_append_data4()` validates `size > max_process_size` but not `current_size + size`, which can permit overflow; IPC4 token parsing is mostly TODO.

## FILE: `sources/multimedia/sof/tools/tplg_parser/src.c`
- **Purpose:** Parses/builds SRC component objects.
- **Important config/symbols:** `src3_tokens`, `src4_tokens`, `src_ipc[]`, `tplg_new_src()`.
- **Dependencies:** SOF SRC IPC structs (`sof_ipc_comp_src`, `ipc4_config_src`), control parser.
- **Integration role:** IPC3 constructs full SRC component with UUID extension; IPC4 currently tokenizes sink rate only.
- **Risks:** IPC4 builder is TODO, so parsed IPC4 SRC state may be incomplete despite token ingestion.

## FILE: `sources/multimedia/sof/tools/tplg_parser/tokens.c`
- **Purpose:** Core token parsing utilities for WORD/UUID/STRING tuples plus format-string mapping.
- **Important config/symbols:** `tplg_find_format()`, `tplg_token_get_*()`, `sof_parse_token_sets()`, `sof_parse_tokens()`, `tplg_is_valid_priv_size()`.
- **Dependencies:** ALSA topology vendor array layout, SOF frame enums, token table callbacks.
- **Integration role:** Shared parser substrate for all component/object token ingestion.
- **Risks:** `sof_parse_token_sets()` uses `found > 0` to advance by full set, which can mask partial-set matches; size checks rely on trusted `array->size/num_elems` consistency.

