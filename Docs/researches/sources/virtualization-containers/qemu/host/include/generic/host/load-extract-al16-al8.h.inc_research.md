# Research: sources/virtualization-containers/qemu/host/include/generic/host/load-extract-al16-al8.h.inc

Source group: `group-036197-9f6eabd939e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/host/include/generic/host/atomic128-cas.h.inc`

- Purpose: Generic 128-bit atomic compare/exchange and RMW helpers (`cmpxchg`, `xchg`, `fetch_and`, `fetch_or`) selected by host capability macros.
- Important symbols/config:
  - `CONFIG_ATOMIC128`: uses `__atomic_*`/`qatomic_*` path with `__ATOMIC_SEQ_CST`.
  - `CONFIG_CMPXCHG128`: fallback using `__sync_val_compare_and_swap_16` loops.
  - `HAVE_CMPXCHG128`: capability flag (`1` when supported, else `0`).
  - `QEMU_ERROR("unsupported atomic")`: compile-time/error fallback when neither feature exists.
  - `ATTRIBUTE_ATOMIC128_OPT`, `Int128Alias`, `Int128Aligned`: ABI/type helpers expected from surrounding QEMU headers.
- Dependencies:
  - Compiler builtins: `__builtin_assume_aligned`, `__atomic_compare_exchange_n`, `__sync_*`.
  - QEMU atomics wrappers: `qatomic_cmpxchg__nocheck`.
  - Int128 utility/types defined elsewhere.
- Integration role: Core primitive layer for generic host backend; higher-level 128-bit load/store and insert/extract helpers rely on these atomic RMW operations.
- Risks:
  - Hard alignment assumption (`16` bytes); misuse can become UB or miscompiled.
  - Spin loops under contention can starve/impact latency.
  - Mixed atomic APIs (`__atomic` vs `__sync`) have subtle memory-order semantics differences across toolchains.
- Study notes:
  - `xchg`/bitwise ops intentionally use weak CAS in loop to avoid double-looping on platforms where weak CAS may spuriously fail.
  - `CONFIG_ATOMIC128` path is stricter and cleaner than legacy `__sync_*` path.

## `sources/virtualization-containers/qemu/host/include/generic/host/atomic128-ldst.h.inc`

- Purpose: Generic 128-bit atomic load/store support split into RO and RW capability modes.
- Important symbols/config:
  - `HAVE_ATOMIC128_RO`, `HAVE_ATOMIC128_RW`: advertised capability matrix.
  - `CONFIG_ATOMIC128`: full RO+RW support (`atomic16_read_ro`, `atomic16_read_rw`, `atomic16_set` via `qatomic_*__nocheck`).
  - `CONFIG_CMPXCHG128`: RW only; `read_rw` emulated through `atomic16_cmpxchg(z,z)`, `set` via CAS loop.
  - Error stubs via `QEMU_ERROR("unsupported atomic")` for unsupported paths.
- Dependencies:
  - `atomic16_cmpxchg` from CAS header.
  - QEMU `qatomic_read__nocheck`/`qatomic_set__nocheck`.
  - `int128_make64`, `Int128Aligned`.
- Integration role: Provides load/store facade used by helpers that need atomic 128-bit snapshot/update while adapting behavior to host capabilities.
- Risks:
  - `read_rw` cmpxchg-with-zero trick relies on safe no-op replacement semantics.
  - CAS-loop store can spin under contention.
  - `read_ro` explicitly unavailable in cmpxchg-only mode; callers must respect capability macros.
- Study notes:
  - Capability split is intentional: some hosts can do atomic RMW without lock-free atomic RO load instruction.

## `sources/virtualization-containers/qemu/host/include/generic/host/bufferiszero.c.inc`

- Purpose: Generic acceleration table for zero-buffer checks.
- Important symbols/config:
  - `accel_table[1] = { buffer_is_zero_int_ge256 }`.
  - `best_accel()` fixed to `0`.
- Dependencies:
  - `biz_accel_fn` type and `buffer_is_zero_int_ge256` implementation from surrounding compilation unit.
- Integration role: Minimal generic backend chooses a single acceleration strategy (likely optimized for length >= 256).
- Risks:
  - No runtime feature dispatch; may leave performance on table vs arch-specific implementations.
- Study notes:
  - This is effectively a baseline/default backend stub.

## `sources/virtualization-containers/qemu/host/include/generic/host/cpuinfo.h`

- Purpose: Placeholder header indicating no host-specific CPU identification for generic host target.
- Important symbols/config: none declared in this file.
- Dependencies: none direct.
- Integration role: Satisfies include/interface expectations so generic host build can proceed without CPU probing hooks.
- Risks:
  - Any code expecting host CPU feature discovery must be gated elsewhere.
- Study notes:
  - Intentional “no-op” host specialization point.

## `sources/virtualization-containers/qemu/host/include/generic/host/load-extract-al16-al8.h.inc`

- Purpose: Atomically load up to 8 unaligned bytes with boundary-aware atomicity (16-byte or 8-byte path).
- Important symbols/config:
  - `load_atom_extract_al16_or_al8(void *pv, int s)`.
  - Offset/shift logic: `o = pi & 7`, `shr` depends on `HOST_BIG_ENDIAN`.
  - Branch on `pi & 8`:
    - true: compose 128-bit value from two atomic 64-bit reads (`qatomic_read__nocheck`).
    - false: single 128-bit atomic read (`atomic16_read_ro`).
- Dependencies:
  - `atomic16_read_ro`.
  - Int128 helpers: `int128_make128`, `int128_urshift`, `int128_getlo`.
  - Endianness macro `HOST_BIG_ENDIAN`.
- Integration role: Supports safe partial-width unaligned loads in emulation/memory helpers where atomicity across boundaries matters.
- Risks:
  - Requires correct caller contract (`s <= 8`); no internal validation.
  - Boundary math and endian-dependent shift are error-prone if reused incorrectly.
  - Alignment assumptions (`assume_aligned` with offset) rely on precise pointer provenance.
- Study notes:
  - Key policy: if access stays within one 16-byte block, provide 16-byte atomicity; if crossing 16-byte boundary, fall back to two 8-byte atomics.

## `sources/virtualization-containers/qemu/host/include/generic/host/store-insert-al16.h.inc`

- Purpose: Atomic masked insert of bits into a 128-bit word (`store_atom_insert_al16`).
- Important symbols/config:
  - Inputs: destination pointer `ps`, pre-shifted `val`, mask `msk`.
  - Operation: `new = (old & ~msk) | val`, retried until CAS succeeds.
  - `CONFIG_ATOMIC128` path uses `__atomic_compare_exchange_n` with `__ATOMIC_RELAXED`.
  - Non-`CONFIG_ATOMIC128` path uses `atomic16_cmpxchg` loop.
- Dependencies:
  - Int128 ops: `int128_not/and/or/ne`.
  - `atomic16_cmpxchg` for fallback.
  - `__builtin_assume_aligned`.
- Integration role: Write-side companion to extract/load helpers; enables atomic field updates inside a 128-bit container.
- Risks:
  - Relaxed ordering in fast path is intentional but subtle; correctness depends on higher-level synchronization.
  - CAS loops can spin under contention.
  - Assumes pointer is 16-byte aligned.
- Study notes:
  - Fast path comment explicitly states barrier avoidance under `CONFIG_ATOMIC128`; this is a performance/ordering tradeoff worth validating against call-site memory model assumptions.

