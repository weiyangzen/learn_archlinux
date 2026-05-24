# Research: sources/multimedia/sof/src/audio/selector/tune/sof_selector_blobs.m

Source group: `group-025795-f8f65762a371`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/selector/tune/sof_selector_blobs.m`

**Purpose**
- Octave/MATLAB generator script for Selector/MicSel IPC4 coefficient blobs.
- Produces multiple channel-conversion profiles (pass-through, upmix, downmix, stereo duplication variants) and writes topology `.conf` blob files.
- Includes a multi-profile packed blob for decoder offload playback use (`stereo_endpoint_playback_updownmix`).

**Important symbols / configuration**
- Entry point: `sof_selector_blobs()`.
- IPC4 channel-config enums are hardcoded locally:
  - `MONO=0`, `STEREO=1`, `QUATRO=5`, `5.1=8`, `7.1=12`.
- Core per-profile struct: `sel` with:
  - `ch_count = [in out]`
  - `ch_config = [in_cfg out_cfg]`
  - `coeffs` as `8x8` matrix.
- Coefficients follow ITU-style downmix constants (`0.7071`, `0.5`, unity) plus explicit LFE gains via `10^(dB/20)`.
- Serialization path:
  - `pack_selector_config(sel)` -> Q6.10 `int16` matrix + 4-byte header.
  - `write_blob()` zeroes first 4 bytes in file output copy.
  - `sof_selector_build_blob()` wraps payload with ABI header (`sof_get_abi(...)`).

**Dependencies**
- Runtime path setup: `sof_selector_paths(true/false)` adds/removes `../../../../tools/tune/common`.
- External helpers required from SOF toolchain:
  - `sof_get_abi`, `sof_check_create_dir`, `sof_tplg2_write`.
- Output location:
  - `../../../../tools/topology/topology2/include/components/micsel/<blobname>.conf`.

**Integration role**
- Build-time/offline asset generator feeding SOF topology include blobs for selector component behavior.
- Encodes mixer policies used by playback pipelines and crossover routing (`lr->llrr`, `rrll`, `lrlr`).
- `multi_pack8` suggests one blob can carry several profiles for runtime conversion selection.

**Risks / correctness notes**
- Potential bug in 7.1->mono block:
  - After `sel.coeffs = m;`, code sets `m(1, lfe) = ...` (not `sel.coeffs(1,lfe)`), so LFE gain may be omitted from serialized blob.
- Gain comments and values appear inconsistent in places (e.g., comment says “+10 dB, attenuate by -6 dB” while code uses `10^(+4/20)`).
- `pack_selector_config` auto-normalizes rows when max row-sum > 1, which changes intended absolute gains; this may silently alter designed mix balance.
- Matrix is transposed before packing (`sel.coeffs'`), so row/column convention must stay consistent across authors to avoid channel mapping errors.
- Header bytes are zeroed for written single-profile blobs via `write_blob`; this behavior should match expected consumer format.

**Study notes**
- Verify selector firmware/parser expectations for:
  - Q6.10 endian packing from `int16_to_byte`.
  - Meaning of first 4 payload bytes and why zeroing is required.
- Audit all LFE paths and comments against actual loudness targets.
- Add regression checks by round-tripping generated blobs (parse + compare effective matrix) to catch indexing/transposition mistakes.

