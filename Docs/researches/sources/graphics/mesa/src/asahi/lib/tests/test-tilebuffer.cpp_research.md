# Research: sources/graphics/mesa/src/asahi/lib/tests/test-tilebuffer.cpp

Source group: `group-020805-0a2962ebe130`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/asahi/lib/tests/test-packing.cpp`

- **Purpose:** Unit-tests low-level AGX packing helpers for LOD field encoding/decoding and group-based integer compression logic (likely bitfield-oriented command packing utilities).
- **Important symbols/configuration:**
  - `lod_cases[]`: table-driven cases for clamp/exact behavior across `-INF..+INF`; expected encoded values in a 10-bit-ish range (`0x00` to `0x380`).
  - `group_cases[]`: table-driven cases for `__gen_to_groups`/`__gen_from_groups` around boundaries and wrap behavior for `{group_size=16, length=4}`.
  - `TEST(LODClamp, Encode/Decode)`, `TEST(Groups, Encode/Decode)`.
  - Uses `ARRAY_SIZE`, `ALIGN_POT`, and `memcpy` into `uint32_t` before unpack.
- **Dependencies:**
  - Internal header: `agx_pack.h` (defines `__gen_pack_lod`, `__gen_unpack_lod`, `__gen_to_groups`, `__gen_from_groups`, macros).
  - Test framework: GoogleTest (`gtest/gtest.h`).
- **Integration role:** Guards correctness of packing primitives used by generated/handwritten AGX command encoding; catches regressions in clamping, quantization boundaries, and group-field semantics.
- **Risks/gaps observed:**
  - Decode test skips `inexact` LOD cases, so rounding behavior is not deeply specified.
  - Group tests only cover one parameterization (`16,4`), limiting confidence for other group sizes/bit lengths.
  - Wraparound case (`241 -> 0x0`) is validated for encode; broader overflow semantics are not documented in-test.
- **Study notes:**
  - LOD encoding clamps negatives to zero and upper range to `14.0` (`0x380`).
  - Group decode expectation uses `ALIGN_POT(value, group_size)` with minimum clamp to one group when `value==0`; this reveals intended “encoded zero means max/wrap, not literal zero” style behavior.

## FILE: `sources/graphics/mesa/src/asahi/lib/tests/test-tilebuffer.cpp`

- **Purpose:** Validates AGX tilebuffer layout construction and total memory sizing across sample counts and MRT format mixes, including alignment and spill scenarios.
- **Important symbols/configuration:**
  - `struct test` captures:
    - `nr_samples`
    - up to 8 `pipe_format`s
    - expected `agx_tilebuffer_layout` (`_offset_B`, `sample_size_B`, `nr_samples`, `tile_size`, optional `spilled[]`)
    - `total_size`
  - `tests[]` includes cases: simple, MSAA 2x/4x, multi-render-target (MRT), alignment-sensitive MRT, and forced spill with 8 x `R32_FLOAT`.
  - Core API under test:
    - `agx_build_tilebuffer_layout(formats, nr_cbufs, nr_samples, false)`
    - `agx_tilebuffer_total_size(&layout)`
- **Dependencies:**
  - `agx_tilebuffer.h` for layout types/builders.
  - `util/format/u_format.h` and Gallium `PIPE_FORMAT_*` enums.
  - GoogleTest.
- **Integration role:** Regression net for render-target tiling policy: per-RT byte offsets, per-sample stride, tile dimension changes under MSAA, and memory budget calculations used by render pass setup.
- **Risks/gaps observed:**
  - Tests compare explicit expected constants; brittle if hardware policy intentionally changes.
  - `spilled[]` is specified in one case but not asserted directly in loop (offsets/sizes are asserted); spill policy coverage may be partial.
  - Only `agx_build_tilebuffer_layout(..., false)` path is tested; alternate boolean path is unexercised here.
- **Study notes:**
  - MSAA scaling is handled partly by reducing `tile_size` (e.g., 32x32 -> 32x16 -> 16x16) while keeping total tilebuffer size constant in several cases.
  - MRT ordering/packing is not monotonic by attachment index (`_offset_B` can reorder for packing/alignment efficiency).
  - Total size check is against expected fixture layout (`tests[i].layout`) rather than `actual`, so fixture correctness is central to signal quality.

