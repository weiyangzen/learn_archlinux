# Research: sources/gaming/wine/dlls/ntdll/tests/rtlbitmap.c

Source group: `group-019252-6553ba7220c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ntdll/tests/rtl.c`

### Purpose
Repository-scale conformance/regression test suite for `ntdll` `Rtl*`/`Ldr*` behavior in Wine, with heavy Windows-version compatibility checks (`ok`, `broken`, `todo_wine`, `win_skip`).

### Important symbols and configuration
- `InitFunctionPtrs()` dynamically resolves many `ntdll.dll` and `kernel32.dll` exports via `GetProcAddress` (no static import-lib assumption).
- Arch/config gates:
  - `__i386__` + fastcall wrappers for byte-swap entrypoints.
  - `__WINE_WINTERNL_H` fallback local type defs.
  - `is_win64` and WOW64 checks in error-mode tests.
- Large behavior tables:
  - `ipv4_tests[]`, `ipv6_tests[]`, `ipv6_ex_tests[]` define canonical/invalid parser cases, strict/non-strict expectations, and version quirks.
- Core helper families:
  - IP init/compare helpers (`init_ip4`, `init_ip6`, wide-char parity checks).
  - Generic-table helpers (`generic_compare_proc`, alloc/free, entry conversions).
  - Splay/RB-tree structure verifiers (`expect_splay_indices`, `rtl_rb_tree_put`).
  - Pointer encoding model (`encode_pointer`/`decode_pointer`) using process cookie.

### Dependencies
- Windows/NT headers: `winternl.h`, `ntifs.h`, `ntstatus.h`, IP headers, security/SID APIs.
- Wine test infrastructure: `wine/test.h`, `wine/rbtree.h`, `wine/asm.h`.
- Runtime APIs under test: loader, heap, compression (LZNT1), critical sections, SID/security descriptors, debug print/VEH, generic tables, splay trees, RB trees, network string conversions, pointer encoding.

### Integration role
- Acts as executable specification of expected NT semantics across many API families.
- Guards subtle ABI/behavioral parity with Windows (including legacy deviations) and prevents regressions in Wine `ntdll`.
- Serves as cross-component integration tests (loader notifications + imports + DllMain order, parser A/W parity, table/tree invariants).

### Risks / fragility
- Very high platform variance: expected outcomes differ by Windows version/arch (`broken`, `todo_wine` paths).
- Large literal test matrices are maintenance-heavy and easy to desync when parser behavior changes.
- Some tests intentionally avoid crashy inputs with `if (0)` blocks; safety relies on discipline.
- Loader notification tests patch module `EntryPoint` (powerful but brittle if loader internals evolve).

### Study notes
- Read by functional clusters, not linearly:
  1. Init/dynamic binding
  2. Memory/random/access/SID basics
  3. IPv4/IPv6 parse+format (largest behavioral matrix)
  4. Compression/decompression edge cases
  5. Loader/Dbg/heap internals
  6. Trees/tables (splay, RB, generic table)
- `START_TEST(rtl)` order is the best map of intended coverage.
- Pay attention to assertions that verify “no state mutation on failure” (important contract detail).

---

## FILE: `sources/gaming/wine/dlls/ntdll/tests/rtlbitmap.c`

### Purpose
Focused unit tests for `Rtl` bitmap primitives: bit set/clear, range queries, run detection, and bit-scan helpers.

### Important symbols and configuration
- `InitFunctionPtrs()` lazily resolves bitmap APIs from `ntdll`; tests are skipped when functions are unavailable.
- Shared fixtures:
  - `static BYTE buff[256];`
  - `static RTL_BITMAP bm;`
- Coverage highlights:
  - Initialization semantics (`RtlInitializeBitMap` must not mutate backing buffer).
  - Range operations (`RtlSetBits`, `RtlClearBits`) across byte/word boundaries.
  - Predicates (`RtlCheckBit`, `RtlAreBitsSet/Clear`).
  - Counting (`RtlNumberOfSetBits`, `RtlNumberOfClearBits`).
  - Search/mutate (`RtlFindSetBitsAndClear`, `RtlFindClearBitsAndSet`).
  - Run analysis (`RtlFindSetRuns/ClearRuns`, longest-run APIs).
  - Bit scans (`RtlFindMostSignificantBit`, `RtlFindLeastSignificantBit`).
  - Forward run finders (`RtlFindNextForwardRunSet/Clear`).

### Dependencies
- `winternl.h` definitions for bitmap structures/APIs.
- Wine test harness (`wine/test.h`).
- Runtime dependency on export availability in target `ntdll`.

### Integration role
- Provides compact regression checks for low-level bitmap mechanics used by allocators, schedulers, and resource maps in NT-style code.
- Validates boundary behavior (rounding, last-bit handling, crossing boundaries) that often causes silent corruption bugs.

### Risks / fragility
- Tests are compiled/executed only under `__WINE_WINTERNL_H`, so coverage depends on build config.
- Some function availability is OS/version-dependent; skipped tests can hide regressions if not tracked.
- Global shared buffer/bitmap fixture is simple but stateful; ordering assumptions matter.

### Study notes
- Start with `test_RtlSetBits` / `test_RtlClearBits` to understand bit numbering and span behavior.
- Then review run-oriented tests (`Find*Runs`, `FindLongestRun*`) for higher-level semantics.
- `START_TEST(rtlbitmap)` shows expected gating strategy: only run when base initializer and symbols are present.

