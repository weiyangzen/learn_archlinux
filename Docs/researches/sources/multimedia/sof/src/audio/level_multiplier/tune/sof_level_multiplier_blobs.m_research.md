# Research: sources/multimedia/sof/src/audio/level_multiplier/tune/sof_level_multiplier_blobs.m

Source group: `group-025764-aad105c01967`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/level_multiplier/tune/sof_level_multiplier_blobs.m`

**Purpose**  
Generates prebuilt Level Multiplier configuration blobs for SOF at fixed gain steps (`-40` to `+40` dB, step `10`), then exports them to:
- topology2 component config files (`gain_<db>_db.conf`)
- IPC4 ALSA control text blobs (`gain_<db>_db.txt`)

**Important symbols / configuration**
- `sof_level_multiplier_blobs()` is the entrypoint and orchestration loop.
- Path config:
  - `sof_tools = '../../../../tools'`
  - topology output under `topology/topology2/include/components/level_multiplier`
  - control output under `ctl/ipc4/level_multiplier`
- Gain sweep: `for param = -40:10:40`
- `sof_level_multiplier_db2lin(db)` converts dB to fixed-point linear gain using Q1.23 scale (`2^23`) and `int32`.
- `sof_level_multiplier_build_blob(param_values)` builds IPC4 blob bytes:
  - `blob_type = 0`, `blob_param_id = 1`, `ipc_ver = 4`
  - ABI header via `sof_get_abi(...)`
  - payload serialized 32-bit little-endian via `word2byte(...)`

**Dependencies**
- MATLAB/Octave runtime.
- SOF tuning common helpers from `../../../../tools/tune/common`:
  - `sof_get_abi`
  - `sof_tplg2_write`
  - `sof_alsactl_write`
- Uses `addpath/rmpath` toggling in `sof_level_multiplier_paths(enable)`.

**Integration role**
- Build-time/offline artifact generator for SOF IPC4 Level Multiplier tuning presets.
- Bridges numeric gain definition -> ABI-wrapped binary blob -> consumable topology/control files used by deployment/config workflows.

**Risks / caveats**
- Relative paths are brittle to caller working directory; script assumes execution from expected SOF tree location.
- dB-to-linear conversion truncates to `int32` (quantization, no rounding policy control).
- `param_values` is used as an array but currently passed as scalar; code is general but current use is single-word payload.
- Byte packing relies on bit operations over signed `int32`; masking keeps bytes correct, but behavior depends on expected little-endian serialization contract.

**Study notes**
- Verify ABI layout by tracing `sof_get_abi` in `tools/tune/common`.
- Confirm that `blob_param_id = 1` and single-value payload match Level Multiplier IPC4 module spec.
- Check generated `gain_0_db.conf` / `.txt` as a reference baseline before regenerating all presets.

