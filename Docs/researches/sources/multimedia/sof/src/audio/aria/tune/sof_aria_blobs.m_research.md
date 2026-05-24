# Research: sources/multimedia/sof/src/audio/aria/tune/sof_aria_blobs.m

Source group: `group-025732-940a7a12085b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/aria/tune/sof_aria_blobs.m`

### Purpose
Generates/export SOF topology2 config blobs for the Aria component, writing `.conf` files under `tools/topology/topology2/include/components/aria`. It produces:
- `passthrough.conf` using parameter value `0`
- `param_1.conf`, `param_2.conf`, `param_3.conf` for values `1..3`

### Important symbols and configuration
- `sof_aria_blobs()` is the entry point.
- Path setup:
  - `sof_tools = '../../../../tools'`
  - `sof_tplg_aria = .../topology2/include/components/aria`
- Blob generation:
  - `sof_aria_build_blob(param_values)`
  - `blob_param_id = 1` (`ARIA_SET_ATTENUATION`)
  - `ipc_ver = 4`
  - ABI header from `sof_get_abi(...)`, then payload words serialized by `word2byte(...)` (4 bytes each).
- Export metadata in `sof_tplg2_write(...)` includes script provenance and invocation hint.

### Dependencies
From shared tuning/common tooling:
- `sof_get_abi`
- `sof_check_create_dir`
- `sof_tplg2_write`
- MATLAB/Octave path mutation via `addpath`/`rmpath` in `sof_aria_paths(enable)`

### Integration role
Acts as an offline artifact generator for Aria topology config includes. Output files are intended to be consumed by SOF topology2 component definitions during topology build/integration.

### Risks / caveats
- Relative paths are hardcoded; execution context must match expected directory layout.
- Global path mutation (`addpath`/`rmpath`) can affect caller/session state if reused in larger scripts.
- `word2byte` assumes 32-bit word packing and little-endian byte order.
- `length(param_values)` means scalar calls produce a single 32-bit value payload; vector behavior exists but is not used here.
- Minor cleanup issue: duplicated `sof_tools`/`sof_tplg` assignments and unused `fn.tpath`.

### Study notes
- Verify emitted `.conf` syntax and expected ABI framing by inspecting `sof_tplg2_write` and `sof_get_abi`.
- Confirm Aria firmware-side interpretation of `blob_param_id = 1` and valid attenuation value range (`0..3` here).
- Check where these generated files are referenced in topology2 templates to understand end-to-end parameter flow.

