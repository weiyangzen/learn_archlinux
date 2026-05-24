# Research: sources/base-system/glibc/sysdeps/alpha/alphaev67/rawmemchr.S

Source group: `group-002638-119ffa169892`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/alpha/alphaev67/Implies`

- **Purpose**: Declares sysdeps inheritance for EV67 by implying `alpha/alphaev6`.
- **Important symbols/configuration**: Single line `alpha/alphaev6`; this controls which lower-level implementations/macros are inherited when EV67 has no override.
- **Dependencies**: glibc sysdeps resolution machinery; the `alphaev6` directory contents.
- **Integration role**: Ensures EV67 reuses EV6-tuned code by default, with EV67-specific files selectively replacing it.
- **Risks**: Hidden behavioral/perf coupling to EV6 implementations; changes in `alphaev6` can silently alter EV67 behavior.
- **Study notes**: Treat as dispatch metadata, not executable logic; review overridden files in `alphaev67` to see true delta from EV6.

## FILE: `sources/base-system/glibc/sysdeps/alpha/alphaev67/rawmemchr.S`

- **Purpose**: EV6-arch assembly implementation of `__rawmemchr`/`rawmemchr` (find first byte `ch` in memory, assuming match exists).
- **Important symbols/configuration**: `ENTRY(__rawmemchr)`, optional `PROF` `_mcount`, `libc_hidden_def`, `weak_alias`; `.arch ev6`, `.set noreorder`, `.set noat`.
- **Dependencies**: `sysdep.h` macros; Alpha byte/word ops (`ldq_u`, `cmpbge`, `cttz`, `mskqh`, `zap*`-style patterns); glibc symbol alias/visibility system.
- **Integration role**: Low-level hot-path primitive used by higher C/string routines; returns pointer in `v0`.
- **Risks**: `rawmemchr` semantics are unsafe if target byte is absent (unbounded scan); heavy micro-architectural scheduling assumptions/comments (“serialized”, stalls); alignment/garbage-mask correctness is critical.
- **Study notes**: Core trick is XOR against replicated byte pattern, `cmpbge zero,...` to produce per-byte match bits, then `cttz` to locate first hit.

## FILE: `sources/base-system/glibc/sysdeps/alpha/alphaev67/stpcpy.S`

- **Purpose**: Implements `__stpcpy`/`stpcpy`: copy NUL-terminated `src` to `dst`, return pointer to terminating NUL in destination.
- **Important symbols/configuration**: Calls helper `__stxcpy`; post-processes helper outputs (`t8` bitmask for last byte, `a0` last written word address), then computes return pointer via `cttz` + aligned base.
- **Dependencies**: `sysdep.h`; external `__stxcpy` contract; profiling hook under `PROF`; alias/hidden macros.
- **Integration role**: Thin ABI wrapper around shared copy engine; provides API-specific return value semantics.
- **Risks**: Strong dependency on undocumented register protocol from `__stxcpy` (if helper changes, return computation breaks); assembly ABI fragility.
- **Study notes**: Good example of glibc Alpha pattern: shared worker routine + small wrapper adapting result semantics.

## FILE: `sources/base-system/glibc/sysdeps/alpha/alphaev67/stpncpy.S`

- **Purpose**: Implements `__stpncpy`/`stpncpy`: copy up to `n` bytes, pad with NULs if needed, return pointer to terminating NUL (or end position per `stpncpy` behavior when no NUL seen in range).
- **Important symbols/configuration**: Calls `__stxncpy`; uses returned masks/registers (`t8`, `t10`, `t0`, `a2`) to finish zero-fill and compute return `v0`; explicit `$zerocount` fast exit.
- **Dependencies**: `sysdep.h`; helper `__stxncpy`; Alpha bit-mask/store ops; alias/hidden symbol plumbing.
- **Integration role**: API wrapper plus completion logic (especially padding across remaining full words/final word).
- **Risks**: Complex tail handling with multiple masks/branches; high risk of subtle off-by-one or wrong-byte clearing if helper register contract changes.
- **Study notes**: Distinguish two phases: helper does bounded copy scan, wrapper enforces `stpncpy` padding/return semantics.

## FILE: `sources/base-system/glibc/sysdeps/alpha/alphaev67/strcat.S`

- **Purpose**: Implements `strcat`: find end of destination string, then append source.
- **Important symbols/configuration**: Scans for NUL using `ldq_u` + `cmpbge` + `cttz`; then jumps to `__stxcpy` with adjusted destination pointer; returns original `dst` saved in `v0`.
- **Dependencies**: `sysdep.h`; `__stxcpy`; optional profiling prologue.
- **Integration role**: Combines local NUL-search front-end with shared copy backend.
- **Risks**: No bounds checking (standard `strcat` hazard); correctness relies on destination/source being valid NUL-terminated strings and non-overlap assumptions.
- **Study notes**: Efficiently reuses same byte-detection idiom seen in `strlen`/`strchr` family.

## FILE: `sources/base-system/glibc/sysdeps/alpha/alphaev67/strchr.S`

- **Purpose**: Implements `strchr`/`index`: find first occurrence of character in NUL-terminated string, return pointer or NULL.
- **Important symbols/configuration**: Builds repeated-byte compare pattern from `a1`; simultaneously tracks NUL matches and char matches; `cmoveq` maps “stopped at NUL before char” to NULL.
- **Dependencies**: `sysdep.h`; Alpha compare/bit-scan instructions; weak alias to `index`.
- **Integration role**: Fundamental string search primitive with careful first-quad misalignment masking.
- **Risks**: Tight dependency on bitmask logic correctness (`t2/t3/t4` interplay); performance notes indicate unavoidable load-latency stalls.
- **Study notes**: Key semantic detail: loop stops on either target char or terminator; final `and t0, t3` disambiguates whether stop reason was actual char.

## FILE: `sources/base-system/glibc/sysdeps/alpha/alphaev67/strlen.S`

- **Purpose**: Implements `strlen` with quadword scanning.
- **Important symbols/configuration**: Handles initial misalignment via `insqh` garbage masking, loops by 8-byte loads, finds first NUL byte with `cmpbge` + `cttz`, subtracts original pointer.
- **Dependencies**: `sysdep.h`; Alpha EV6 instruction set; optional profiling path.
- **Integration role**: Core hot-path libc primitive used broadly across string APIs.
- **Risks**: Reads beyond current byte until aligned/word boundary (standard optimized `strlen` behavior, requires accessible memory up to probed word).
- **Study notes**: Minimal, canonical Alpha implementation; useful baseline for understanding NUL-detection idiom reused elsewhere.

## FILE: `sources/base-system/glibc/sysdeps/alpha/alphaev67/strncat.S`

- **Purpose**: Implements `strncat`: append up to `count` bytes from `src` to `dst`, always NUL-terminate.
- **Important symbols/configuration**: Finds destination end locally; calls `__stxncpy` for bounded copy; post-copy checks whether copied chunk already ended with NUL (`zapnot t0, t8`), otherwise writes explicit terminator at end-of-count.
- **Dependencies**: `sysdep.h`; helper `__stxncpy`; profiling hooks.
- **Integration role**: Hybrid wrapper combining local scan, shared bounded-copy engine, and API-mandated forced terminator.
- **Risks**: Subtle termination path logic; if helper output register conventions drift, explicit NUL placement may be wrong.
- **Study notes**: Important to separate C-level `strncat` rule (“always terminate”) from helper behavior (“copy up to n / maybe hit NUL”).

## FILE: `sources/base-system/glibc/sysdeps/alpha/alphaev67/strrchr.S`

- **Purpose**: Implements `strrchr`/`rindex`: locate last occurrence of character before string terminator.
- **Important symbols/configuration**: Tracks last seen match per quadword (`t6` address, `t8` mask) while scanning forward; at end, masks out post-NUL bytes and uses `ctlz` to pick highest-order set bit (last byte within quad).
- **Dependencies**: `sysdep.h`; Alpha bit operations (`cmpbge`, `ctlz`, conditional moves); weak alias to `rindex`.
- **Integration role**: Reverse-result search implemented as forward scan with rolling “last match” state.
- **Risks**: More intricate than `strchr`; correctness hinges on end-of-string mask construction and leading-zero math when no match (`cmoveq t8, 0x3f` fallback).
- **Study notes**: Distinctive technique: avoid backward scan by carrying last-match state and resolving final byte index from bitmask at EOS.

