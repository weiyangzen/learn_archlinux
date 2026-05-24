# Research: sources/multimedia/sof/tools/tplg_parser/include/tplg_parser/topology.h

Source group: `group-026226-c140122f10b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/tools/tplg_parser/include/tplg_parser/tokens.h`

- **Purpose:** Defines the token-metadata layer used by the SOF topology parser to map vendor tuples to fields in IPC/config structs.
- **Key symbols:**
  - `struct sof_topology_token`: token id, tuple type, parser callback, destination offset, size.
  - `tone_tokens[]`: currently empty placeholder token set.
  - `comp_tokens[]`: generic component fields (`periods_sink`, `periods_source`, `frame_fmt`) mapped to `struct sof_ipc_comp_config`.
  - `comp_ext_tokens[]`: extended component token set, currently UUID parsing (`SOF_TKN_COMP_UUID`).
  - `struct sof_topology_token_group`: groups token arrays with group offset.
  - `struct sof_topology_module_desc`: ABI-scoped descriptor tying token groups to a builder callback and minimum object size.
- **Configuration/ABI details:** Re-defines `SNDRV_CTL_ELEM_ID_NAME_MAXLEN` as `44` when missing from UAPI headers (temporary compatibility shim).
- **Dependencies:** ALSA topology tuple constants, SOF IPC topology tokens/types, parser callback prototypes from `topology.h`.
- **Integration role:** Central schema table for generic token parsing functions (`sof_parse_*`) and module builders that consume token groups.
- **Risks/edge cases:**
  - Offset-based writes rely on correct struct layout and ABI versioning; mismatch can silently corrupt object fields.
  - Empty token groups (like `tone_tokens`) can indicate incomplete parser coverage if corresponding topology objects exist.
- **Study notes:** Follow where `sof_topology_module_desc` instances are declared to see real module-specific parsing pipelines and ABI branching.

## `sources/multimedia/sof/tools/tplg_parser/include/tplg_parser/topology.h`

- **Purpose:** Main public parser header: context model, topology traversal macros, parser/build function prototypes, and key intermediate data structures.
- **Key symbols/data model:**
  - `struct tplg_context`: parse cursor/state (`tplg_base`, `tplg_offset`, current header/widget, IPC major, callbacks, device type).
  - IPC4 format structs: `sof_ipc4_audio_format`, `sof_ipc4_pin_format`, `sof_ipc4_available_audio_format`.
  - Graph/pipeline/PCM/component tracking: `tplg_comp_info`, `tplg_route_info`, `tplg_pipeline_info`, `tplg_pcm_info`.
  - Limits/constants: `TPLG_MAX_PCM_PIPELINES=16`, device tags (`TPLG_PARSER_SOF_DEV`, `TPLG_PARSER_FUZZER_DEV`).
  - Debug gate: `TPLG_DEBUG` enables `tplg_debug(...)`.
- **Important parser mechanics:**
  - Cursor-advancing macros (`tplg_get_hdr`, `tplg_get_widget`, `tplg_get_graph`, `tplg_get_pcm`, etc.) implement binary walk over topology blob.
  - `tplg_valid_widget()` performs size sanity check on widget objects.
  - Token parsing API (`sof_parse_tokens`, `sof_parse_{string,uuid,word}_tokens`, `sof_parse_token_sets`) plus object constructors (`tplg_new_*`, `tplg_create_*`).
- **Dependencies:** ALSA topology structs, SOF IPC (dai/topology/stream/ipc4 module), kernel token definitions, internal component headers (`copier`, `volume`, `src`, `asrc`), list utilities.
- **Integration role:** Shared contract across parser implementation units: all object creation, token decode, graph/PCM parsing, and control generation are declared here.
- **Risks/edge cases:**
  - Macro pointer arithmetic on raw blob data has limited bounds checking; malformed topology can overrun if caller validation is weak.
  - `tplg_skip_hdr_payload` references `hdr->payload_size` but local variable is `ptr`; this looks like a likely bug or stale macro and should be verified.
  - `tplg_get(ctx)`/other macros use arithmetic on `void *` base, relying on compiler extensions and careful type assumptions.
  - Hardcoded compatibility define for `SNDRV_CTL_ELEM_ID_NAME_MAXLEN` can drift from upstream UAPI.
- **Study notes:** Next high-value step is reading implementation files for `tplg_create_object`, `sof_parse_tokens`, and `tplg_parse_graph` to confirm validation depth and actual error paths.

