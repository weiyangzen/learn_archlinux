# Research: sources/virtualization-containers/qemu/host/include/loongarch64/host/load-extract-al16-al8.h.inc

Source group: `group-036199-b416d38c1f56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/host/include/loongarch64/host/atomic128-ldst.h.inc`

- **Purpose**: Provides LoongArch host-side 128-bit atomic load/store primitives (`atomic16_read_ro`, `atomic16_read_rw`, `atomic16_set`) using LSX inline assembly.
- **Important symbols/config**:
  - `HAVE_ATOMIC128_RO` and `HAVE_ATOMIC128_RW` gate support via `cpuinfo & CPUINFO_LSX`.
  - Uses `tcg_debug_assert(...)` to enforce runtime capability checks in debug builds.
  - Extract/pack helpers: `int128_make128`, `int128_getlo`, `int128_gethi`.
- **Dependencies**:
  - `host/cpuinfo.h` for feature flags and `cpuinfo`.
  - `tcg/debug-assert.h` for assertion enforcement.
  - LSX vector ops (`vld`, `vst`, `vpickve2gr.d`, `vinsgr2vr.d`) because compiler intrinsics/target attrs are noted as unavailable.
- **Integration role**: Backend implementation for QEMU host atomic abstraction on loongarch64 when LSX is present; used by higher-level atomic paths expecting 16-byte atomic behavior.
- **Risks**:
  - Hard dependence on correct runtime CPU feature detection.
  - Inline asm register/clobber constraints are architecture- and compiler-sensitive.
  - No fallback inside this file; callers must avoid these paths when LSX is absent.
- **Study notes**: Compare semantics with `docs/devel/atomics.rst` guarantees, especially what “RO” vs “RW” means for host atomic API contracts.

---

### FILE: `sources/virtualization-containers/qemu/host/include/loongarch64/host/bufferiszero.c.inc`

- **Purpose**: Accelerated `buffer_is_zero` implementations for loongarch64 using LSX (128-bit vectors) and LASX (256-bit vectors), plus dispatch selection.
- **Important symbols/config**:
  - `buffer_is_zero_lsx`, `buffer_is_zero_lasx` perform OR-reduction over head/tail and bulk blocks, returning early on non-zero lanes.
  - `accel_table[] = { buffer_is_zero_int_ge256, buffer_is_zero_lsx, buffer_is_zero_lasx }`.
  - `best_accel()` chooses index based on `cpuinfo_init()` and `CPUINFO_LASX`/`CPUINFO_LSX`.
- **Dependencies**:
  - Alignment helpers/macros like `QEMU_ALIGN_PTR_DOWN`.
  - CPU feature detection from `cpuinfo_init()` and `CPUINFO_*`.
  - Existing generic fallback `buffer_is_zero_int_ge256`.
- **Integration role**: Runtime CPU-dispatched fast-path in QEMU utility layer for zero-buffer checks, likely used in memory/migration/dirty-page related code paths where scan speed matters.
- **Risks**:
  - Pointer arithmetic assumes valid non-empty range handling by caller/context; edge-case length behavior depends on outer framework.
  - Tight asm loops/clobbers (`$f*`, `$fcc0`) are fragile across toolchains.
  - Feature mismatch (dispatch bug) would cause illegal instruction faults.
- **Study notes**: Verify how the surrounding `buffer_is_zero` framework constrains `len` and selects from `accel_table` to confirm safety for very small buffers.

---

### FILE: `sources/virtualization-containers/qemu/host/include/loongarch64/host/cpuinfo.h`

- **Purpose**: Defines loongarch64 host CPU capability flags and init interface.
- **Important symbols/config**:
  - Flags: `CPUINFO_ALWAYS`, `CPUINFO_LSX`, `CPUINFO_LASX`.
  - Global `extern unsigned cpuinfo;`.
  - `unsigned cpuinfo_init(void);` for safe constructor-order-independent initialization.
- **Dependencies**: Consumed by host-optimized code paths (atomics, buffer acceleration, etc.).
- **Integration role**: Central capability contract for runtime feature gating and dispatch.
- **Risks**:
  - Constructor ordering warning indicates direct global reads in constructors are unsafe; must use `cpuinfo_init()`.
  - Incorrect flag setup propagates to multiple optimized subsystems.
- **Study notes**: Track down `cpuinfo_init()` implementation to confirm probing mechanism and thread-safety/init idempotence.

---

### FILE: `sources/virtualization-containers/qemu/host/include/loongarch64/host/load-extract-al16-al8.h.inc`

- **Purpose**: Implements `load_atom_extract_al16_or_al8` for unaligned sub-8-byte loads using a 128-bit atomic read and bit extraction.
- **Important symbols/config**:
  - Input contract: `s <= 8`; behavior comment describes atomicity requirement based on 16-byte boundary crossing.
  - Uses `ptr_align = (Int128 *)(pi & ~7)` and shift/rotate-style combine `(l >> shr) | (h << (-shr & 63))`.
  - Requires `HAVE_ATOMIC128_RO` and checks with `tcg_debug_assert`.
- **Dependencies**:
  - `host/cpuinfo.h` for capability gating.
  - LSX asm load/extract sequence identical in style to atomic128 read path.
- **Integration role**: Helper in atomic emulation/access machinery for tricky unaligned loads while preserving required host atomicity level.
- **Risks**:
  - Correctness depends on alignment math and caller’s `s`/address assumptions.
  - No explicit use of `s` in extraction math here; likely caller handles masking/size truncation.
- **Study notes**: Examine call sites to confirm where size masking is applied and how 8-byte vs 16-byte atomic requirement is enforced end-to-end.

---

### FILE: `sources/virtualization-containers/qemu/host/include/loongarch64/host/store-insert-al16.h.inc`

- **Purpose**: Declares `store_atom_insert_al16` as unsupported on this target/configuration.
- **Important symbols/config**:
  - Function is declared with `QEMU_ERROR("unsupported atomic")`, making unsupported use a build-time/error-path signal.
- **Dependencies**: Relies on `QEMU_ERROR` macro semantics from QEMU headers.
- **Integration role**: Explicitly blocks/marks unavailable 128-bit atomic insert-store primitive for loongarch64 in this include path.
- **Risks**:
  - Any code path requiring this primitive on loongarch64 will fail to build/use this configuration.
- **Study notes**: Identify fallback paths or alternative atomic store-insert implementations in other architecture headers to understand intended behavior when this operation is needed.

