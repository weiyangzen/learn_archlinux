# Chunk Research Report

- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.18`
- Chunk: `chunk-4edf02053b2e-00006-of-00015`
- Byte range: `1310720-1572864`
- Scope note: This chunk is a mid-file slice of a historical changelog. It records change intent and touched symbols/files, not full implementations.

## Boundary And Continuity Notes

- Start boundary is truncated: the first visible lines are trailing `Likewise.` entries for x86_64 SVML files, implying a partial carry-over from the previous chunk.
- End boundary is truncated: the final visible line is `2015-02` (partial date heading), so at least one entry continues in the next chunk.
- Date span mostly covered here: approximately `2015-08-13` down to `2015-02-11` (with a long middle that includes major June-May 2015 changes).

## High-Signal Themes In This Chunk

1. x86 CPU feature infrastructure refactor (July-Aug 2015): migration from ad hoc `__init_cpu_features`/`HAS_XXX` to centralized `cpu-features` and `GLRO(dl_x86_cpu_features)` access paths.
2. Large-scale symbol hygiene / namespace cleanup (mostly June 2015): many public functions redirected through internal `__name` entry points with weak aliases and hidden prototypes/defs to satisfy link-namespace conformance.
3. Introduction and expansion of `libmvec` vector math for x86_64 (May-Jun 2015): new SIMD declarations, IFUNC multiarch dispatch, and many SVML kernels/tests (`cos/cosf/sin/sinf/log/logf/exp/expf/pow/powf/sincos/sincosf`).
4. NPTL/futex/low-level lock work: futex wrapper consolidation, missing wakeups fixes, rwlock correctness fixes, and architecture sync (especially i386/sparc/ia64/hppa).
5. `fmemopen` ABI/behavior transition: POSIX-compliant rewrite plus compatibility path via `oldfmemopen` and related tests.
6. Repeated libm correctness updates for underflow/rounding edge cases and extensive auto-generated test expansion.
7. System-call/cancellation and Linux syscall wrapper cleanup: `SYSCALL_CANCEL`, socketcall C rewrites, VDSO/VSYSCALL restructuring.

## Visible APIs / Config / Data Changes

### Public or semi-public API surface adjustments

- `fmemopen` transition:
  - `libio/fmemopen.c (__fmemopen)` rewritten for POSIX compliance.
  - `libio/oldfmemopen.c` introduced for symbol compatibility.
  - `libio/Versions [GLIBC_2.22]` adds new `fmemopen` symbol behavior.
- Feature-test / header availability behavior updates:
  - `resolv/netdb.h` condition changed around `__USE_XOPEN2K`.
  - `signal/signal.h` conditions for `psignal`/`psiginfo` changed to `__USE_XOPEN2K8`.
  - `grp/grp.h` exposure conditions for `getgrent`/`endgrent` adjusted.
- New/updated exposed macros/constants and structs:
  - `io/fcntl.h`: `__OPEN_NEEDS_MODE`.
  - `sysdeps/unix/sysv/linux/bits/in.h`: several IPv6/socket constants and later removals/guarding for multicast constants; `IP_CHECKSUM` added.
  - `sysdeps/unix/sysv/linux/bits/socket.h`: `PF_IB`, `PF_MPLS`, `AF_IB`, `AF_MPLS`.
  - `sysdeps/unix/sysv/linux/sys/mount.h`: `MS_LAZYTIME`, `MS_RMT_MASK` update.
  - `elf/elf.h`: `SHF_COMPRESSED`, `Elf32_Chdr`, `Elf64_Chdr`, `ELFCOMPRESS*`; plus powerpc TLS-related `DT_PPC_OPT/PPC_OPT_TLS` etc.
- Namespace-preserving internalization (selected examples):
  - `open_memstream` -> `__open_memstream`
  - `getlogin_r` -> `__getlogin_r`
  - `basename` -> `__basename`
  - `getpriority/setpriority` -> `__getpriority/__setpriority`
  - `hcreate_r/hdestroy_r/hsearch_r` -> `__hcreate_r/__hdestroy_r/__hsearch_r`
  - `wcscmp/wcscoll/wmemchr/towlower/towupper` internal redirections.

### Symbol/version scripts and ABI list movement

- New or updated ABI lists in several places:
  - generic `*.abilist` baselines introduced (Feb 2015 section).
  - nacl and many arch-specific libc/libmvec abilists updated.
- `GLIBC_PRIVATE` exports added for internal entry points in several subsystems (socket wrappers, search tree internals, pthread barrier internals, etc.).
- New empty version sets appear (e.g., `math/Versions libc: GLIBC_2_22`, `sysdeps/arm/Versions libc: GLIBC_2.19`).

### Build/config knobs and tooling

- PIE/default linking support logic changed:
  - `build-pie-default`, `no-pie-ldflag`, link variable rewiring in `Makeconfig`/`Makerules`.
- New `after-link` variable introduced and threaded through build recipes.
- `ASFLAGS` gained `-Werror=undef`.
- `check-install-supported` target added in `Makerules`; docs updated to clarify `prefix/exec_prefix` override constraints.
- Libm vector build infrastructure added:
  - `mathvec/Makefile`, `shlib-versions` updates, `--disable-mathvec` documentation.
  - vector test-generation helpers (`gen-libm-have-vector-test.sh`, `test-*-vlen*.h`, arch checks).

### Data/config files

- Locale/charmap cleanups and metadata changes (multiple locale/charmap files touched).
- `intl/locale.alias` converted from Latin-1 aliases to ASCII-safe content for tooling compatibility.
- Timezone/testdata additions for tz parser hardening tests.

## Control Flow / Behavioral Changes

### CPU feature initialization / dispatch (x86)

- Runtime CPU feature initialization moved earlier/centralized in dynamic loader path (`dl_platform_init` calling `init_cpu_features`).
- Many multiarch assembly/C implementations switched from legacy `HAS_XXX` macros to `HAS_CPU_FEATURE/HAS_ARCH_FEATURE` checks.
- Removal of many direct `__init_cpu_features` calls in hot paths (`mem*`, `str*`, cacheinfo), implying earlier single-point initialization and cleaner dispatch paths.

### Dynamic loader & DSO lifecycle

- `_dl_close_worker` behavior changed for `DF_1_NODELETE` handling and later for TLS-destructor-sensitive unload behavior.
- `_dl_open`/`_dl_close` parameterization for forced delete semantics added in one series.
- Protected-data relocation class handling added/extended (`ELF_RTYPE_CLASS_EXTERN_PROTECTED_DATA`) with arch hooks (x86/i386/aarch64/arm/nios2 appearances in this chunk).

### Threading/futex synchronization

- New futex abstraction headers introduced (`sysdeps/*/futex-internal.h`), many call sites switched to wrappers with explicit error handling.
- Read-write lock correctness fixes include missing wake-ups and shared-futex support checks.
- Barrier and semaphore internals migrated to internal symbols (`__pthread_barrier_*`, `__mq_timed*`) for namespace correctness and internal call stability.

### IO/syscall flow

- Linux socket/syscall wrappers refactored from assorted asm stubs/internal_* calls to C wrappers/macros (`SOCKETCALL`, `SOCKETCALL_CANCEL`) in multiple paths.
- Generic cancellable syscall strategy introduced via `SYSCALL_CANCEL` macro and broad adoption across syscall implementations.
- VDSO/VSYSCALL handling consolidated and architecture-specific header/macro structure cleaned up, with fallbacks adjusted (notably x86/x86_64/i386/powerpc/s390/tile/aarch64 changes).

### Mathematical function behavior

- Numerous libm functions changed to force underflow/inexact behavior for tiny arguments/results according to expected IEEE behavior and test policy.
- Several algorithms had threshold corrections and overflow/underflow-safe intermediate computation adjustments (e.g., `remquo`, `atan*`, `exp2*`, `sinh*`, `tanh*`, `j1/jn`, `gamma`, complex trig/hyperbolic).

## Dependencies And Coupling

- Strong coupling between:
  - `sysdeps/x86/*` cpu-feature files, `dl-machine.h`, loader globals (`GLRO`), and multiarch IFUNC implementations.
  - `math/auto-libm-test-*`, `libm-test.inc`, and arch-specific `libm-test-ulps` baselines.
  - namespace/link conformance tooling (`conform/Makefile`, `conform/linknamespace.pl`) and symbol alias/prototype rewrites across libc headers/sources.
  - dynamic loader relocation logic and architecture relocation classifiers.
- New internal helper headers/files indicate deliberate dependency inversion:
  - `scratch_buffer.h` replacing ad hoc `extend_alloca` patterns.
  - futex wrappers decoupling platform futex quirks from higher-level NPTL code.

## Risks / Regression Hotspots

1. ABI and symbol-resolution risk:
- Massive `foo -> __foo + weak_alias` migrations can break internal callers or symbol visibility if any alias/prototype mismatch survives.
- `GLIBC_PRIVATE` export additions must remain consistent across version scripts and per-arch lists.

2. CPU feature dispatch risk (x86 multiarch):
- Early init assumptions replacing lazy init (`__init_cpu_features` removals) can misbehave during very-early startup or uncommon loader states.
- Macro migration (`HAS_XXX` -> `HAS_CPU_FEATURE`) may alter dispatch predicates subtly.

3. Synchronization correctness risk:
- Futex wrapper migration touches many lock/wait paths; behavior changes around EINTR/shared-futex support may regress rare contention scenarios.
- Nodelete + TLS-dtor unload semantics are notoriously race-prone.

4. Math conformance risk:
- Extensive threshold/exception behavior edits can improve one architecture and regress another due to long-double variants or codegen differences.
- Many tests are regenerated; baseline drift might mask regressions if not compared carefully across architectures.

5. Build-system risk:
- PIE/default-link and `after-link` plumbing changes can affect packaging/toolchains with nonstandard linkers.
- Introduction of `-Werror=undef` can break out-of-tree or older-port configurations.

6. Syscall wrapper refactors:
- Replacing asm stubs with C/macro pathways in socket/syscall layers may change cancellation points and error propagation edge behavior.

## Notable New/Removed Files (Representative)

- New families:
  - `sysdeps/x86/cpu-features.*`, `dl-get-cpu-features.c`, tests.
  - `mathvec/*`, many `sysdeps/x86_64/fpu/svml_*` and vector test files.
  - `include/scratch_buffer.h` and scratch_buffer helpers.
  - `sysdeps/*/futex-internal.h`.
  - numerous tests: `tst-nodelete*`, `tst-tlsalign*`, `tst-pthread-mutexattr`, `tst-res_hconf_reorder`, `tst-rwlock15/16`, etc.
- Removed families:
  - various arch/socket asm wrappers and `internal_*` syscall stubs.
  - older per-arch init-arch/version fragments after x86 CPU-feature consolidation.
  - some arch-specific compatibility files (`lowlevellock` variants, certain gettimeofday/time wrappers, etc.).

## Unresolved Cross-Chunk References

1. Start-of-chunk carry-over:
- The opening `Likewise` lines for `svml_s_sinf*_core.S` do not include the introducing header entry in this chunk; prior chunk likely contains the primary commit heading and full context.

2. End-of-chunk truncation:
- Final partial heading `2015-02` indicates remaining entries continue in next chunk; any thematic summaries near Feb 2015 are incomplete without chunk 7.

3. Truncated long entry in this chunk output stream:
- A long March 2015 NPTL/TLS-related entry (`Alexandre Oliva` section) is partially truncated in one extraction view due to output limits, though much of the same date range appears elsewhere. Full per-line completeness requires adjacent chunk verification.

4. Repeated “Likewise” chains:
- Many entries rely on previous bullet detail in same commit block; when only a midsection is visible, specific per-file delta semantics may require checking neighboring lines/chunks.

## Practical Takeaways For Repository Research

- This chunk is a high-density period for ABI hygiene and internal symbol namespace cleanup; downstream static analysis should treat many `__name` transitions as intentional ABI-preserving refactors, not API removals.
- x86/x86_64 performance paths saw simultaneous large changes (cpu-feature dispatch + libmvec IFUNC + SVML assets); regressions in perf or dispatch correctness should be investigated across these interacting series, not in isolation.
- Test harness and conformance tooling changed substantially; interpreting pass/fail deltas across this period must account for new xfail mechanics and expanded auto-generated math tests.
