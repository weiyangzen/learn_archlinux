# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.31

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.31`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.31/chunk-409a2a04c813-00001-of-00002_research.md` |
| 2 | 262144-388588 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.31/chunk-409a2a04c813-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-409a2a04c813-00001-of-00002`

# Chunk Research: `sources/base-system/glibc/ChangeLog.old/ChangeLog.31` (bytes 0-262144)

## Scope and integrity notes
- Source inspected: `sources/base-system/glibc/ChangeLog.old/ChangeLog.31`
- Byte range: `0-262144` (worker slot 8, `chunk-409a2a04c813-00001-of-00002`)
- Chunk content is changelog metadata (dated commit entries), not full implementation code.
- The chunk starts cleanly at a date header (`2025-07-28 ...`).
- The chunk ends with a truncated trailing token (`2` after line 7146), so the next entry continues in `chunk-...-00002-of-00002`.

## Quantitative summary (from this chunk only)
- Total dated entries: **402**
- Total `COMMIT:` hashes: **402**
- Total file-touch lines (`* path: ...`): **2033**
- Symbol/detail action lines (`(symbol): ...`): strong presence of `Modified`, `New`, `Remove`
  - `Modified`: 660
  - `New`: 495
  - `Remove`: 414
  - Other/include annotations: 86
- Date span visible in this chunk: **2025-07-28 back to 2025-03-12**

## High-signal subsystem coverage
Top touched areas by file-entry concentration:
- `sysdeps/unix/sysv/linux/*` (large syscall/header churn and architecture-specific updates)
- `stdio-common/*` (many new test/data files and scanf/stdio behavior updates)
- `elf/*` (runtime loader behavior, SFrame support, debug-state handling)
- `math/*` and `sysdeps/ieee754/*` (libm algorithm/test/ULP changes)
- `malloc/*` (tcache and allocator logic changes)
- `manual/*`, `NEWS`, `INSTALL`, `configure*` (release/config/tooling updates)

## Visible APIs / ABI / config / data changes

### User-visible API or header-surface changes
- Version surface updated for release 2.42:
  - `include/features.h` (`__GLIBC_MINOR__`), `version.h` (`RELEASE`, `VERSION`)
- Linux syscall surface tables updated (notably Linux 6.13 and Linux 6.15 updates in this range):
  - New syscall constants appear in many arch syscall headers, e.g.:
    - `__NR_getxattrat`
    - `__NR_listxattrat`
    - `__NR_removexattrat`
    - `__NR_setxattrat`
- Termios header/API exposure churn:
  - Introduction/removal/reversion cycles around termios internalization and public constants across multiple architectures.
  - Signals potential temporary API visibility instability during this period.
- New macro/API additions noted in commit subjects and file entries:
  - `PKEY_UNRESTRICTED` additions and tests
  - Miscellaneous attribute/nonnull annotation additions in headers (`stdio_ext.h` related)

### ABI / symbol-map related signals
- Broad edits to many architecture-specific `libc.abilist` / `libm.abilist` files are visible in this chunk.
- Implies symbol set or symbol-version adjustments tied to math additions/optimizations and syscall/header changes.

### Build/configuration changes
- `configure`/`configure.ac` touched repeatedly:
  - SFrame enablement checks (`--enable-sframe`), bashism fixes, conditional test execution
  - Toolchain capability checks (e.g., warning flags and build behavior tuning)
- Release/tooling docs updated:
  - `INSTALL`, `manual/install.texi`, `manual/contrib.texi`, `NEWS`
  - Binutils and kernel-version tracking updates for build/test tooling

### Data/test corpus changes
- Very large test/data expansion in `stdio-common` and `math`:
  - New formatted scanf datasets for multiple FP formats and integer models
  - `libm-test-ulps` and auto-libm expected outputs updated
- Security/advisory data updates:
  - `advisories/GLIBC-SA-2025-0002..0005` edits/additions
  - CVE documentation and fix-commit list updates

## Control-flow and behavior changes (inferred from commit messages)
Because this source is changelog text, behavior conclusions are inferred from commit subjects and touched files.

### Loader / ELF control flow
- `_dl_debug_state` split into a separate compilation unit (`elf/dl-debug_state.c`) and removed from prior location.
- `_r_debug` handling changed via separate `_r_debug_array` and `_dl_debug_change_state` introduction.
- `dlopen`/rtld behavior touched multiple times (including static-dlopen/readonly-init bug fixes).
- Risk area: loader state transitions and debugger/auditor interaction paths.

### SFrame control-flow integration
- SFrame support added to loader/object lookup paths, plus architecture-specific support files.
- Follow-up commits disable SFrame by default and gate tests, indicating integration instability and staged rollout.
- Control flow likely affected in backtrace/unwind decision paths and loader object metadata parsing.

### malloc control-flow and allocator decisions
- Repeated updates around tcache initialization/order, index calculations, and performance fast paths.
- Changes mention init ordering and alignment helpers, affecting early allocator state transitions.

### stdio / scanf parsing behavior
- Strong cluster of commits tightening scanf acceptance/rejection rules and format parsing test matrices.
- Indicates control-flow changes in scanning state machines and numeric token validation paths.

### Architecture dispatch and math ifunc/optimized path behavior
- x86/x86_64/aarch64/powerpc/s390/riscv-specific changes repeatedly adjust optimized routines, ISA gating, and assembly behavior.
- These affect runtime dispatch and architecture-conditional execution paths.

## Dependency map visible in this chunk
- Kernel dependencies:
  - Linux syscall table updates (6.13, 6.14, 6.15 markers)
  - Header interactions for mount/termios/pkey/syscall constants
- Toolchain/build dependencies:
  - GCC minimum/version policy and warning-flag feature detection
  - binutils compatibility and install-doc tested versions
- Runtime dependencies:
  - `libgcc_s` linkage behavior in support/test tooling
  - Dynamic loader behavior coupled to test-container and ldconfig/rtld-prefix setup
- Cross-subsystem coupling:
  - `elf` + `debug` + `support`
  - `sysdeps/*` + ABI lists + manual/docs
  - `math` + architecture sysdeps + benchmark/test outputs

## Risk analysis

### High-risk areas
- Loader/debug-state refactors and `dlopen` behavior adjustments
  - Small mistakes can break debugger visibility, relocation behavior, or startup state.
- Widespread termios header internal/public reshuffling with a later revert
  - Indicates regression risk and API exposure uncertainty during this window.
- Broad multi-architecture syscall/header updates
  - Synchronization risk across arch tables and generated syscall-name data.

### Medium-risk areas
- SFrame rollout with immediate default-disable follow-up
  - Suggests incomplete maturity, with portability and tooling sensitivity.
- scanf parser strictness changes with massive data expansion
  - Can regress permissive legacy behavior in edge-case inputs.
- malloc/tcache initialization and optimization changes
  - Can affect subtle allocator correctness/performance tradeoffs.

### Security/stability signals present
- Explicit bug and CVE references in visible commits, including:
  - `bug 33224`, `bug 33185`, `bug 33139`, `bug 33164`, `bug 32987`, `bug 32786`
  - `CVE-2025-8058`, `CVE-2025-5745`, `CVE-2025-5702`, `CVE-2025-4802`
- Advisory files added/updated in this range, indicating active security maintenance.

## Unresolved or cross-chunk references
- Tail truncation at this chunk boundary:
  - Last complete entry shown: `2025-03-12 ... COMMIT: 517846c8... Makefile: Clean up pthread_atfork integration`
  - A trailing solitary `2` indicates the next changelog line starts in chunk 2.
- Many entries reference implementation details not derivable from changelog alone (requires source-file inspection), especially:
  - `elf/*` loader internals
  - `malloc/*` invariants/tcache state logic
  - `stdio-common/*` parsing behavior deltas
  - `sysdeps/*` architecture-specific ABI/codegen implications

## Deliverable status
- Chunk report written for `chunk-409a2a04c813-00001-of-00002`.
- No merged per-file report generated.

### Chunk 2: `chunk-409a2a04c813-00002-of-00002`

# Chunk Research: `sources/base-system/glibc/ChangeLog.old/ChangeLog.31` (bytes 262144-388588)

## Scope and integrity notes
- Source inspected: `sources/base-system/glibc/ChangeLog.old/ChangeLog.31`
- Byte range: `262144-388588` (worker slot 16, `chunk-409a2a04c813-00002-of-00002`)
- This chunk is a changelog segment (not implementation code itself), covering roughly **2025-01-28 through 2025-03-12** entries.
- The first visible line is truncated (`025-03-12 ...`), indicating this chunk begins mid-entry; some context may exist only in the prior chunk.

## High-level themes in this chunk
- New exported/public interfaces:
  - `pthread_gettid_np` (GNU extension in NPTL)
  - C23 math `rsqrt` family (libm)
  - New support helper APIs for fault-adjacent allocations
- Large architecture/platform refactors:
  - AArch64 cleanup and GCS (Guarded Control Stack) testing/config checks
  - Broad `dl-procinfo.h` removal/replacement across architectures
  - PowerPC hwcap diagnostics/data reorganization
  - LoongArch math implementation template consolidation
- Runtime/loader behavior changes:
  - Multiple `dlopen`/loader correctness and fast-path changes
  - Static PIE relocation handling improvement
  - ELF symbol version hash edge-case fix
- Stability/security hardening and regression tests:
  - malloc integrity checks
  - stdio flush/seek/mmap behavior corrections with extensive tests
  - assert CVE test addition
- Hurd/HTL ABI and symbol migration work:
  - Many pthread/lock/barrier/rwlock symbols moved from `libpthread` to `libc` with compat symbols and abilist updates

## Visible API / ABI / config / data changes

### New/changed user-visible APIs
- **NPTL**:
  - Added `pthread_gettid_np` (`bug 27880`)
  - Touched: `sysdeps/nptl/pthread.h`, `nptl/Versions`, many Linux `libc.abilist` files
  - Docs: `NEWS`, `manual/process.texi`
- **libm / C23**:
  - Added C23 `rsqrt` entry points and tgmath integration
  - Touched: `math/bits/mathcalls.h`, `math/Versions`, `math/tgmath.h`, multiple `libm.abilist` files
- **support library**:
  - Added `support_next_to_fault_allocate_any`
  - Added `support_next_to_fault_allocate_before`
  - Touched: `support/next_to_fault.c`, `support/next_to_fault.h`

### ABI/symbol versioning movement (notably Hurd/HTL)
- Repeated pattern: functions moved into `libc`, old symbol exposure in `libpthread` preserved via `compat_symbol` / `versioned_symbol` wiring.
- Affected groups include:
  - pthread mutex APIs (`init`, `destroy`, `lock`/`unlock`/`trylock`/`timedlock`/`clocklock`, prio ceiling, consistent)
  - pthread rwlock APIs and rwlockattr APIs
  - pthread barrier and barrierattr APIs
  - pthread cancel state/type
  - `pthread_once`
- Many edits to:
  - `htl/Makefile`, `htl/Versions`, `sysdeps/htl/pthreadP.h`, `sysdeps/htl/libc-lockP.h`
  - `sysdeps/mach/hurd/*/{libc,libpthread}.abilist`

### Build/configure changes
- `configure`/`configure.ac` updates include:
  - GCS support checks for AArch64
  - linker flag spelling and usage fixes around `-Wl,--no-error-execstack`
  - attribute support check (`aligned(65536)`) for ELF test setup
- Build scripts/toolchains:
  - `scripts/build-many-glibcs.py` updated to use binutils 2.44 branch and Linux 6.13

### Data/model changes
- Math table/data consolidation and import from CORE-MATH:
  - multiple new shared table files under `sysdeps/ieee754/flt-32/`
  - new implementations for `acospif`, `asinpif`, `atanpif`, `atan2pif`, `cospif`, `sinpif`, `tanpif`
- Numerous `libm-test-ulps` updates across architectures to reflect numeric behavior shifts
- Loader/procinfo metadata cleanup:
  - widespread deletion of per-arch `dl-procinfo.h` / `dl-procinfo.c` fragments
  - replacement with centralized hwcap info paths (`dl-hwcap-info*`, diagnostics files)

## Control-flow / behavior changes (inferred from changelog entries)

### Dynamic loader / ELF control flow
- `dlopen` path refactoring and optimization:
  - caller link-map determination moved/clarified in `_dl_open`
  - fast path for “already fully-opened” maps added
  - uses `_dl_find_object` in `dlopen` path instead of `_dl_find_dso_for_object`
- Loader internals split/refactor:
  - `_dl_lookup_map` and `_dl_map_new_object` split out of `_dl_map_object`
  - `l_soname` accessor introduced for DT_SONAME handling
- Correctness fixes:
  - symbol version hash==0 handling fixed (`bug 29190`)
  - static PIE relocation now skips empty `PT_LOAD` at offset 0 (`BZ #32763`)
  - TLS/malloc early startup behavior adjusted (keep minimal malloc after early DTV resize)

### Threading / NPTL / HTL behavior
- `pthread_gettid_np` adds thread-to-TID lookup behavior for GNU users.
- NPTL stack guard management extended for `MADV_GUARD_INSTALL`:
  - allocation mode/state fields introduced in `pthread` descriptor path
  - stack allocation/deallocation and protection adjustment functions reworked
- HTL signal-mask path cleanup:
  - direct calls to `__sigthreadmask`/`__pthread_sigmask`
  - consolidation of signal-mask change plumbing

### stdio / libio behavior
- Large set of file position and flushing correctness fixes around input streams, `ungetc`, mmap-backed files, `fflush(NULL)`, `fclose` offsets.
- `_IO_fwrite` and lower layers begin returning flush errors (BZ 29459), with dedicated tests for partial writes and pipe behavior.

### malloc hardening
- `_int_malloc` got additional integrity checks:
  - largebin nextsize integrity validation
  - size check during fastbin->tcache movement

## Dependencies and coupling surfaced in this chunk
- **Kernel-interface dependencies**:
  - New Linux constants/interfaces: `MADV_GUARD_INSTALL`, `MADV_GUARD_REMOVE`
  - Scheduler API tests (`sched_setattr` thread case)
  - Auxv/hwcap parsing/printing paths updated (`AT_HWCAP`, hwcap diagnostics)
- **Toolchain/assembler dependencies**:
  - AArch64 assembler macro cleanup and relocation constant changes
  - `_Float128` feature-gating adjusted for old clang and Intel SYCL compiler
- **Cross-subsystem coupling**:
  - Loader refactors touch `elf/*`, `include/*`, `sysdeps/generic/ldsodefs.h`, and architecture unwind hooks
  - Hurd/HTL symbol migration couples makefiles, symbol maps, hidden aliases, and ABI list files
  - Math imports from CORE-MATH require synchronized tests/ULPs/benchmarks

## Risk analysis (from visible changes)
- **High risk: ABI migration in HTL/Hurd**
  - Massive symbol movement from `libpthread` to `libc` with compat shims can regress symbol version resolution, static/dynamic linkage behavior, or hidden symbol usage.
- **High risk: loader refactors**
  - `dlopen` fast-path and map lookup splits alter sensitive initialization/link-map flow; regressions may appear only in constructor/audit/versioned-symbol edge-cases.
- **Medium-high risk: stdio semantic fixes**
  - Changes to mmap-backed streams and flush/seek on input files may impact legacy assumptions and platform-specific buffering semantics.
- **Medium risk: architecture cleanup/refactoring**
  - AArch64 macro/relocation simplifications and LoongArch template rewrites can create subtle assembler or ABI mismatches.
- **Medium risk: math table consolidation and CORE-MATH replacements**
  - Accuracy and exception behavior shifts are expected; updated ULP baselines indicate intentional numeric changes but may expose downstream test deltas.
- **Medium risk: new guard-page behavior via `MADV_GUARD_INSTALL`**
  - Depends on kernel behavior/availability and fallback paths; thread stack setup/protection logic is sensitive.

## Testing signal in this chunk
- Strong test expansion accompanies risky areas:
  - ELF loader tests (`dlopen` constructor/null, version-hash-zero, static PIE, TLS/audit)
  - AArch64 GCS full matrix tests (shared/static/override/optional/enforced/abort/dlopen/transitive/signal-handler)
  - stdio regression tests for flush/seek/fclose/mmap/ungetc/partial writes
  - cpuset test rewrite
  - sched_yield coverage extension
  - CVE regression test in `assert`
  - new benchmark inputs for `*pif` functions and random `strlen`

## Unresolved cross-chunk references
- The first entry is cut at chunk boundary (`025-03-12`), so exact preceding context (possibly date header/start of commit block) is in prior chunk.
- This changelog segment references many functions/files whose implementation details are outside this chunk and require source-file inspection for full semantic confirmation, especially:
  - loader internals (`_dl_open`, `_dl_map_object`, `_dl_lookup_map`, `_dl_find_object`)
  - HTL symbol/version macro wiring and hidden/compat aliases
  - NPTL guard-page allocation/protection state machine
  - math CORE-MATH imports and ULP expectation deltas
- Since this is `chunk-...-00002-of-00002`, unresolved references mostly point to:
  - previous chunk of same changelog for missing beginning context
  - code files outside changelog for behavior verification

## Deliverable status
- Chunk-level research report created.
- No per-file merged report generated (as required).
