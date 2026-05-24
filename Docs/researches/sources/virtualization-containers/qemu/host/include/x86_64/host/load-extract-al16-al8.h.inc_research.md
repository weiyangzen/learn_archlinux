# Research: sources/virtualization-containers/qemu/host/include/x86_64/host/load-extract-al16-al8.h.inc

Source group: `group-036203-b121bfbed2a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/host/include/x86_64/host/atomic128-ldst.h.inc`

- **Purpose**
  - x86_64 implementation of 128-bit atomic load/store primitives (`Int128`) used when `CONFIG_INT128_TYPE` is enabled.
  - Works around known Clang lowering issue for `__atomic_load_n` on `-mcx16` (can become RMW `cmpxchg16b`).

- **Important symbols / configuration**
  - `X86Int128Union`: reinterpret carrier across `__m128i`, `__int128_t`, `Int128`.
  - `HAVE_ATOMIC128_RO`: runtime capability gate (`CPUINFO_ATOMIC_VMOVDQA`).
  - `HAVE_ATOMIC128_RW`: always `1` here (RW path always available via fallback CAS loop).
  - `atomic16_read_ro`, `atomic16_read_rw`, `atomic16_set`.
  - `#ifdef CONFIG_INT128_TYPE` with generic error-stub fallback include otherwise.

- **Dependencies**
  - `host/cpuinfo.h` (`cpuinfo`, feature bits).
  - `tcg/debug-assert.h` (`tcg_debug_assert`).
  - `<immintrin.h>` and inline asm (`vmovdqa`).
  - GCC/Clang builtins: `__builtin_assume_aligned`, `__sync_*_compare_and_swap_16`.

- **Integration role**
  - Core host-side primitive for 16-byte atomic operations used by higher-level atomic helpers.
  - Chooses fast SIMD load/store when hardware/runtime guarantees atomicity; otherwise uses CAS-based compatibility path.

- **Risks / caveats**
  - Correctness depends on 16-byte alignment assumptions (`__builtin_assume_aligned`); misuse is UB.
  - CAS store fallback does plain `old = *ptr_align` before CAS retry; relies on target/platform guarantees around that access pattern.
  - Runtime feature detection (`cpuinfo`) must be initialized correctly before use.

- **Study notes**
  - Read with `docs/devel/atomics.rst` for intended memory/atomic guarantees.
  - Compare RO vs RW semantics: RO path is strict feature-gated; RW path is “always possible” but may be slower.

---

### `sources/virtualization-containers/qemu/host/include/x86_64/host/bufferiszero.c.inc`

- **Purpose**
  - x86-optimized acceleration for `buffer_is_zero` checks using SIMD (`sse2`, optional `avx2`) for large buffers.

- **Important symbols / configuration**
  - `SSE_REASSOC_BARRIER`: empty asm barrier to prevent compiler reassociation of vector OR chains.
  - `buffer_zero_sse2` (`target("sse2")`), `buffer_zero_avx2` (`target("avx2")`, behind `CONFIG_AVX2_OPT`).
  - `accel_table[]`: ordered dispatch targets (`scalar/int`, SSE2, optional AVX2).
  - `best_accel()`: runtime selection via `cpuinfo_init()` and feature flags.

- **Dependencies**
  - `<immintrin.h>` intrinsics.
  - `QEMU_ALIGN_PTR_DOWN`, `unlikely`, `biz_accel_fn`, `buffer_is_zero_int_ge256` (declared elsewhere).
  - `host/cpuinfo` feature flags (`CPUINFO_SSE2`, `CPUINFO_AVX2`).

- **Integration role**
  - Acts as architecture-specific backend in a multi-implementation dispatch table.
  - Keeps portable fallback while using runtime CPU capability to select highest profitable SIMD path.

- **Risks / caveats**
  - Commented precondition: vectorized functions assume `len >= 256`; caller/dispatcher must enforce.
  - Heavy pointer arithmetic and unaligned head/tail loads require careful bounds discipline.
  - Target-specific functions rely on compiler honoring per-function ISA attributes in mixed-ISA build.

- **Study notes**
  - Algorithm is OR-reduction over chunks then compare-to-zero via movemask.
  - Barrier macro exists for optimizer control, not hardware memory ordering.

---

### `sources/virtualization-containers/qemu/host/include/x86_64/host/cpuinfo.h`

- **Purpose**
  - Central x86 host feature-bit definitions and initialization interface for runtime CPU capability detection.

- **Important symbols / configuration**
  - Bitmask constants: ISA (`SSE2`, `AVX1/2`, AVX512 subsets), bit-manip (`BMI1/2`, `LZCNT`, `POPCNT`), crypto (`AES`, `PCLMUL`, `GFNI`), atomic move capability (`CPUINFO_ATOMIC_VMOVDQA/VMOVDQU`), etc.
  - Global `extern unsigned cpuinfo;`
  - `cpuinfo_init()` API for safe constructor-order-independent access.

- **Dependencies**
  - Consumers across host x86 optimized code; this header itself is mostly standalone constants + extern/API.

- **Integration role**
  - Shared contract between CPU feature probing implementation and all runtime dispatch / fast-path gates.

- **Risks / caveats**
  - Constructor-order warning is explicit: direct `cpuinfo` use in other constructors can be unsafe.
  - Bit definitions must stay consistent with probe implementation; mismatch would silently mis-dispatch.

- **Study notes**
  - `CPUINFO_ALWAYS` ensures nonzero baseline state.
  - Distinguishes atomicity-related SIMD move capabilities from generic ISA bits, enabling fine-grained atomic-path gating.

---

### `sources/virtualization-containers/qemu/host/include/x86_64/host/load-extract-al16-al8.h.inc`

- **Purpose**
  - Implements atomic sub-word extraction (`s <= 8`) from a potentially unaligned address, with required atomicity of either 16-byte or 8-byte depending on boundary crossing.

- **Important symbols / configuration**
  - `load_atom_extract_al16_or_al8(void *pv, int s)` with `ATTRIBUTE_ATOMIC128_OPT`.
  - Uses `X86Int128Union` and 128-bit vector load (`vmovdqu`/`vmovdqa`) then shifts/extracts low 64 bits.
  - Runtime gate: `CPUINFO_ATOMIC_VMOVDQU`; alignment-based branch on `pi & 8`.
  - `#ifdef CONFIG_INT128_TYPE`; otherwise QEMU error stub declaration.

- **Dependencies**
  - `host/atomic128-ldst.h.inc` (union/type support and related atomics context).
  - `cpuinfo` feature bits.
  - `int128_urshift`, `int128_getlo` helpers (defined elsewhere in QEMU Int128 utilities).

- **Integration role**
  - Bridge primitive for safe atomic reads of small unaligned objects where host memory model requires stronger-than-natural alignment behavior.
  - Likely used in TCG/memory access helpers that must preserve guest-visible atomicity guarantees.

- **Risks / caveats**
  - `s` is documented but not validated in function body; misuse relies on upstream contract.
  - Correctness hinges on nuanced alignment/atomicity rule (`16-byte if not crossing 16B boundary, else 8-byte`).
  - Requires accurate runtime feature probing for `VMOVDQU` atomic support.

- **Study notes**
  - Key optimization idea: if `vmovdqu` is atomically safe on host, avoid unpredictable alignment branch.
  - `ptr_align = (pi & ~7)` intentionally limits misalignment cases to `%16 == 0 or 8`, simplifying branch logic.

