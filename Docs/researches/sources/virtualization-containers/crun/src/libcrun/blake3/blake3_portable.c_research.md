# Research: sources/virtualization-containers/crun/src/libcrun/blake3/blake3_portable.c

Source group: `group-029464-c64b61761235`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/src/libcrun/blake3/LICENSE`
- **Purpose:** Declares upstream BLAKE3 licensing as dual-option: **CC0-1.0 (public-domain dedication fallback license)** or **Apache-2.0**.
- **Important terms/configuration:** Apache-2.0 sections cover redistribution conditions, attribution/NOTICE handling, patent grant/termination, warranty disclaimer, and liability limits.
- **Dependencies:** Legal dependency for distribution/compliance, not runtime code.
- **Integration role:** Governs how `libcrun` can vendor and redistribute this BLAKE3 subtree.
- **Risks:** Packaging mistakes (missing license text/NOTICE where required under chosen path), and contributor misunderstanding of patent/trademark scope.
- **Study notes:** Treat this directory as third-party code with explicit license carry-through requirements in release artifacts.

## `sources/virtualization-containers/crun/src/libcrun/blake3/blake3.c`
- **Purpose:** Core high-level BLAKE3 hasher implementation: chunk state management, Merkle tree CV stack logic, update/finalize paths, and XOF output generation.
- **Important symbols/configuration:**  
  `blake3_hasher_init*`, `blake3_hasher_update`, `blake3_hasher_finalize(_seek)`, `chunk_state_*`, `compress_*_parallel`, `blake3_compress_subtree_wide`, `hasher_merge_cv_stack`, `hasher_push_cv`.  
  Uses flags (`CHUNK_START/END`, `PARENT`, `ROOT`, keyed/derive modes) from `blake3_impl.h`.
- **Dependencies:** Depends on public constants/types from `blake3.h` and low-level primitives (`blake3_compress_in_place`, `blake3_compress_xof`, `blake3_hash_many`, bit helpers) from `blake3_impl.h`.
- **Integration role:** This is the stateful hashing API surface used by callers; it orchestrates chunking/tree reduction over the portable compression backend.
- **Risks:**  
  Stateful object is not thread-safe for concurrent mutation.  
  Correctness depends on subtle invariants (lazy merging, stack length vs chunk counters, root-finalization timing).  
  Performance paths for SIMD/multi-chunk exist conceptually, but behavior is constrained by `blake3_simd_degree()` in this vendored build.
- **Study notes:** Focus on `update()` + `finalize_seek()` control flow and lazy-merging rationale comments; those explain most non-obvious behavior.

## `sources/virtualization-containers/crun/src/libcrun/blake3/blake3.h`
- **Purpose:** Public API/ABI header for embedding BLAKE3 in C/C++ code.
- **Important symbols/configuration:**  
  Export macros: `BLAKE3_API`, `BLAKE3_PRIVATE` (Windows DLL vs GCC visibility).  
  Constants: `BLAKE3_VERSION_STRING`, key/output/block/chunk sizes, `BLAKE3_MAX_DEPTH`.  
  Exposed structs: `blake3_chunk_state`, `blake3_hasher`.  
  Public functions: init variants, update, finalize, finalize_seek, reset, version.
- **Dependencies:** Standard integer/size headers only; implementation linked from `.c` files.
- **Integration role:** Contract boundary for `libcrun` or other consumers using this vendored hash.
- **Risks:** Exposed struct layout is part of ABI; changing fields/order breaks binary compatibility. Callers must pass valid buffers and lifecycle state correctly.
- **Study notes:** The API supports regular hash, keyed hash, and key-derivation contexts; `finalize_seek` enables extendable output.

## `sources/virtualization-containers/crun/src/libcrun/blake3/blake3_impl.h`
- **Purpose:** Internal implementation header: flags, platform/compiler feature macros, helper utilities, constants, and low-level function declarations.
- **Important symbols/configuration:**  
  `enum blake3_flags`, `IV`, `MSG_SCHEDULE`, `round_down_to_power_of_2`, `popcnt`, endian load/store helpers.  
  **libcrun-specific override:** forces portable behavior (`blake3_simd_degree()` returns `1`; portable aliases defined).
- **Dependencies:** Includes `blake3.h` and standard C headers; architecture/compiler intrinsics conditionally.
- **Integration role:** Shared internal contract between high-level tree logic (`blake3.c`) and compression backend (`blake3_portable.c` / optional SIMD backends).
- **Risks:** Macro/feature toggles can silently alter performance and code paths; forced degree=1 disables SIMD parallel throughput regardless of detected platform capability.
- **Study notes:** This file explains why the crun copy intentionally prioritizes portability/simplicity over SIMD optimization.

## `sources/virtualization-containers/crun/src/libcrun/blake3/blake3_portable.c`
- **Purpose:** Portable reference-style compression backend implementing BLAKE3 mixing/compression and `hash_many` without SIMD.
- **Important symbols/configuration:**  
  `g`, `round_fn`, `compress_pre`, `blake3_compress_in_place_portable`, `blake3_compress_xof_portable`, `hash_one_portable`, `blake3_hash_many_portable`.  
  Uses `MSG_SCHEDULE`, `IV`, and load/store helpers from `blake3_impl.h`.
- **Dependencies:** Pure C code plus shared internal helpers/macros.
- **Integration role:** Actual cryptographic primitive execution path used by this crun vendored build due to forced portable selection.
- **Risks:** Cryptographic code is correctness-sensitive; small edits can silently break digest compatibility. Side-channel hardening characteristics are not documented here, so avoid assumptions beyond upstream behavior.
- **Study notes:** Map functions to layers: `compress_pre` (state setup + rounds), `compress_in_place/xof` (output forms), `hash_many_portable` (batch wrapper used by tree logic).

