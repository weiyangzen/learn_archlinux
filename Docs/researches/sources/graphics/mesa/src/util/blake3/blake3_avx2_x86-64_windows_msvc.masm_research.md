# Research: sources/graphics/mesa/src/util/blake3/blake3_avx2_x86-64_windows_msvc.masm

Source group: `group-021774-2b8db31ae551`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/util/blake3/README`
- **Purpose:** Documents that this directory is a vendored local copy of upstream BLAKE3 `1.8.2` with Mesa-specific deltas.
- **Important config/details:** Lists explicit local changes: `.asm`→`.masm` rename for Meson, `blake3_hasher` struct naming tweak, `static` on `blake3_hash4_neon`, hidden visibility wrapper header for assembly, and removal of `BLAKE3_PRIVATE` from subtree helpers.
- **Dependencies:** Upstream sync policy with `BLAKE3-team/BLAKE3` tag `1.8.2`; Meson build behavior constraints.
- **Integration role:** Serves as the maintenance contract for downstream patches so future upstream resyncs can preserve Mesa-required build/link behavior.
- **Risks:** Patch drift from upstream; assembly filename/build-system coupling can break non-Meson or cross-platform build assumptions if changed inconsistently.
- **Study notes:** Treat this file as authoritative for why local symbols/filenames differ from upstream.

## FILE: `sources/graphics/mesa/src/util/blake3/blake3.c`
- **Purpose:** Core BLAKE3 hasher implementation (init/update/finalize/XOF), chunk processing, Merkle tree CV stack management, and SIMD-friendly subtree compression orchestration.
- **Important symbols/configuration:**
  - `chunk_state_*` helpers manage per-chunk buffering/compression.
  - `output_t`, `output_chaining_value`, `output_root_bytes` separate internal CV computation from root/XOF output.
  - `compress_chunks_parallel`, `compress_parents_parallel`, `blake3_compress_subtree_wide`, `compress_subtree_to_parent_node` drive wide-tree hashing.
  - `hasher_merge_cv_stack` + `hasher_push_cv` implement **lazy merging** semantics.
  - `blake3_hasher_update_base(..., bool use_tbb)` optionally enables TBB path (`BLAKE3_USE_TBB`).
- **Dependencies:** `blake3.h`, `blake3_impl.h`, and lower-level primitives (`blake3_compress_in_place`, `blake3_hash_many`, `blake3_xof_many`, `blake3_compress_xof`, `IV`, flags/constants).
- **Integration role:** Main portable logic layer above CPU-specific backends; controls correctness of chunk/tree/root flagging and final output semantics.
- **Risks:**
  - Any bug in lazy-merge/tree-boundary logic can silently produce wrong digests.
  - Subtree splitting and counter arithmetic are sensitive to off-by-one/power-of-two invariants.
  - TBB conditional path must stay behavior-identical to non-TBB recursion.
- **Study notes:** Focus first on `blake3_hasher_update_base` + `blake3_hasher_finalize_seek`; they encode most correctness-critical control flow.

## FILE: `sources/graphics/mesa/src/util/blake3/blake3.h`
- **Purpose:** Public C API and data-structure definitions for the embedded BLAKE3 hasher.
- **Important symbols/configuration:**
  - Constants: `BLAKE3_VERSION_STRING`, `*_LEN`, `BLAKE3_MAX_DEPTH`.
  - Types: `blake3_chunk_state`, `struct blake3_hasher` (named struct is a local Mesa delta), CV stack sized as `(BLAKE3_MAX_DEPTH + 1) * BLAKE3_OUT_LEN` for lazy merging.
  - APIs: init/keyed/derive-key/update/finalize/finalize_seek/reset.
- **Dependencies:** Standard integer/size headers; implementation in `blake3.c`.
- **Integration role:** Stable interface consumed by Mesa code and backend files; structure layout must match implementation assumptions.
- **Risks:** ABI/layout mismatch if headers and implementation diverge; changing constants or struct fields breaks hash correctness/state management.
- **Study notes:** The comment on `+1` CV stack entry explains a key behavioral difference vs reference implementation.

## FILE: `sources/graphics/mesa/src/util/blake3/blake3_avx2.c`
- **Purpose:** AVX2 intrinsic backend for parallel BLAKE3 compression over up to 8 inputs at once.
- **Important symbols/configuration:**
  - `DEGREE 8` lane width.
  - Vector helpers (`loadu/storeu/addv/xorv/rot*`), `round_fn`, `transpose_vecs`, `transpose_msg_vecs`, `load_counters`.
  - `blake3_hash8_avx2` processes one 8-way batch; `blake3_hash_many_avx2` loops batches then falls back for tail.
  - Tail dispatch: SSE4.1 (`blake3_hash_many_sse41`) unless `BLAKE3_NO_SSE41`, then portable.
- **Dependencies:** `blake3_impl.h`, AVX2 intrinsics (`<immintrin.h>`), constants like `MSG_SCHEDULE`, `IV`.
- **Integration role:** High-performance C path and compatibility fallback bridge between AVX2 and narrower backends.
- **Risks:** SIMD transpose/counter/carry logic is fragile; flag/counter mistakes affect deterministic digest output across lanes.
- **Study notes:** Verify equivalence with portable path on mixed `num_inputs` (8+n tails) and `increment_counter` true/false.

## FILE: `sources/graphics/mesa/src/util/blake3/blake3_avx2_x86-64_unix.S`
- **Purpose:** Hand-written x86-64 AVX2 assembly implementation of `blake3_hash_many_avx2` for Unix-like targets.
- **Important symbols/configuration:**
  - Exports both `_blake3_hash_many_avx2` and `blake3_hash_many_avx2`.
  - Includes `mesa_blake3_visibility.h`; symbols marked `HIDDEN` (Mesa-local visibility hardening).
  - CET/ELF handling (`_CET_ENDBR`, GNU-stack note).
  - Embedded constants (`ADD0/ADD1`, IV vectors, rotations, masks).
  - Processes 8-way blocks, then explicit 4/2/1 tail paths.
- **Dependencies:** SysV x86-64 ABI, AVX2 instruction set, assembler/preprocessor features, Mesa visibility header.
- **Integration role:** Max-performance backend likely chosen by runtime/compile-time dispatch from common BLAKE3 impl layer.
- **Risks:** Extremely high maintenance complexity; ABI/prologue mistakes or visibility/export mismatch can cause hard-to-debug crashes/link errors.
- **Study notes:** Read as algorithmically equivalent to `blake3_avx2.c`; use C version as reference when auditing rounds/transposes.

## FILE: `sources/graphics/mesa/src/util/blake3/blake3_avx2_x86-64_windows_gnu.S`
- **Purpose:** GNU assembler (MinGW/Windows) AVX2 implementation of `blake3_hash_many_avx2`.
- **Important symbols/configuration:**
  - Windows x64 calling convention adaptation (`rcx/rdx/r8/r9` argument mapping and stack args).
  - Saves/restores non-volatile SIMD registers (`xmm6`-`xmm15`) per Windows ABI.
  - Same 8-way core with 4/2/1 tail handling and embedded constants in `.rdata`.
- **Dependencies:** Windows x64 ABI, GNU assembler syntax, AVX2 support.
- **Integration role:** Windows GNU toolchain-specific performance backend matching Unix/MSVC functional behavior.
- **Risks:** ABI correctness is critical; mismatch with SysV/MSVC variants can produce platform-only failures or corrupted state.
- **Study notes:** Compare with Unix and MSVC assembly for parity; most differences are ABI/scaffolding, not algorithm.

## FILE: `sources/graphics/mesa/src/util/blake3/blake3_avx2_x86-64_windows_msvc.masm`
- **Purpose:** MASM-format AVX2 implementation for MSVC toolchains, functionally matching other AVX2 assembly backends.
- **Important symbols/configuration:**
  - `public _blake3_hash_many_avx2` and `public blake3_hash_many_avx2`.
  - MASM sections (`_TEXT`, `_RDATA`) and PROC/ENDP structure.
  - Windows ABI handling and preservation of non-volatile SIMD regs.
  - Same multi-stage processing: bulk 8, then final 7 split into 4/2/1.
- **Dependencies:** MASM assembler, Windows x64 ABI, AVX2-capable CPU/toolchain settings.
- **Integration role:** Required for MSVC builds; tied to README-noted `.masm` rename for Meson compatibility.
- **Risks:** Triple-maintenance risk across C intrinsics + Unix asm + GNU asm + MASM; tiny divergence can cause platform-specific digest mismatches.
- **Study notes:** Treat as mechanically parallel to GNU Windows `.S`; useful to diff both when validating future edits.

