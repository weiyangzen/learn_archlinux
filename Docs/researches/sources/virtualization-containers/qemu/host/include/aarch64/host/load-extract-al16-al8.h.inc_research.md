# Research: sources/virtualization-containers/qemu/host/include/aarch64/host/load-extract-al16-al8.h.inc

Source group: `group-036195-e06f4b6f05c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/host/include/aarch64/host/atomic128-cas.h.inc`

- **Purpose:** Provides AArch64 implementations of 128-bit atomic RMW/CAS operations when compiler builtins are unavailable/inadequate.
- **Important symbols/configuration:**
  - Compile-time switch: `#if defined(CONFIG_ATOMIC128) || defined(CONFIG_CMPXCHG128)` falls back to generic implementation.
  - Local implementations: `atomic16_cmpxchg`, `atomic16_xchg`, `atomic16_fetch_and`, `atomic16_fetch_or`.
  - Capability defines at end: `CONFIG_CMPXCHG128`, `HAVE_CMPXCHG128`.
- **Dependencies:** `Int128` helpers (`int128_getlo/gethi/make128`), AArch64 inline asm (`ldaxp/stlxp`, `ldxp/stxp`-style semantics via acquire/release pair), memory model expectations from `docs/devel/atomics.rst`.
- **Integration role:** Low-level host atomic primitive layer used by higher-level atomic helpers; establishes 128-bit compare/exchange and bitwise RMW support on AArch64.
- **Risks/edge cases:**
  - Correctness depends on alignment and LL/SC forward progress under contention.
  - Uses explicit `"memory"`/`"cc"` clobbers; mistakes here would break ordering.
  - Behavior is architecture/compiler sensitive; fallback path split by config must match build system assumptions.
- **Study notes:** Compare ordering guarantees of `ldaxp/stlxp` vs generic path; trace where `HAVE_CMPXCHG128` gates higher layers.

---

### `sources/virtualization-containers/qemu/host/include/aarch64/host/atomic128-ldst.h.inc`

- **Purpose:** Implements 128-bit atomic load/store primitives with runtime FEAT_LSE2 detection.
- **Important symbols/configuration:**
  - `HAVE_ATOMIC128_RO (cpuinfo & CPUINFO_LSE2)` and `HAVE_ATOMIC128_RW 1`.
  - `atomic16_read_ro`, `atomic16_read_rw`, `atomic16_set`.
  - Runtime branch on `cpuinfo & CPUINFO_LSE2`.
- **Dependencies:** `host/cpuinfo.h` (`cpuinfo`, `CPUINFO_LSE2`), `tcg/debug-assert.h`, `Int128` helpers, AArch64 asm (`ldp/stp`, `ldxp/stxp` loops).
- **Integration role:** Core 128-bit load/store backend; enables safe non-tearing semantics even when direct compiler `__atomic_*_16` is unreliable.
- **Risks/edge cases:**
  - Assumes required alignment for atomic `ldp/stp` under LSE2.
  - Non-LSE2 path uses load+store-exclusive loop even for reads (`read_rw`) to avoid tearing; higher cost and potential contention sensitivity.
  - `HAVE_ATOMIC128_RW` is unconditional, so callers must trust this fallback.
- **Study notes:** Verify where `read_ro` vs `read_rw` is selected; inspect how `cpuinfo` initialization timing is enforced before use.

---

### `sources/virtualization-containers/qemu/host/include/aarch64/host/bufferiszero.c.inc`

- **Purpose:** AArch64/NEON-accelerated `buffer_is_zero` implementation.
- **Important symbols/configuration:**
  - Guarded by `#ifdef __ARM_NEON`; otherwise includes generic implementation.
  - `REASSOC_BARRIER` macro prevents compiler reassociation of vector OR reduction chains.
  - `buffer_is_zero_simd` and `accel_table` selecting SIMD path; `best_accel() 1`.
- **Dependencies:** NEON intrinsics (`vld1q_u32`, `vmaxvq_u32`), QEMU alignment macro (`QEMU_ALIGN_PTR_DOWN`), `unlikely`, function pointer type `biz_accel_fn`, fallback helper `buffer_is_zero_int_ge256`.
- **Integration role:** Host-optimized accelerator implementation plugged into existing zero-buffer detection dispatch.
- **Risks/edge cases:**
  - Pointer arithmetic and head/tail handling are tight; off-by-one bugs would be severe.
  - Requires assumptions about minimum length handled by selected accel function set.
  - Compiler optimization behavior is explicitly managed; removing barriers could regress correctness/perf.
- **Study notes:** Confirm caller length thresholds before this path runs; benchmark impact of reassociation barriers on modern compilers.

---

### `sources/virtualization-containers/qemu/host/include/aarch64/host/cpuinfo.h`

- **Purpose:** Defines host CPU feature bitmask interface for AArch64.
- **Important symbols/configuration:**
  - Feature bits: `CPUINFO_LSE`, `CPUINFO_LSE2`, `CPUINFO_AES`, `CPUINFO_PMULL`, `CPUINFO_BTI`; plus `CPUINFO_ALWAYS`.
  - Global state: `extern unsigned cpuinfo;`
  - Init API: `unsigned cpuinfo_init(void);`
- **Dependencies:** Used by host-optimized code paths needing runtime feature detection.
- **Integration role:** Central capability contract consumed by atomic and crypto/other host-specific fast paths.
- **Risks/edge cases:**
  - Constructor ordering caveat is explicit: direct `cpuinfo` use in other constructors is unsafe; must call `cpuinfo_init()`.
  - Incorrect feature detection propagates to wrong asm path selection.
- **Study notes:** Locate definition/constructor of `cpuinfo` and audit all constructor-time consumers for compliance.

---

### `sources/virtualization-containers/qemu/host/include/aarch64/host/load-extract-al16-al8.h.inc`

- **Purpose:** Loads up to 8 bytes from potentially unaligned address by atomically reading a surrounding 128-bit region and extracting the subfield.
- **Important symbols/configuration:**
  - Function: `load_atom_extract_al16_or_al8(void *pv, int s)`.
  - Computes aligned base via `pi & ~7`, shift `shr = (pi & 7) * 8`, then `ldp` + cross-lane combine.
  - Asserts `HAVE_ATOMIC128_RO` (implies FEAT_LSE2 path expectation).
- **Dependencies:** `host/cpuinfo.h`, `tcg/debug-assert.h`, macro `HAVE_ATOMIC128_RO` (defined in atomic128 load/store header), AArch64 `ldp`.
- **Integration role:** Supports atomic subword extraction semantics for accesses that may straddle 8-byte boundaries while relying on 128-bit atomic read capability.
- **Risks/edge cases:**
  - Header-level coupling: uses `HAVE_ATOMIC128_RO` without defining it locally; include-order dependence.
  - Cast to `__int128_t *` with `pi & ~7` relies on surrounding memory validity for full 16-byte load.
  - Endianness assumptions are implicit in shift/combine logic.
- **Study notes:** Trace include graph to confirm `HAVE_ATOMIC128_RO` availability; verify callers guarantee valid over-read window and alignment contract.

---

### `sources/virtualization-containers/qemu/host/include/aarch64/host/store-insert-al16.h.inc`

- **Purpose:** Atomically inserts masked value bits into a 128-bit target using LL/SC loop.
- **Important symbols/configuration:**
  - Function: `store_atom_insert_al16(Int128 *ps, Int128 val, Int128 msk)` with `ATTRIBUTE_ATOMIC128_OPT`.
  - Build-time endianness check: `qemu_build_assert(!HOST_BIG_ENDIAN)`.
  - Sequence: `ldxp` -> `bic` clear masked bits -> `orr` insert new bits -> `stxp` retry loop.
- **Dependencies:** `Int128` helpers, `qemu_build_assert`, `HOST_BIG_ENDIAN`, AArch64 exclusive pair instructions.
- **Integration role:** Specialized atomic update primitive for partial-field writes inside 128-bit objects.
- **Risks/edge cases:**
  - Explicitly little-endian only.
  - LL/SC retry loops may suffer under contention.
  - Memory-order semantics are implicit (no acquire/release variant used here), so correctness depends on surrounding protocol.
- **Study notes:** Check callers for required ordering guarantees; compare with any generic/store-insert variants for semantic parity.

