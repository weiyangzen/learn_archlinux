# Research: sources/graphics/drm/intel/tests/gen7-2d-copy.batch-ref.txt

Source group: `group-020526-255285447963`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/drm/intel/tests/.gitignore`
- **Purpose:** Ignores generated decoder diff outputs (`*-new.txt`) so failure artifacts from batch tests do not pollute commits.
- **Important config:** Single pattern `*-new.txt`.
- **Dependencies/integration:** Works with `*.batch.sh` scripts that emit `*-new.txt` on decode mismatch.
- **Risks/study notes:** Broad glob can hide any file ending in `-new.txt`; useful to verify this pattern is intended repo-wide in this test dir.

## `sources/graphics/drm/intel/tests/gen4-3d.batch`
- **Purpose:** Binary fixture containing a Gen4 3D batch buffer command stream.
- **Important symbols/config:** Opaque in raw form; semantic meaning comes from `gen4-3d.batch-ref.txt`.
- **Dependencies/integration:** Consumed by `./test_decode` via `gen4-3d.batch.sh`.
- **Risks/study notes:** Binary corruption is hard to review in diffs; always validate via decoder output against ref text.

## `sources/graphics/drm/intel/tests/gen4-3d.batch-ref.txt`
- **Purpose:** Canonical decoded output expected from `gen4-3d.batch`.
- **Important symbols/config:** Frequent `3DSTATE_PIPELINED_POINTERS`, `URB_FENCE`, `CONSTANT_BUFFER`, `3DPRIMITIVE` (tri/quad strip/list), plus `STATE_BASE_ADDRESS` and depth buffer setup (300x300 z24s8 tiled).
- **Dependencies/integration:** Baseline used by `test_decode` tests; compared to regenerated `*-new.txt` on mismatch.
- **Risks/study notes:** Tight coupling to decoder formatting and opcode tables; even legitimate decoder wording changes can fail tests. Good reference for Gen4 pipeline-state sequencing patterns.

## `sources/graphics/drm/intel/tests/gen4-3d.batch.sh`
- **Purpose:** Test runner wrapper for `gen4-3d.batch`.
- **Important symbols/config:** Derives `TEST_FILENAME` from script name; runs `./test_decode`; on return code `1` regenerates dump and runs `diff -u`.
- **Dependencies/integration:** Requires `./test_decode`, `diff`, POSIX shell tools (`sed`, `test`).
- **Risks/study notes:** Uses backticks and mostly unquoted expansions; filenames with spaces would be fragile, but fixture naming is controlled.

## `sources/graphics/drm/intel/tests/gen5-3d.batch`
- **Purpose:** Binary Gen5 3D batch fixture.
- **Important symbols/config:** Raw binary; behavior documented by companion ref.
- **Dependencies/integration:** Decoded by `test_decode`, checked by `gen5-3d.batch.sh`.
- **Risks/study notes:** Same binary-review limitations as Gen4; relies on stable decoder semantics.

## `sources/graphics/drm/intel/tests/gen5-3d.batch-ref.txt`
- **Purpose:** Expected decoded stream for Gen5 fixture.
- **Important symbols/config:** Gen5-style `STATE_BASE_ADDRESS` with instruction base/upper bound fields; frequent `MI_FLUSH` between pipeline/state transitions; repeated draw phases with changing shader pointers and constant offsets.
- **Dependencies/integration:** Golden output for regression checking of command decode.
- **Risks/study notes:** Decoder output includes rich interpreted fields (thread counts, fences, buffer bounds), so parser/pretty-printer changes can create noisy diffs.

## `sources/graphics/drm/intel/tests/gen5-3d.batch.sh`
- **Purpose:** Wrapper script to run and diff Gen5 decode test.
- **Important symbols/config:** Same control flow as other batch scripts (`ret==1` triggers dump+diff).
- **Dependencies/integration:** `test_decode`, `diff`, shell.
- **Risks/study notes:** Script duplicated across fixtures; any behavior change must be propagated manually unless centralized.

## `sources/graphics/drm/intel/tests/gen6-3d.batch`
- **Purpose:** Binary Gen6 3D batch fixture.
- **Important symbols/config:** Raw bytes only; semantic structure in ref text.
- **Dependencies/integration:** Decoded in test harness via matching `.sh` script.
- **Risks/study notes:** Larger/more complex stream than Gen4/5; higher risk of silent fixture drift without ref validation.

## `sources/graphics/drm/intel/tests/gen6-3d.batch-ref.txt`
- **Purpose:** Golden decode for Gen6 3D batch.
- **Important symbols/config:** Heavy `PIPE_CONTROL` usage; Gen6 packet families like `3DSTATE_URB`, `3DSTATE_WM`, `3DSTATE_CONSTANT_*`, `3DSTATE_BINDING_TABLE_POINTERS`; includes HiZ/depth/stencil setup and multiple state reprogram/draw cycles.
- **Dependencies/integration:** Regression target for decoder correctness across Gen6-specific opcodes and field decoding.
- **Risks/study notes:** Includes `3D UNKNOWN: opcode 0x790e` line, which can indicate incomplete decode coverage; worth tracking if decoder later gains full naming.

## `sources/graphics/drm/intel/tests/gen6-3d.batch.sh`
- **Purpose:** Runner/diff script for Gen6 fixture.
- **Important symbols/config:** Same pattern as sibling scripts.
- **Dependencies/integration:** Integrates into local batch test workflow.
- **Risks/study notes:** Return code contract with `test_decode` is implicit (`1` = mismatch); brittle if tool behavior changes.

## `sources/graphics/drm/intel/tests/gen7-2d-copy.batch`
- **Purpose:** Binary Gen7 2D BLT/copy batch fixture.
- **Important symbols/config:** Encodes a short copy+flush+end command list.
- **Dependencies/integration:** Decoded and compared via `gen7-2d-copy.batch-ref.txt`/`.sh`.
- **Risks/study notes:** Minimal stream is good for isolating BLT decode regressions, but limited coverage of 3D path.

## `sources/graphics/drm/intel/tests/gen7-2d-copy.batch-ref.txt`
- **Purpose:** Expected decode for Gen7 2D copy.
- **Important symbols/config:** `XY_SRC_COPY_BLT` (format 8888, 100x100 region), `MI_FLUSH_DW`, `MI_BATCH_BUFFER_END`.
- **Dependencies/integration:** Serves as focused BLT-engine decode regression case.
- **Risks/study notes:** Address values are literal in fixture; not functional GPU execution tests, only decode-text correctness tests.

## `sources/graphics/drm/intel/tests/gen7-2d-copy.batch.sh`
- **Purpose:** Runs decode check for Gen7 2D fixture.
- **Important symbols/config:** Standard decode + optional diff dump flow.
- **Dependencies/integration:** Same harness pattern as all batch scripts.
- **Risks/study notes:** Script duplication risk; good candidate for one shared helper wrapper.

## `sources/graphics/drm/intel/tests/gen7-3d.batch`
- **Purpose:** Binary Gen7 3D batch fixture.
- **Important symbols/config:** Raw binary; references show many Gen7-era state packets and pointer programming.
- **Dependencies/integration:** Validated through `test_decode` and ref file.
- **Risks/study notes:** Dense state setup means subtle decode bitfield bugs may only appear in specific lines.

## `sources/graphics/drm/intel/tests/gen7-3d.batch-ref.txt`
- **Purpose:** Golden decode output for Gen7 3D stream.
- **Important symbols/config:** Gen7 packet families (`3DSTATE_URB_*`, `3DSTATE_PS`, `3DSTATE_SBE`, per-stage binding/sampler pointers), depth/HiZ/stencil state packets, `PIPE_CONTROL`, and final primitive submission.
- **Dependencies/integration:** Critical fixture for newer-gen command parser coverage versus legacy Gen4/5/6 streams.
- **Risks/study notes:** Contains many zeroed/disabled stage configs (HS/DS/GS mostly off), so it validates baseline pipeline programming more than advanced tessellation behavior.

## `sources/graphics/drm/intel/tests/gen7-3d.batch.sh`
- **Purpose:** Runner script for Gen7 3D fixture.
- **Important symbols/config:** Same filename-derivation and diff behavior as peers.
- **Dependencies/integration:** Depends on local `test_decode` binary and ref text.
- **Risks/study notes:** No strict shell options (`set -e` etc.); partial failures may not always stop immediately.

## `sources/graphics/drm/intel/tests/gm45-3d.batch`
- **Purpose:** Binary GM45-specific 3D batch fixture (pre-Gen5 era variant).
- **Important symbols/config:** Raw bytes; detailed semantics in `.batch-ref.txt`.
- **Dependencies/integration:** Decoder regression input for GM45 command interpretation.
- **Risks/study notes:** Hardware-specific fence/state encodings differ from Gen4/5, so cross-gen assumptions in decoder can break this case first.

## `sources/graphics/drm/intel/tests/gm45-3d.batch-ref.txt`
- **Purpose:** Expected decoded output for GM45 3D stream.
- **Important symbols/config:** Similar draw structure to Gen4/5 but with GM45-specific `URB_FENCE` values and packet field interpretations; repeated pointer/constant-buffer changes across draw phases.
- **Dependencies/integration:** Ensures decoder supports GM45 nuances, not just generic Gen4-ish paths.
- **Risks/study notes:** Good comparison target against `gen4-3d.batch-ref.txt` for identifying platform-specific decode differences (especially fence sizing and state programming).

## `sources/graphics/drm/intel/tests/gm45-3d.batch.sh`
- **Purpose:** GM45 fixture decode test wrapper.
- **Important symbols/config:** Same mismatch handling and unified diff output pattern.
- **Dependencies/integration:** Uses `test_decode` + reference text.
- **Risks/study notes:** Consistency with other scripts is good, but repeated boilerplate raises maintenance overhead.

## `sources/graphics/drm/intel/tests/test-batch.sh`
- **Purpose:** Generic batch-test wrapper template identical to per-fixture scripts.
- **Important symbols/config:** Name-based target resolution (`$0` without `.sh`), decode run, conditional dump and diff.
- **Dependencies/integration:** Core helper behavior mirrored by all `*-3d.batch.sh`/`*-copy.batch.sh` scripts.
- **Risks/study notes:** Since logic is duplicated, this file can drift from others; centralizing invocation logic would reduce inconsistency risk.

