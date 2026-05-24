# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power10/rawmemchr.S

Source group: `group-002953-9892e497d794`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power10/Implies`

**Purpose**
- Declares inheritance for the POWER10 sysdeps directory.
- Pulls in POWER9 little-endian baseline and POWER9 FPU sysdeps.

**Important symbols/configuration**
- Two implied paths:
  - `powerpc/powerpc64/le/power9/fpu`
  - `powerpc/powerpc64/le/power9`

**Dependencies**
- Depends on glibc sysdeps resolution order: POWER10 overrides only what it provides; missing pieces fall back to POWER9 layers.

**Integration role**
- Ensures POWER10 code can reuse POWER9 implementations and ABI-compatible support files without duplication.

**Risks**
- Incorrect or missing `Implies` entries would silently select less-optimized or wrong fallback implementations.

**Study notes**
- In glibc, `Implies` is part of build-time implementation selection, not runtime dispatch logic.

---

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power10/memcmp.S`

**Purpose**
- POWER10-optimized `memcmp` (also aliased to `bcmp` and `__memcmpeq`) using VSX/vector compares.

**Important symbols/configuration**
- `COMPARE_32` macro compares 32 bytes using `lxvp` + `vcmpneb.`.
- `TAIL` macro computes first mismatch index via `vctzlsbb`, extracts bytes with `vextubrx`, returns signed diff.
- Size strategy:
  - `<=64`: `L(last_compare)` path with `lxvl`.
  - Large: 128B loop (`L(loop_128)`) plus 64B/short tail handling.
- `ENTRY_TOCLESS`, `END`, `libc_hidden_builtin_def`, aliases.

**Dependencies**
- `sysdep.h` entry/alias macros.
- POWER10 ISA features (`.machine power10`, VSX/Vector instructions).

**Integration role**
- Architecture-specific hot-path for libc byte comparison APIs on ppc64le POWER10.

**Risks**
- Heavy CR-field coupling (`cr6`, `crnand`) is fragile for maintenance.
- Tail correctness depends on first-set-bit semantics from compare masks.
- Unaligned loads are intentional; correctness relies on hardware behavior and page-safe access pattern chosen here.

**Study notes**
- Good example of latency-hiding unrolled compare loops and branch-on-first-difference design.

---

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power10/memcpy.S`

**Purpose**
- POWER10-tuned non-overlap copy routine for `memcpy`.

**Important symbols/configuration**
- Early small copy with `lxvl/stxvl` up to 16B.
- Split paths:
  - `len >= 256`: alignment + 128B unrolled loop (`L(copy_128)`).
  - `16 < len < 256`: 32B chunk loop (`L(copy_32)`) plus final `<32` and `<=16` tails.
- Preserves original destination pointer in `r3` return contract.
- Explicit comment notes overlap is not supported per `memcpy` semantics.

**Dependencies**
- `sysdep.h` and POWER10 VSX load/store instructions.

**Integration role**
- Primary bulk-copy primitive for many libc callers when overlap guarantees hold.

**Risks**
- Overlap behavior is intentionally unsafe; accidental overlap by callers can corrupt data.
- Multiple pointer tracks (`r4/r6/r8` and `r10/r7/r9`) increase maintenance complexity.

**Study notes**
- Clear throughput-oriented structure: align once, stream wide, then scalar/vector tail.

---

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power10/memmove.S`

**Purpose**
- POWER10 `memmove` handling overlap safely with forward or backward vectorized copy.

**Important symbols/configuration**
- Overlap test: `subf r9,r4,r3` + `cmpld cr7,r9,r5`; overlap triggers `L(memmove_bwd)`.
- Forward path resembles `memcpy` style loops (128B main loop, 64B/tail finish).
- Backward path mirrors forward logic with reverse addressing and aligned back-tail copies.
- Small-size fast paths via `lxvl/stxvl`.

**Dependencies**
- `sysdep.h`, POWER10 VSX instructions, branch/CR usage.

**Integration role**
- Safe movement primitive for overlapping regions; foundational for many higher-level libc/string operations.

**Risks**
- Backward-tail pointer math is intricate; off-by-one regressions are easy during refactors.
- Alignment adjustments differ by threshold (256 forward, 128 backward), which is performance-sensitive and non-obvious.

**Study notes**
- Compare with `memcpy.S` to see how overlap safety changes control flow and pointer staging.

---

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power10/memset.S`

**Purpose**
- POWER10-optimized `memset` with vector stores and zero-specialized `dcbz` path.

**Important symbols/configuration**
- Byte replication into vector: `mtvsrd` + `vspltb`.
- `<64` bytes: branch-light `stxvl` sequence with saturated length arithmetic.
- Large path:
  - Align destination to 16B.
  - 128B unrolled vector store loop.
  - Tail handlers for `<=128` and `<=64`.
- Zero-fill optimization (`c == 0 && n >= 256`): `L(dcbz)` uses cache-block zeroing, including 128B alignment and 512B unrolled loop.

**Dependencies**
- `sysdep.h`, POWER10 vector ops, PPC cache op `dcbz`.

**Integration role**
- Core fill primitive; impacts allocator/init-heavy workloads significantly.

**Risks**
- `dcbz` behavior/perf can vary by microarchitecture and cache semantics.
- Complex CR-bit flow (`mtocrf` + labelized size blocks) is harder to audit.

**Study notes**
- Important file for understanding when glibc chooses cache-line zeroing versus explicit stores.

---

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power10/rawmemchr.S`

**Purpose**
- Thin wrapper instantiating POWER10 `rawmemchr` from shared `strlen.S` implementation template.

**Important symbols/configuration**
- Defines `USE_AS_RAWMEMCHR 1`.
- Includes `sysdeps/.../power10/strlen.S`, which conditionally emits rawmemchr code.

**Dependencies**
- Entirely dependent on macro-parameterized logic in `strlen.S`.

**Integration role**
- Avoids code duplication by reusing vector search engine from `strlen` with alternate semantics.

**Risks**
- Coupling to shared template means changes in `strlen.S` can affect `rawmemchr` subtly.
- Macro-configuration correctness is critical (`FUNCNAME`, tail math, search byte handling).

**Study notes**
- Read together with `strlen.S`’s `#ifdef USE_AS_RAWMEMCHR` blocks.

---

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power10/strcmp.S`

**Purpose**
- POWER10 vectorized `strcmp` with alignment-aware fast paths and page-crossing-safe prechecks.

**Important symbols/configuration**
- Key macros:
  - `COMPARE_16`, `COMPARE_32` for block compares.
  - `CHECK_N_BYTES` for bounded-page-safe partial checks (`lxvl`).
  - `TAIL` to locate first mismatch and produce signed byte diff.
- May swap `s1/s2` pointers to simplify one alignment case; swap state stored in `cr1.eq`.
- Distinct loops for 16B-aligned and fully 32B-aligned (`lxvp`) steady-state.

**Dependencies**
- `sysdep.h`, POWER10 vector compare/extract instructions.

**Integration role**
- High-frequency string compare primitive for locale/C runtime usage.

**Risks**
- Pointer swapping plus CR-flag bookkeeping can cause sign mistakes if modified.
- Page-boundary handling is subtle and central to safe speculative vector loads.

**Study notes**
- Useful pattern: optimize first for alignment/page safety, then switch to wide steady-state loop.

---

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power10/strlen.S`

**Purpose**
- Shared POWER10 implementation for `strlen` and (via macro mode) `rawmemchr`.

**Important symbols/configuration**
- Compile-time mode switch:
  - Default: `FUNCNAME=__strlen`, returns length.
  - `USE_AS_RAWMEMCHR`: `FUNCNAME=__rawmemchr`, returns pointer.
- Core macros:
  - `CHECK16` (16B chunk null/match test),
  - `CHECK64` (64B merged test via `vminub`),
  - mode-specific `TAIL`.
- Early alignment with `lvx/lvsr/vperm` to handle unaligned starts.
- Two-phase search:
  - early 16B checks up to `OFF_START_LOOP`,
  - aggressive 64B-loop unrolled with two pointers 128B apart.
- Rawmemchr nonzero-char mode subtracts candidate byte (`vsububm`) before zero-detection pipeline.

**Dependencies**
- `sysdep.h`, POWER10 vector ISA.
- Alias exports at end (`weak_alias`, hidden defs).

**Integration role**
- Central string scanning primitive; also template backend for `rawmemchr`.

**Risks**
- Macro-specialized dual-use file is powerful but harder to reason about than separate sources.
- Correctness relies on not crossing page boundaries while still reading ahead within 64B windows.

**Study notes**
- Strong example of template-style assembly reuse and branch-avoiding vector reduction techniques.

---

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power10/strncmp.S`

**Purpose**
- POWER10-optimized bounded string compare (`strncmp`) combining length accounting with vectorized compare loops.

**Important symbols/configuration**
- Macros:
  - `COMPARE_16`/`COMPARE_32` compare and decrement `n`.
  - `TAIL_FIRST_16B`/`TAIL_SECOND_16B` ensure mismatch index is within remaining `n`.
  - `CHECK_N_BYTES` handles safe partial/page-boundary chunks and `n` updates.
- Initial fast guard for `n==0`.
- Explicit page-cross handling (`L(crosses)`, `L(compare_64_pagecross)`) to avoid unsafe loads near page end.
- Alignment-based transition to 16B or 32B loop bodies.

**Dependencies**
- `sysdep.h`, POWER10 vector ops and CR control flow.

**Integration role**
- Bounded compare primitive used by libc and user code where full-string scan is disallowed.

**Risks**
- Simultaneous management of mismatch, null termination, and remaining `n` is error-prone.
- Complex cross-page branches increase maintenance burden and test-surface size.

**Study notes**
- Compare with `strcmp.S`: same vector style, but `strncmp` adds strict bound checks at every tail/loop step.

