# Chunk Research Report

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.32`
- Chunk id: `chunk-94678b7da9b7-00002-of-00003`
- Byte range analyzed: `262144-524288`
- Slice size: `262139` bytes (`~7107` lines after UTF-8 decode with replacement)
- Temporal span visible in this chunk: `2025-10-30` down to `2025-08-16` (reverse-chronological changelog order)
- Important boundary note:
  - Chunk starts mid-context (`"bump a3"`), so the first visible entry is not guaranteed complete.
  - Chunk ends mid-line (`* sysdeps/htl/pthreadP.h: Modi`), so final entry is incomplete.

## High-Level Themes In This Slice
1. `math/` and arch-specific `libm` cleanup centered on removing SVID wrapper/error-handling layers while keeping compatibility symbols for older ABIs.
2. GNU/Hurd `htl` migration work moving many pthread/semaphore interfaces from `libpthread` into `libc`, with symbol-version and compat scaffolding updates.
3. Architecture/multiarch maintenance (`riscv`, `x86`, `aarch64`, `i386`, `m68k`, `x86_64`) including IFUNC resolver fixes and assembly or resolver-path adjustments.
4. Toolchain/build hardening and warning cleanups (`Makerules`, clang-related warning suppressions, fall-through annotations).
5. Header/data-structure sync updates (notably `netinet/tcp.h` `tcp_zerocopy_receive` layout update).

## Visible APIs / ABI / Symbol-Surface Changes

## Math + libm symbol surface
- Multiple entries remove direct wrapper functions and reintroduce behavior through compatibility/versioning glue.
- Representative visible symbol actions:
  - `__jnf`, `__j1f`, `__y1f` wrappers reworked.
  - `__ieee754_jnf`, `__ieee754_j1f`, `__ieee754_y1f` and related internals adjusted/removed in wrapper paths.
  - `libm_alias_float`, `libm_alias_finite`, `libm_alias_float_other` usage reshaped.
  - Repeated use of `versioned_symbol` and `compat_symbol` with guards like `LIBM_SVID_COMPAT` and `SHLIB_COMPAT (libm, GLIBC_2_0, GLIBC_2_43)`.
- ABI propagation is reflected by widespread `libm.abilist` modifications across many architectures.

## HTL pthread/semaphore export migration
- A dense set of `htl:` commits moves APIs into `libc` and leaves compatibility stubs/symbol bridges in `libpthread`.
- In this chunk specifically, visible examples include:
  - `pthread_getconcurrency` / `pthread_setconcurrency` moved to `__pthread_getconcurrency` / `__pthread_setconcurrency` with `versioned_symbol`, `compat_symbol`, and hidden defs/protos.
  - `pthread_setschedprio` moved to `__pthread_setschedprio` with compat and `stub_warning` handling.
- `libc.abilist` and `libpthread.abilist` are updated for Hurd i386/x86_64, indicating ABI contract changes across DSOs.

## Header-visible API/data changes
- `sysdeps/gnu/netinet/tcp.h`: `tcp_zerocopy_receive` updated under `__USE_MISC` (kernel-structure synchronization change).

## Build/config exposed behavior
- `Makerules`: `--no-undefined-version` enabled by default, which strengthens symbol-version definition requirements at link time.

## Visible Config / Data Changes
- Version scripts and symbol maps are heavily touched via:
  - `math/Versions`, `htl/Versions`
  - many `*.abilist` files (cross-arch libm and Hurd libc/libpthread)
- Build configuration and warning behavior tuned through:
  - `Makerules`, numerous `Makefile` edits (`stdio-common`, `htl`, etc.)
- Internal compatibility gating macros used as configuration controls:
  - `LIBM_SVID_COMPAT`
  - `SHLIB_COMPAT` / `OTHER_SHLIB_COMPAT`
  - `__USE_MISC`

## Control-Flow Relevant Changes (as visible from changelog statements)
- IFUNC dispatch path adjustments:
  - `x86_64/multiarch/ifunc-wmemset.h` (`IFUNC_SELECTOR`) fix for a stray token (`!`) suggests resolver-selection logic correction.
  - `aarch64` `tst-ifunc-arg-4.c` `resolver` modified for clang-18 compatibility.
- Dynamic loader/tunable flow:
  - `elf/dl-tunables.c` `__tunables_init` and supporting string-length logic updated to fix clang handling.
- Math execution path simplification:
  - Removal of SVID wrappers implies direct path shifts from wrapper-mediated error signaling toward current internal/versioned entry points.
- HTL runtime linkage path changes:
  - Moving functions into `libc` changes call and resolution paths at load/link time; compatibility symbols preserve legacy references.

## Dependencies Observed In This Chunk
- Internal headers/macros repeatedly introduced in changed files:
  - `shlib-compat.h`
  - `libm-alias-float.h`
  - `math-svid-compat.h`
  - `math_config.h`
  - `include/libc-symbols.h` and hidden-symbol machinery (`libc_hidden_proto`, `libc_hidden_def`)
- Subsystem coupling indicated by concurrent edits:
  - source implementation files + `Versions` + `abilist` triplets
  - `htl` + `sysdeps/htl` + `sysdeps/mach/hurd/*/*.abilist`
  - math core files + per-arch sysdeps wrappers + cross-arch `libm.abilist`

## Risks / Review Hotspots
1. ABI/regression risk from SVID-wrapper removals:
- Even with compat/versioned symbols, behavior differences in legacy error handling could surface in old binaries or corner-case math inputs.

2. DSO migration risk (`libpthread` -> `libc` in HTL):
- Symbol placement changes may affect weak/strong binding assumptions, preload behavior, and runtime resolution in mixed environments.

3. Link-time breakage risk from `--no-undefined-version` default:
- Any stale/partial version-script edits in adjacent commits/chunks can now fail builds earlier.

4. IFUNC resolver correctness risk:
- Small resolver-expression fixes can have architecture-specific runtime impact (selection of optimized implementation paths).

5. Kernel header sync risk:
- `tcp_zerocopy_receive` structure update can impact ABI expectations for userspace programs compiling against glibc headers.

## Unresolved Cross-Chunk References
- Start-of-chunk truncation:
  - Opening `"bump a3"` line appears to belong to a prior commit context not fully visible here.
- End-of-chunk truncation:
  - Final `htl: move pthread_setschedprio into libc.` entry is cut at `* sysdeps/htl/pthreadP.h: Modi`; completion is expected in chunk `...00003-of-00003`.
- Several large themes (HTL migration series, widespread math/libm ABI reshaping) are present as partial sequences; complete validation of final symbol states requires adjacent chunks and/or full-file view.

## Quantitative Snapshot (chunk-local)
- Approx. dated entries in slice: `324`
- File-change bullets (`* path:`): `1809` (about `1047` unique paths)
- Symbol/action bullets (`(symbol):`): `2675`
- Frequency indicators (keyword counts in this slice):
  - `New function`: `346`
  - `Remove function`: `132`
  - `versioned_symbol`: `45`
  - `compat_symbol`: `50`
  - `libc_hidden_proto/def`: `294`
  - `.abilist` mentions: `402`

## Notes For Merger Stage
- This report is intentionally chunk-scoped and does not attempt whole-file reconciliation.
- For final merged per-file research, reconcile:
  - full HTL migration chain consistency,
  - final math/libm symbol version graph,
  - any boundary-truncated commit entries.
