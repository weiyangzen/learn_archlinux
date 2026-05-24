# Research: sources/multimedia/alsa-utils/topology/nhlt/intel/intel-nhlt.h

Source group: `group-023255-aaa6f3504a9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-utils/topology/nhlt/intel/dmic-nhlt.c`
- **Purpose:** DMIC-side NHLT builder. It parses topology config (`snd_config_t`) into internal DMIC state, triggers coefficient/blob calculation, and serializes one DMIC endpoint descriptor blob.
- **Important symbols/configuration:**  
  `set_dmic_data`, `set_pdm_data`, `set_mic_data`, `set_vendor_mic_data`, `set_bytes_data`, `nhlt_dmic_set_params`, `nhlt_dmic_get_ep`.  
  Uses class/object paths like `Class.Dai.DMIC`, `Object.Base.pdm_config`, `Object.Base.mic_extension`, `Object.Base.vendor_mic_config`, `Object.Base.data`.
- **Dependencies:** ALSA config API (`snd_config_*`), generic parser helper `find_set_values()`, DMIC engine (`dmic_*` functions from `dmic/dmic-process.h`), NHLT structs from `../nhlt.h`.
- **Integration role:** Intel NHLT plugin DMIC pipeline: parse topology -> store DMIC params -> `dmic_calculate()` -> expose endpoint count/blob via `nhlt_dmic_get_ep_count/get_ep`.
- **Risks/defects visible in snippet:**  
  `set_mic_data` maps `"sensitivity"` to `&snr` (not `&sensitivity`), so sensitivity likely never parsed correctly.  
  `mic_config_size` is overwritten (not incremented) when `extension` is present, likely under-sizing `ep.length` and risking overwrite during `memcpy`.  
  Return values from `set_vendor_mic_data()` and `set_bytes_data()` are ignored in `nhlt_dmic_set_params()`.  
  Possible leak path: after `calloc` in `nhlt_dmic_get_ep`, later failures return without freeing buffer.
- **Study notes:** Verify against upstream fixes around DMIC blob sizing/extension handling; test vendor-defined array + extension + multi-mic cases specifically.

## `sources/multimedia/alsa-utils/topology/nhlt/intel/dmic-nhlt.h`
- **Purpose:** Public DMIC NHLT interface declaration.
- **Important symbols/configuration:** `nhlt_dmic_init_params`, `nhlt_dmic_set_params`, `nhlt_dmic_get_ep`, `nhlt_dmic_get_ep_count`.
- **Dependencies:** `intel-nhlt.h` for shared context structs; `../nhlt.h` for endpoint descriptor types.
- **Integration role:** Contract used by higher-level NHLT processor to initialize, parse, and emit DMIC endpoints.
- **Risks:** Thin header; risk is mostly API coupling to external struct layouts in `nhlt.h`.
- **Study notes:** Keep signature compatibility with SSP side for unified endpoint assembly flow.

## `sources/multimedia/alsa-utils/topology/nhlt/intel/intel-nhlt.c`
- **Purpose:** Shared value-resolution utility for Intel NHLT parsers (DMIC/SSP), merging class defaults and instance overrides.
- **Important symbols/configuration:** `get_int_val`, `get_string_val`, `find_set_values`; supports `$`-prefixed indirection into `Define.*`.
- **Dependencies:** ALSA config tree traversal/search; `struct dai_values` metadata from header.
- **Integration role:** Central parser primitive used by both `dmic-nhlt.c` and `ssp-nhlt.c` to populate typed fields consistently.
- **Risks/defects visible in snippet:**  
  `strcat` into fixed `tplg_define[128]` with no bounds check.  
  `find_set_values` ignores return codes from `get_int_val/get_string_val`, so parse/lookup failures can be silent.  
  Integer path accepts string input but non-`$` strings return success without conversion (potential silent defaulting).
- **Study notes:** Good target for hardening: bounded string ops and strict error propagation would improve diagnosability.

## `sources/multimedia/alsa-utils/topology/nhlt/intel/intel-nhlt.h`
- **Purpose:** Shared Intel NHLT common definitions/macros and parser metadata structures.
- **Important symbols/configuration:**  
  `struct intel_nhlt_params` (opaque DMIC/SSP state pointers), `struct dai_values` (name/type/value binding), helper macros (`ARRAY_SIZE`, `BIT`, `MASK`, `SET_BIT`, `SET_BITS`, `MIN`, `MAX`).
- **Dependencies:** libc + ALSA type definitions.
- **Integration role:** Core glue header for DMIC/SSP parser implementations.
- **Risks:** `MIN/MAX` use GNU statement expressions (`typeof`), reducing portability to non-GNU compilers.
- **Study notes:** Macro bitfield helpers are central to blob packing code paths in lower-level DMIC/SSP processing modules.

## `sources/multimedia/alsa-utils/topology/nhlt/intel/ssp-nhlt.c`
- **Purpose:** SSP-side NHLT builder. Parses SSP topology (base + aux objects), computes SSP vendor blobs, and serializes SSP endpoint descriptors.
- **Important symbols/configuration:**  
  Parse helpers per object: `set_ssp_data`, `set_hw_config`, `set_aux_params`, plus granular setters (`set_mn_config`, `set_clk_config`, `set_tr_start_config`, `set_tr_stop_config`, `set_run_config`, `set_sync_config`, `set_ext_config`, `set_link_config`, `set_node_config`).  
  Serialization path: `nhlt_ssp_get_ep`; orchestration: `nhlt_ssp_set_params`.
- **Dependencies:** `find_set_values`, SSP processing API (`ssp_*`), SSP internal enum IDs (`ssp-internal.h`), ALSA config API, NHLT descriptor structs.
- **Integration role:** SSP counterpart to DMIC path; handles richer multi-format/multi-aux config and exposes endpoint blobs per DAI/direction.
- **Risks/defects visible in snippet:**  
  `format_config f_conf1[8]` has fixed size; no guard if `formats_count > 8`.  
  Endpoint length uses `blob_size * formats_count` where `blob_size` is from the last format; if per-format blob sizes differ, sizing/copy can break.  
  Possible leak path on post-allocation failures.  
  Minor diagnostics typo: `"nhlt_sso_get_ep"` message.
- **Study notes:** Validate assumptions that all HW formats share blob size and that max formats <= 8; otherwise this path needs defensive checks.

## `sources/multimedia/alsa-utils/topology/nhlt/intel/ssp-nhlt.h`
- **Purpose:** Public SSP NHLT interface declaration.
- **Important symbols/configuration:** `nhlt_ssp_init_params`, `nhlt_ssp_set_params`, `nhlt_ssp_get_ep`, `nhlt_ssp_get_ep_count`, `nhlt_ssp_get_dir`.
- **Dependencies:** shared Intel/NHLT headers for context and endpoint types.
- **Integration role:** Entry points consumed by top-level NHLT assembly logic for SSP endpoint generation.
- **Risks:** API is straightforward; main risk is behavioral assumptions in corresponding `.c` implementation.
- **Study notes:** `nhlt_ssp_get_dir` indicates direction may be derived from parsed config rather than caller-only input, relevant when debugging duplex/capture/playback endpoint generation.

