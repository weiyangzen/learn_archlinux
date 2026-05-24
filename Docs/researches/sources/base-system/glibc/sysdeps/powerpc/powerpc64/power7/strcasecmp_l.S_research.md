# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/strcasecmp_l.S

Source group: `group-002976-3a8d058f61d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/Makefile`
- **Purpose:** POWER7-specific build tuning for `elf` and `string` subdirs.
- **Important symbols/config:** `CFLAGS-rtld.c += ... -mno-vsx`; filtering `-mabi=ieeelongdouble` from `rtld` objects; `-funroll-loops` for `strncase.c`/`strncase_l.c`.
- **Dependencies:** glibc build-system vars (`subdir`, `sysdep-CFLAGS`, `all-object-suffixes`, `objpfx`, `ibm128-abi-CFLAGS`).
- **Integration role:** Protects dynamic loader early startup from VSX/TOC-sensitive codegen and applies targeted perf flags for string routines.
- **Risks:** Flag interactions are fragile; build-logic drift can reintroduce unsupported instructions in rtld startup.
- **Study notes:** This is policy glue, not algorithm code; verify with disassembly when changing toolchain or ABI flags.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/add_n.S`
- **Purpose:** POWER7 mpn limb-wise add/sub core (`__mpn_add_n` / `__mpn_sub_n` via macro).
- **Important symbols/config:** `USE_AS_SUB`, `ADDSUBC` (`adde` vs `subfe`), `ENTRY_TOCLESS`, carry/borrow return shaping at `L(end)`.
- **Dependencies:** `sysdep.h` macros/ABI conventions; reused by `sub_n.S`.
- **Integration role:** Backend primitive for big-integer style arithmetic used inside libc/GMP-derived paths.
- **Risks:** Extremely register/CR sensitive; easy to break carry propagation or tail handling (`N` odd/even split).
- **Study notes:** Trace paths for `N=1`, `N=2`, and larger loop to validate carry-in initialization and final return semantics.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/memchr.S`
- **Purpose:** Optimized bounded byte search using POWER7 `cmpb`.
- **Important symbols/config:** Address-saturation overflow guard for `s+size`; aligned 2-dword loop; `L(small_range)` fast path; endian-specific bit-index extraction.
- **Dependencies:** `sysdep.h`, POWER7 ISA (`cmpb`, `popcntd`/`cntlzd`), alias/export macros.
- **Integration role:** libc `memchr` hot path for POWER7.
- **Risks:** Boundary correctness on last dword and overflow logic is subtle; endian branches must remain symmetric.
- **Study notes:** Validate with edge tests (`size=0`, near-page-end buffers, first/last-byte hits).

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/memcmp.S`
- **Purpose:** Highly optimized `memcmp` with many aligned/unaligned/vectorized-ish word paths.
- **Important symbols/config:** `LD` macro (`ldx` vs `ldbrx`), large CR-partitioned control flow (`cr1/cr5/cr6/cr7`), nonvolatile register save/restore blocks.
- **Dependencies:** `sysdep.h`, ABI frame/CFI discipline, endian mode.
- **Integration role:** Core comparison primitive, plus aliases (`bcmp`, `__memcmpeq`).
- **Risks:** Very high maintenance risk: many early exits, condition-code dependencies, and restore paths can desynchronize.
- **Study notes:** Read as state machine: same-alignment, DW-aligned, DW-unaligned, byte loop; verify each return path restores saved regs.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/memcpy.S`
- **Purpose:** POWER7 `memcpy` tuned for size tiers and alignment.
- **Important symbols/config:** `<32` scalar tails; aligned 128-byte `lvx/stvx` loop; unaligned source handled via `vperm`; `END_GEN_TB`.
- **Dependencies:** `sysdep.h`, VMX/VSX-capable instructions, endian-specific `lvsr/lvsl` permute setup.
- **Integration role:** Primary forward-copy implementation for non-overlap copies.
- **Risks:** Alignment assumptions around vector loads/stores and MMIO trap-avoidance comments are critical.
- **Study notes:** Compare with `memmove` forward half; logic is largely shared and should evolve consistently.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/memmove.S`
- **Purpose:** Overlap-safe move: dispatches to forward memcpy-like path or backward copy path.
- **Important symbols/config:** Overlap check `subf/cmpld`; mirrored forward/backward vector loops; backward unaligned permute path.
- **Dependencies:** `sysdep.h`, VMX instructions, same tail helpers replicated for reverse direction.
- **Integration role:** Correctness-critical overlap-safe primitive for libc.
- **Risks:** Backward path complexity is high; off-by-one errors at end pointers are easy in reverse loops.
- **Study notes:** Focus on pointer initialization for backward mode (`src+len`, `dst+len`) and short-copy backward tails.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/mempcpy.S`
- **Purpose:** `__mempcpy` optimized copy returning `dst+len`.
- **Important symbols/config:** Saves original `dst` on stack; aligned/unaligned large-copy paths; final return recomputes `dst+len`.
- **Dependencies:** `sysdep.h`, shared structural ideas from `memcpy`, alias/hidden-def macros.
- **Integration role:** libc/internal users needing end-pointer return semantics.
- **Risks:** Return-value correctness depends on preserving original `dst` across all exits.
- **Study notes:** Audit every early return to ensure restore of saved regs and correct `dst+len`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/memrchr.S`
- **Purpose:** Reverse bounded search for byte value using `cmpb`.
- **Important symbols/config:** Reverse address setup (`s+size-1`), reverse prefetch hint, decrementing 2-dword loop, small-range path.
- **Dependencies:** `sysdep.h`, endian-dependent load choice (`ldx`/`ldbrx`) and match-bit decoding.
- **Integration role:** libc `memrchr` fast path.
- **Risks:** Reverse boundary checks are subtle; must not return before start pointer.
- **Study notes:** Good candidate for differential tests vs simple C reference over random ranges.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/memset.S`
- **Purpose:** Optimized fill with scalar, bulk dword, and large zero-specialized modes.
- **Important symbols/config:** Byte replication with `insrdi`; `dcbz` path for large zero fills; size tiers (`small`, `medium`, `big`, `huge`).
- **Dependencies:** `sysdep.h`, cache-block zeroing semantics, CR-bit tail dispatching.
- **Integration role:** Core memset primitive; critical for many higher-level routines.
- **Risks:** `dcbz` usage must match platform/cache behavior assumptions; alignment transitions are delicate.
- **Study notes:** Distinguish nonzero large fill vs zero large fill; they are intentionally separate for throughput.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/rawmemchr.S`
- **Purpose:** Unbounded search for first match byte (`rawmemchr` contract assumes match exists).
- **Important symbols/config:** `cmpb`-based two-dword loop; initial masked first dword for alignment; no length boundary logic.
- **Dependencies:** `sysdep.h`, endian-specific mask shifting.
- **Integration role:** Internal primitive used where sentinel byte is guaranteed.
- **Risks:** If caller violates contract, scan may run arbitrarily far.
- **Study notes:** Similar structure to `strchr`/`memchr` but deliberately omits bounds checks.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/stpncpy.S`
- **Purpose:** Thin wrapper to build `__stpncpy`/`stpncpy` from shared `strncpy.S` body.
- **Important symbols/config:** `#define USE_AS_STPNCPY` before including `strncpy.S`; alias/hidden defs afterward.
- **Dependencies:** Direct textual inclusion of `strncpy.S`.
- **Integration role:** Avoids duplicate maintenance by macro-specializing return behavior.
- **Risks:** Any `strncpy.S` change can affect `stpncpy`; coupling is intentional but tight.
- **Study notes:** Review `USE_AS_STPNCPY` conditionals in `strncpy.S` for return-value differences.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/strcasecmp.S`
- **Purpose:** Case-insensitive compare using locale `tolower` table lookups.
- **Important symbols/config:** Extended-locale vs default-locale build modes; `LOCALE_CTYPE_TOLOWER`; 4-byte unrolled loop.
- **Dependencies:** `sysdep.h`, `locale-defines.h`, TLS locale access in non-extended mode.
- **Integration role:** `strcasecmp` and template body reused by `strcasecmp_l`.
- **Risks:** Locale table assumptions and TLS access ABI are sensitive; performance lower than pure ASCII compare due to table loads.
- **Study notes:** Key logic is `crorc` condition combining null-termination and compare equality.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/strcasecmp_l.S`
- **Purpose:** Locale-explicit variant wrapper for `strcasecmp`.
- **Important symbols/config:** Defines `USE_IN_EXTENDED_LOCALE_MODEL`, `STRCMP`, `__STRCMP`, then includes `strcasecmp.S`.
- **Dependencies:** Compile-time reuse of shared implementation.
- **Integration role:** Produces `strcasecmp_l` symbol with same optimized core.
- **Risks:** Macro mismatch would silently produce wrong symbol mapping.
- **Study notes:** Minimal file; behavior lives entirely in included source.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/strchr.S`
- **Purpose:** Find first `c` in string, stopping at `'\0'`, using `cmpb`.
- **Important symbols/config:** Dual-match masks (target byte and null byte); separate null-target fast path (`L(null_match)`); endian-specific first-bit extraction.
- **Dependencies:** `sysdep.h`, alias to `index`.
- **Integration role:** Hot libc string search primitive.
- **Risks:** Correctly preferring earlier of `{c, '\0'}` requires careful mask ordering.
- **Study notes:** Compare with `strchrnul.S`; same scanning skeleton but different miss behavior.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/strchrnul.S`
- **Purpose:** Return pointer to first `c` or terminal `'\0'`.
- **Important symbols/config:** Simultaneous `cmpb` for null and target; merged masks; always returns pointer (no null return).
- **Dependencies:** `sysdep.h`, weak alias wiring.
- **Integration role:** Utility primitive used by parsers/tokenizers where null-on-miss is not desired.
- **Risks:** Must preserve exact “or-null” ordering semantics across endian modes.
- **Study notes:** Structurally closest to `strchr`, but no `L(no_match)` branch.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/strcmp.S`
- **Purpose:** POWER7 `strcmp` with aligned dword fast path and unaligned byte-unrolled fallback.
- **Important symbols/config:** Alignment test on both pointers; dword loop uses `cmpb` for null detection and `cmpld` for inequality; separate diff computation path.
- **Dependencies:** `sysdep.h`, endian-specific mismatch-byte extraction.
- **Integration role:** Core lexical compare for null-terminated strings.
- **Risks:** Mixed dword/byte paths and bit tricks for first-diff position are easy to regress.
- **Study notes:** Validate consistency with C semantics for signedness-independent unsigned char comparison behavior.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/strlen.S`
- **Purpose:** Find string length via `cmpb` scanning two dwords per iteration.
- **Important symbols/config:** Initial masking of pre-string bytes; merged two-dword null checks; endian-specific zero-bit counting.
- **Dependencies:** `sysdep.h`, prefetch hint `dcbt`.
- **Integration role:** Fundamental string-length primitive.
- **Risks:** Padding mask correctness on unaligned starts is crucial.
- **Study notes:** Good reference implementation pattern reused conceptually in `strnlen`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/strncpy.S`
- **Purpose:** Shared optimized implementation for both `strncpy` and `stpncpy`.
- **Important symbols/config:** `USE_AS_STPNCPY`/`FUNC_NAME`; optional local `MEMSET` call for zero-padding; large aligned dword/byte-unrolled machinery; heavy branch labeling.
- **Dependencies:** `sysdep.h`; calls `MEMSET` (internal or external symbol depending on build).
- **Integration role:** Implements copy-with-padding semantics and specialized stpncpy return mode.
- **Risks:** Most complex file in set; many control paths, stack/LR handling around `memset` call, and alignment corner cases.
- **Study notes:** Split understanding into phases: aligned bulk copy, null-detection handoff, byte tail, then zero-fill.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/strnlen.S`
- **Purpose:** Bounded length scan with null detection up to `size`.
- **Important symbols/config:** Large-range loop plus small-range shortcut; computes last valid dword from `s+size-1`; returns `size` when no null.
- **Dependencies:** `sysdep.h`, endian-specific bit-mask decode.
- **Integration role:** Safer bounded variant of `strlen`.
- **Risks:** End-of-range checks in last dword are correctness-critical.
- **Study notes:** Compare with `memchr(...,0,size)` conceptually; this is specialized for null scan and length return.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/strrchr.S`
- **Purpose:** Find last occurrence of `c` in string using forward scan with remembered last hit.
- **Important symbols/config:** Tracks last match in `r9`; dual-match against target and null; special null-target path.
- **Dependencies:** `sysdep.h`, alias to `rindex`, endian-specific mask math.
- **Integration role:** libc reverse-search primitive for null-terminated strings.
- **Risks:** Logic choosing last `c` before terminating null is intricate; target-null handling must stay separate.
- **Study notes:** Verify behavior where `c` appears in same dword as `'\0'` and where `c` is absent.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power7/sub_n.S`
- **Purpose:** Build `__mpn_sub_n` by reusing `add_n.S`.
- **Important symbols/config:** Defines `USE_AS_SUB` then includes `add_n.S`.
- **Dependencies:** Direct inclusion dependency on `add_n.S`.
- **Integration role:** Ensures add/sub implementations stay instruction-synchronized with macro-controlled opcode swap.
- **Risks:** Any add_n refactor must preserve `USE_AS_SUB` behavior contract.
- **Study notes:** Minimal wrapper; all algorithmic details are in `add_n.S`.

