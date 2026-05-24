# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/power6/memset.S

Source group: `group-002975-f4726bcdbf98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power6/memcpy.S`

- **Purpose**
  - POWER6-specific `memcpy` for PPC64, optimized across size/alignment cases.
  - Returns original destination pointer in `r3`; aggressively tuned for throughput and boundary behavior on POWER6.

- **Important symbols / configuration**
  - `#define MEMCPY memcpy` override hook.
  - `ENTRY_TOCLESS (MEMCPY, 7)`, `END_GEN_TB`, `libc_hidden_builtin_def (memcpy)` integrate with glibc symbol/ABI machinery.
  - `.machine "power6"` selects instruction scheduling/ISA expectations.
  - Size split:
    - `<32` bytes: short-path binary decomposition with `lbz/lhz/lwz` + stores.
    - `>=32` bytes: alignment staging + doubleword/block loops.
  - Key path labels:
    - `.L2` short copy handling.
    - `.L0` aligned long-copy entry.
    - `L(das_loop*)` aligned src+dst unrolled 128B loops.
    - `.L6` and `L(du1_do..du7_do)` unaligned-source realignment via load/shift/or/store.
  - Endianness-sensitive shifts guarded by `#ifdef __LITTLE_ENDIAN__`.

- **Dependencies**
  - `sysdep.h` macros and glibc PPC assembler conventions.
  - POWER6 microarchitectural assumptions (penalties on unaligned loads crossing 32/128B boundaries).
  - ABI register conventions (`r3/r4/r5` args, CR fields for bit tests/flow control).

- **Integration role**
  - Architecture-tuned backend implementation of libc `memcpy` used broadly by C runtime and applications.
  - Hidden builtin def allows internal libc calls to bind efficiently.

- **Risks / maintenance concerns**
  - Extremely branch-dense and schedule-sensitive; small edits can regress performance.
  - Comments explicitly warn about cache-line placement of `ld/std` pairs.
  - Many near-duplicate unaligned-offset handlers (`du1`..`du7`) raise bug risk when patching.
  - `memcpy` overlap remains undefined behavior (correctly not handling `memmove` semantics).

- **Study notes**
  - Read in phases: short path (`.L2`), aligned long path (`L(das_*)`), unaligned source long path (`.L6` + `du*`).
  - Track CR bit usage from `mtcrf` to understand `bf/bt/beq/blt` tail decisions.
  - Build a small label map before modifying; code is highly hand-scheduled for POWER6 pipeline behavior.

---

### FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power6/memset.S`

- **Purpose**
  - POWER6-optimized PPC64 `memset`, with distinct strategies for tiny/medium/large fills.
  - Special fast zero-fill path uses cache block zeroing (`dcbz`).

- **Important symbols / configuration**
  - `#define MEMSET memset`, `ENTRY_TOCLESS`, `END_GEN_TB`, `libc_hidden_builtin_def (memset)`.
  - `.machine power6`.
  - Register-role aliases (`rTMP`, `rRTN`, `rMEMP`, `rLEN`, etc.) define internal dataflow.
  - Size/alignment strategy:
    - `L(small)`: <=8 bytes byte stores.
    - `L(medium)`: 0–31 byte tail via CR-bit-driven reverse stores.
    - Large path: align to 8 then 32 bytes; then cacheline-oriented loops.
  - Value replication uses `insrdi` (byte -> halfword -> word -> doubleword).
  - Zero vs non-zero split:
    - Non-zero uses unrolled `std` loops (`L(nzCacheAligned128)` etc.).
    - Zero uses `dcbz` with cache-line alignment logic (`L(cacheAligned*)`), plus `dcbtst` in non-zero flow.

- **Dependencies**
  - `sysdep.h` ABI/entry macros.
  - POWER6 cache behavior assumptions (32B sectors, 128B lines, dcbz usefulness).
  - CR-based control-flow idioms heavily rely on PPC condition-register semantics.

- **Integration role**
  - Core libc primitive for memory initialization across the system.
  - Hidden builtin binding supports optimized internal calls.

- **Risks / maintenance concerns**
  - Correctness depends on subtle alignment/length bookkeeping across many fall-through labels.
  - `dcbz` behavior and benefit are hardware-specific; portability/perf assumptions are architecture-bound.
  - High branch density and manual unrolling make refactors error-prone.
  - Tail logic (`L(handletail32)` -> `L(medium)`) is compact but easy to break if CR assumptions change.

- **Study notes**
  - First map top-level decision tree: `small` vs `aligned` vs `cacheAligned` vs `medium`.
  - Verify invariants at each transition: alignment of `rMEMP`, remaining `rLEN`, replicated `rCHR` width.
  - When auditing performance, separate zero-fill and non-zero-fill pipelines; they differ materially in instruction mix and cache interaction.

