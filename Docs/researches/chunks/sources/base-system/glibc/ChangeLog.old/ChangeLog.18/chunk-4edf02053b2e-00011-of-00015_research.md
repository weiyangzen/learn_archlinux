# Chunk Research Report

- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.18`
- Chunk: `chunk-4edf02053b2e-00011-of-00015`
- Byte range: `2621440-2883584`
- Scope note: This report covers only the visible content in this byte slice of a historical glibc ChangeLog (not full source files).

## Boundary And Continuity Notes

- Start boundary is truncated. The first visible line begins mid-token (`bj/libc.so): Define`), indicating carry-over from a previous entry.
- End boundary is truncated. The final visible line ends mid-token in `sysdeps/x86_64/multiarch/init-arch.c` (`Initialize COMMON_CPUID_INDEX_7 ele`), indicating continuation in the next chunk.
- Visible dated entries in this slice run from `2013-05-30` down to `2013-01-03`.

## High-Signal Themes In This Chunk

1. Build/link dependency reshaping at the top of chunk (continuation entry): broad use of `link-libc-args`, `link-libc-deps`, and `libc-for-link` to decouple many shared objects from direct `libc.so`/`ld.so` link-time dependencies.
2. Dynamic loader robustness and naming cleanup (`BZ #15465`): new loader macros (`DSO_FILENAME`, `RTLD_PROGNAME`) and null-argv coverage (`tst-null-argv`).
3. Large math/libm test framework restructuring: extensive `math/libm-test.inc` and `math/gen-libm-test.pl` refactors, new test-loop macros, extra-output handling, and many new/adjusted test datasets.
4. Networking/NSS correctness fixes around resolver behavior (`BZ #15339`, `BZ #15014`) with new regression tests.
5. Linux UAPI synchronization across architectures (new constants/macros in `siginfo`, `mman`, `msq`, `epoll`, `tcp`, `fcntl`, etc.).
6. Major bounded-pointer cleanup/removal wave (`BZ #13550`) across build system, startup paths, syscall wrappers, and arch assembly glue.

## Visible APIs / Config / Data

### API / ABI-Surface Changes

- `nis/yp_xdr.c` (`BZ #15553`): adds `XDRMAXNAME` and `XDRMAXRECORD`; updates XDR helpers (`xdr_domainname`, `xdr_mapname`, `xdr_peername`, `xdr_keydat`, `xdr_valdat`) to use bounded constants.
- `sysdeps/generic/ldsodefs.h` (`BZ #15465`): introduces loader-facing macros `DSO_FILENAME` and `RTLD_PROGNAME`; used across many `elf/dl-*` and `rtld` call sites.
- `soft-fp/op-common.h` (`BZ #15442`): adds `_FP_SETQNAN`/`_FP_SETQNAN_SEMIRAW` and adjusts signaling-NaN checks/packing macros (`_FP_FRAC_SNANP`, `_FP_PACK_*`, `FP_TRUNC`, etc.), affecting floating-point exception/classification behavior.
- `math/complex.h` (`BZ #15488`): defines `CMPLXL` under guarded conditions; paired with tests to validate complex long-double constructors.
- `sysdeps/powerpc/sys/platform/ppc.h` + `manual/platform.texi` (`BZ #14894`): adds/documents `__ppc_yield`, `__ppc_mdoio`, `__ppc_mdoom`.
- `elf/elf.h`: adds architecture identifiers/relocations (including `EM_MICROBLAZE` and ARM relocation constants such as `R_ARM_TARGET1` and related values).

### Build / Configuration Surface

- Top-of-chunk continuation entry introduces/propagates build variables:
  - `link-libc-args`
  - `link-libc-deps`
  - `libc-for-link`
- Many subdir Makefiles switch from direct `libc`/`ld.so` dependencies to `$(link-libc-deps)` or target-specific `libc-for-link` wiring.
- `Makefile.in` + `benchtests/Makefile`: adds `bench-clean` target.
- `benchtests/README`: added to document benchmark execution and extension flow.
- `setjmp/Makefile`: adds tests `tst-sigsetjmp` and `tst-setjmp-fp`; `tst-setjmp-fp` explicitly links with `$(link-libm)`.

### Data / Constants / Generated-Test Data

- Significant data churn in `math/libm-test.inc` test tables for rounding modes, exceptions, and special values.
- `benchtests` adds multiple new input datasets (`acos-inputs`, `asin-inputs`, `sinh-inputs`, etc.).
- Linux header constant sync examples in this chunk:
  - `si_addr_lsb`, `BUS_MCEERR_AR`, `BUS_MCEERR_AO` in `siginfo` headers.
  - `MAP_HUGE_SHIFT`, `MAP_HUGE_MASK` in `bits/mman-linux.h`.
  - `MSG_COPY` in `bits/msq.h` variants.
  - `EPOLL_NONBLOCK` in `bits/epoll.h` variants.
  - `TCP_FASTOPEN` and related TCP repair/cookie constants.
  - `FALLOC_FL_KEEP_SIZE` / `FALLOC_FL_PUNCH_HOLE`.

## Control Flow / Behavioral Changes

- Loader path behavior (`BZ #15465`):
  - `tst-null-argv` validates runtime handling when argv may be null/degenerate.
  - Use of `DSO_FILENAME`/`RTLD_PROGNAME` centralizes naming in diagnostics and loader internals (`_dl_signal_error`, lookup/version reporting, relocation diagnostics).
- NSS/getaddrinfo behavior (`BZ #15339`, `BZ #15014`):
  - `getXXbyYY_r` and `gaih_inet` refine `h_errno` and `EAI_SYSTEM` mapping via `NETDB_INTERNAL`.
  - digits-and-dots parsing path now sets status more consistently and corrects buffer-size handling; regression tests added.
- libm behavior and validation:
  - Multiple algorithmic/math corner-case updates (e.g., `casinh` quadrant/sign handling, remainder/rounding behavior, nearbyint force-eval ordering).
  - Test harness reworked to explicit per-signature run macros (`RUN_TEST_LOOP_*`) and more systematic exception/errno expectations.
- Bounded-pointer removal (`BZ #13550`) changes startup and syscall wrapper flow:
  - Removes BP-specific conditional code, macros, and helper headers.
  - Replaces BP-aware startup/env setup paths with direct/unconditional logic in several locations.

## Dependencies And Coupling

- Strong coupling between `math/gen-libm-test.pl` generator changes and `math/libm-test.inc` consumer structure; both shift together to new test-loop/data conventions.
- Architecture-specific ULP baseline files (`sysdeps/*/fpu/libm-test-ulps`) are repeatedly updated in lockstep with math behavior changes.
- Loader macro introduction in `ldsodefs.h` fans out to many `elf/` and arch `dl-machine*` files, showing centralized dependency on shared naming macros.
- Linux ABI header updates are mirrored across per-arch header variants, requiring synchronized changes to avoid divergence.
- Build-variable refactors (`link-libc-deps`, `libc-for-link`) propagate across multiple subdirectory Makefiles, indicating high cross-module build coupling.

## Risks / Regression Hotspots

1. Loader diagnostics/runtime identity risk:
- Broad replacement with `DSO_FILENAME`/`RTLD_PROGNAME` touches many code paths; formatting or null-handling regressions could alter error reporting and debugging behavior.

2. Build/link graph risk:
- The dependency decoupling at chunk start changes how shared objects pull libc/ld dependencies. Miswiring could cause underlinked modules or latent runtime resolution failures.

3. NSS resolution semantics risk:
- `NETDB_INTERNAL` and `h_errno` mapping changes affect externally visible resolver error behavior; regressions may appear as changed application-level error handling.

4. Floating-point conformance risk:
- `soft-fp` NaN canonicalization and extensive libm test/data refactors can surface architecture-specific exception/rounding mismatches.

5. Bounded-pointer removal breadth risk:
- `BZ #13550` touches many low-level files and generated build paths; partial backports/cherry-picks could leave inconsistent macro/header assumptions.

## Security-Relevant Notes

- No explicit CVE tag is visible in this chunk.
- Several changes are robustness-relevant (buffer/status handling in NSS digits-dots path, XDR size bounds, NaN handling consistency), but this chunk does not explicitly mark them as security fixes.

## Unresolved Cross-Chunk References

1. Leading partial entry:
- The initial build-system/linking bullet list starts mid-entry; commit header/date and full rationale are not visible in this chunk.

2. Trailing partial entry:
- The final `2013-01-03` change to `__init_cpu_features` is cut mid-line (`COMMON_CPUID_INDEX_7 ele...`), so final operation details are incomplete.

3. Long “Likewise” chains:
- Many entries in this slice rely on prior bullets inside the same commit for semantic meaning. Where a chain crosses chunk boundaries, full interpretation requires adjacent chunks.
