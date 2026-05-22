# Chunk Research Report

- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.18`
- Chunk id: `chunk-4edf02053b2e-00005-of-00015`
- Byte range: `1048576-1310720`
- Scope: only visible text in this byte slice.

## Slice Boundaries and Coverage

- The chunk starts mid-entry (first visible line is a trailing bullet for `.../ldbl-128ibm/Makefile`; header/date is missing).
- First full visible entry date: `2015-11-12`.
- Last full visible entry date: `2015-08-13`.
- The chunk ends mid-entry (`* sysdeps/x86_64/fpu...` line is truncated).
- Content type is changelog prose; conclusions are derived from listed file/symbol changes.

## Visible APIs, Config, and Data

### Public or externally visible API/ABI surface

- Added `fts64` family in `io/*` with `GLIBC_2.23` symboling (`fts64_open/read/set/children/close`) and broad `libc.abilist` propagation across architectures (2015-11-06).
- Deprecated legacy regexp interface: `misc/regexp.h` reduced to `#error`, `misc/regexp.c` symbols demoted to compatibility symbols (BZ #18681, 2015-08-16).
- `strptime` `%z` parsing expanded:
  - accepts `Z` timezone token (BZ #17886, 2015-09-18)
  - accepts `[+-]HH:MM` (BZ #17887, 2015-09-18)
  - fixes minute conversion and supports range `-99:59..+99:59` (BZ #16141, 2015-08-28)
- New network/socket constants in headers:
  - `IPPROTO_MPLS`, `IP_BIND_ADDRESS_NO_PORT` (2015-09-01)
  - `TCP_NOTSENT_LOWAT`, `TCP_CC_INFO`, `TCP_SAVE_SYN`, `TCP_SAVED_SYN` (2015-09-01)
- `misc/Versions` adds `GLIBC_2.23` (2015-08-18).
- PowerPC platform API docs/code add `__ppc_set_ppr_med_high` and `__ppc_set_ppr_very_low` (2015-08-19).

### Internal ABI / symbol visibility / loader interfaces

- Loader path changes:
  - `elf/dl-load.c (open_verify)` takes an FD and skips `__open` when FD is already supplied.
  - New `elf/dl-sysdep-open.h`; NaCl `nacl_irt_resource_open` moved from libc to rtld interface list (2015-11-10).
  - `_dl_map_object_from_fd` gets original-DSO-name parameter and records it in the name list (2015-11-09).
- Large `attribute_hidden` / hidden-proto sweeps for rtld/internal symbols (not public API, but internal linkage/relocation behavior changes), including `_dl_*` routines and syscall helpers (notably around 2015-10-15 and 2015-10-14 BZ #18822).

### Build/config/header/data changes

- Many configure tests removed and generated files regenerated (`configure.ac`/`configure`), including arch feature probes (AVX2, asm directives, TLS-desc checks, etc.).
- Mass header refactors (BZ #14912):
  - `bits/atomic.h` -> `atomic-machine.h`
  - `bits/libc-lock.h` -> `libc-lock.h`
  - `bits/linkmap.h` -> `linkmap.h`
  with include-site churn across many subsystems/architectures.
- Locale-dependent test dependency normalization (BZ #18969): many subdir `Makefile`s define `LOCALES`, include `gen-locales.mk`, and add explicit `$(gen-locales)` deps.
- Heavy math expectation data churn (`math/auto-libm-test-in/out`, `libm-test-ulps`) and many new tests.

## Control-Flow and Behavior Changes

- Process-fail-fast hardening for netlink parsing (BZ #12926): invalid netlink responses now terminate via `__netlink_assert_response` call sites (`check_native`, `check_pf`, `ifaddrs`).
- `_dl_fini` rewritten to avoid `extend_alloca` and `goto`, using VLA-based flow (2015-10-29).
- `__cxa_thread_atexit_impl` stores mangled function pointer and demangles at call time (BZ #19018, 2015-10-06).
- Direct syscall routing updates for many socket wrappers on Linux (2015-08-25), changing syscall path selection assumptions.
- `__get_phys_pages` and `__get_avphys_pages` switch to `sysinfo` syscall instead of parsing `/proc/meminfo` (2015-09-12).
- `arena_get_retry` avoids `main_arena` when corrupt; arena reference-count handling reworked (`deattach_arena`, attached_threads) around BZ #19048.
- Numerous libm edge-case behavior fixes (underflow/overflow/errno/signaling exception semantics) across `csqrt*`, `tanh*`, `fma*`, `log*`, `j0/j1/jn`, `nearbyint*`, `fesetenv`, etc.

## Dependencies and Coupling Observed

- Strong coupling between code, ABI metadata, and tests:
  - API additions (e.g., `fts64`) are paired with `Versions` and many `*.abilist` edits.
- `sysdeps/*` architecture forks are tightly coupled with shared headers/macros; large move/rename waves require synchronized include changes.
- IFUNC/multiarch growth (especially s390 VX and x86/x86_64 paths) couples:
  - capability macros (`HWCAP_*`, `HAS_*`)
  - resolver tables (`ifunc-impl-list*`)
  - assembly entry points
  - benchtests and string/wcsmbs test scaffolding.
- Test/build dependency management is explicitly tightened with locale-generation prerequisites to reduce nondeterministic test behavior.

## Risks and Regression Hotspots

- ABI risk:
  - `GLIBC_2.23` symbol additions and widespread abilist updates can drift if any architecture list is incomplete.
- Architecture-specific regression risk:
  - extensive assembly and sysdeps edits across x86/i386/x86_64, powerpc, s390, arm/aarch64, mips, hppa, etc.
- Loader/runtime risk:
  - rtld symbol-visibility changes and loader open-path refactors can alter relocation/linker behavior.
- Concurrency/memory allocator risk:
  - arena reference-count and corruption-path changes alter allocator fallback semantics.
- Behavioral compatibility risk:
  - stricter/fail-fast netlink handling changes failure mode from tolerant handling to process termination.
- Numeric stability risk:
  - broad libm boundary-condition fixes imply historically fragile corner cases; dependent tests were significantly expanded but remain a hotspot.

## Unresolved Cross-Chunk References

- Leading fragment unresolved:
  - initial `ldbl-128ibm` bullet list lacks its date/header and full rationale (must read previous chunk).
- Trailing fragment unresolved:
  - final x86_64 SVML-related bullet list is cut mid-path and continues into next chunk.
- Several long “Likewise / Moved to ... here / Regenerated” runs are complete only when combined with adjacent entries; this chunk alone sometimes shows consequences without the initial statement.

## Notes for Merger Stage

- This chunk includes a very large mechanical-refactor component (prototype-style conversion, header moves, hidden attributes). During final merge, these should be separated from behavior-changing fixes to avoid overstating runtime impact.
