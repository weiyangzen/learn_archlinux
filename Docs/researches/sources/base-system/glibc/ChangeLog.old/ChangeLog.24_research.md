# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.24

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.24`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.24/chunk-4f9c7b31ccae-00001-of-00002_research.md` |
| 2 | 262144-485516 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.24/chunk-4f9c7b31ccae-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4f9c7b31ccae-00001-of-00002`

# Chunk Research Report

- Worker slot: 20
- Chunk id: `chunk-4f9c7b31ccae-00001-of-00002`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.24`
- Byte range: `0-262144`
- Scope note: Analysis is limited to this byte slice only. The slice ends mid-entry.

## 1) What This Chunk Contains

This chunk is a glibc changelog segment covering entries from **2022-02-03** back to **2021-11-25** (partial final entry). It includes release-prep work for glibc 2.35 plus substantial feature and refactor waves.

Observed structure and density in this slice:
- 305 dated commit entries (each with a commit hash).
- 1704 unique file mentions in this slice.
- Content categories include:
  - Public API/ABI additions and removals.
  - Runtime linker (`elf/rtld`) audit and loader behavior changes.
  - Linux time64 and syscall-wrapper transitions.
  - NPTL/TLS/rseq infrastructure changes.
  - Large architecture-port work (notably OpenRISC/or1k).
  - Math/libm/libmvec expansion and algorithmic updates.
  - Security fixes (CVE and bugfix hardening).
  - Build/test framework and configure option changes.

## 2) Visible APIs, ABIs, Config, and Data Surfaces

## 2.1 Public/externally visible APIs and symbols

Major visible API changes recorded in this chunk include:

- `dlfcn`: new GNU API family for object-location lookup
  - `dl_find_object` and `_dl_find_object` surfaced with headers and tests.
  - Files: `bits/dl_find_object.h`, `dlfcn/dlfcn.h`, `elf/dl-find_object.c`, `elf/libc-dl_find_object.c`, per-arch bits headers, many `libc.abilist` updates.

- POSIX spawn GNU extensions (introduced then replaced within same chunk window)
  - Initial addition: `posix_spawnattr_tcsetpgrp_np`, `posix_spawnattr_tcgetpgrp_np`, flag `POSIX_SPAWN_TCSETPGROUP`.
  - Later replacement: `posix_spawn_file_actions_addtcsetpgrp_np` while prior attr getters/setters removed.
  - This indicates API churn before release finalization.

- Linux epoll API extension
  - `epoll_pwait2` introduced with time64-aware variants and symbol exports.
  - Associated internal symboling and wrapper behavior depend on `__USE_TIME_BITS64`/`__TIMESIZE`.

- UNIX socket helper
  - New internal helper `__sockaddr_un_set` plus test coverage.

- Linux rseq public interface
  - New `<sys/rseq.h>` and exported data symbols:
    - `__rseq_offset`, `__rseq_size`, `__rseq_flags`.
  - Tunable-based registration control added later (`glibc.pthread.rseq`).

- Dynamic linker audit hooks expansion
  - New internal rtld audit entrypoints surfaced in `ldsodefs` and used throughout loader flow:
    - `_dl_audit_objopen`, `_dl_audit_objclose`, `_dl_audit_objsearch`
    - `_dl_audit_activity_map`, `_dl_audit_activity_nsid`
    - `_dl_audit_symbind`, `_dl_audit_symbind_alt`
    - `_dl_audit_preinit`, `_dl_audit_pltenter`, `_dl_audit_pltexit`
  - ABI bookkeeping touched broadly (`ld.abilist`, `libc.abilist`, `Versions`).

- Math/libm interface exposure changes
  - Wrappers and symbol version handling around `hypot/hypotf` changed.
  - Vectorized libm entry exposure for many functions in x86_64 `libmvec` path (see below).

## 2.2 ABI list and version-script churn

This slice has heavy ABI metadata edits:
- Numerous `libc.abilist`, `ld.abilist`, `libm.abilist`, `libmvec.abilist` updates across many architectures.
- `elf/Versions`, `sysdeps/.../Versions`, `posix/Versions`, `math/Versions` frequently modified.

Implication: this period finalizes symbol sets for glibc 2.35, with broad multi-arch propagation.

## 2.3 Configuration and build knobs

Notable configurable/build surface changes:
- `--disable-default-pie` introduced/replacing prior static-PIE option semantics in configure flow.
- `--with-rtld-early-cflags` added.
- `--with-timeoutfactor=NUM` added for test harness behavior.
- `_FORTIFY_SOURCE=3` enablement updated for GCC 12+.
- Tunables introduced/updated for:
  - rtld dependency sorting behavior.
  - rseq registration behavior.
  - malloc huge page / THP behavior.

## 2.4 Data tables/constants and architecture metadata

Representative additions:
- New ELF constants (`ELF_NOTE_FDO`, `NT_FDO_PACKAGING_METADATA`).
- OpenRISC relocations (`R_OR1K_*`) added to `elf/elf.h`.
- Linux syscall tables updated to Linux 5.16 (including `__NR_futex_waitv`) and or1k syscall additions.
- Time and feature constants (`HWCAP2_ECV`, timestamp/time64 oriented constants/macros).

## 3) Control Flow and Behavioral Changes (from changelog evidence)

This changelog slice exposes several behavior-level shifts:

- rtld audit control flow refactor
  - Audit functionality moved from ad hoc logic in rtld paths to centralized helpers in `elf/dl-audit.c`.
  - `_dl_fixup` / relocation resolution paths now invoke explicit audit enter/exit/symbind hooks.
  - Activity/object lifecycle hooks are inserted across `dl-open`, `dl-close`, `dl-load`, and startup paths.

- Loader mapping behavior and robustness
  - PT_LOAD alignment handling was reworked and tested (`_dl_map_object_from_fd`, `_dl_map_segments`, `_dl_map_segment`), including follow-up fixes around p_align handling.
  - `rtld_chain_load` behavior improved for static binaries and error propagation.

- Spawn terminal control semantics changed twice
  - First: terminal control through spawn attrs.
  - Later: attr API replaced by file-actions API.
  - This suggests near-release correction of interface shape and/or semantics.

- rseq lifecycle in NPTL
  - Thread start and TLS initialization paths integrate registration.
  - Failure semantics tightened (main-thread registration failure fatal in one entry).
  - Additional tunable added to control behavior.

- time64 and wrapper dispatch
  - Multiple syscall wrappers (`recvmsg/recvmmsg`, `epoll_pwait2`, `open64`, etc.) revised around timesize and compatibility behavior.
  - Some changes were reverted and reapplied in close succession (notably timestamp conversion/ldconfig time64-related work), indicating stabilization efforts.

- malloc behavior evolution
  - THP/hugepage support integrated into arena and mmap/sbrk paths.
  - Internal structure and helper decomposition in `sysmalloc`/arena management changed.
  - Memusage tooling internals refactored away from certain atomic/type assumptions.

## 4) Dependency and Subsystem Relationships

The slice shows strong coupling across the following subsystems:

- `elf/rtld` <-> `sysdeps/*` arch trampolines and reloc code
  - Audit hook changes require synchronized assembly and C updates across many architectures.

- Public headers <-> ABI lists/version scripts
  - New symbols are repeatedly accompanied by `*.abilist` and `Versions` edits; mismatch risk is high if partial backports occur.

- NPTL/TLS/rseq <-> loader and Linux sysdeps
  - `__tls_init_tp`, thread start, tunables, and public headers change together.

- Math core <-> libm wrappers <-> libmvec vector frontend/backends
  - API declaration macros (`mathcalls.h`, SIMD declaration stubs) align with versions, per-ISA assembly kernels, and test wrappers.

- Linux generic syscall C implementations <-> per-arch syscall lists
  - Migration from assembly/per-arch wrappers to generic C wrappers requires synchronized syscall list and compat branching.

- Hurd-specific startup/relocation hooks <-> generic set-hook abstractions
  - New/changed set-hook architecture layering indicates dependency between generic macros and mach/hurd init ordering.

## 5) Risk Signals in This Chunk

## 5.1 API/ABI churn risk near release
- Spawn terminal-control extension changed interface shape within days.
- Large `abilist` churn across many architectures increases risk of ABI drift if any target is missed.

## 5.2 Revert/reapply clusters
- Several topics show rapid revert/re-apply sequences:
  - 64-bit time timestamp conversion helpers/tests.
  - 64-bit `time_t` support for installed static binaries (apply/revert/apply).
- This pattern suggests active stabilization and possible edge-case fallout.

## 5.3 Cross-architecture consistency risk
- Massive synchronized changes in rtld audit, TLS/rseq, and libmvec increase chance of architecture-specific regressions.
- Additions/removals in assembly trampolines and fixup macros are particularly sensitive.

## 5.4 Security-sensitive areas touched
- Explicit CVE fixes appear for:
  - `realpath` behavior.
  - `getcwd` small-buffer error handling.
  - `sunrpc` buffer overflows.
- These areas can regress if downstream cherry-picks are incomplete.

## 5.5 Toolchain-conditional behavior
- `_FORTIFY_SOURCE=3`, GCC12 support, static PIE defaults/options, and early rtld flags imply compiler/version-conditional paths that may vary by build environment.

## 6) Notable Theme Buckets in This Slice

- **glibc 2.35 release prep**: version bumps, NEWS/INSTALL updates, translation refresh.
- **ELF/runtime linker modernization**: audit pipeline refactor; `dl_find_object`; PT_LOAD alignment correctness.
- **Linux time64/syscall modernization**: generalized wrappers and time-size aware APIs.
- **NPTL/TLS/rseq**: public rseq surface, registration flow, accessor header refactors.
- **Architecture growth**: major OpenRISC/or1k enablement (ABI lists, TLS, syscalls, loader integration).
- **libm/libmvec expansion**: broad x86_64 vector math function rollout with significant test footprint.
- **Allocator evolution**: hugepage/THP integration and memusage cleanups.

## 7) Unresolved Cross-Chunk References

Because this is chunk `00001-of-00002`, several items are incomplete or require next-chunk continuation to confirm final state:

- Final entry in this slice is truncated mid-file list:
  - `2021-11-25 ... linux: Add fanotify_mark C implementation` ends at `* sysdeps/`.
  - Remainder of that commit is in next chunk.

- Any final resolution beyond 2021-11-25 for fast-moving topics must be verified in chunk 2:
  - spawn terminal-control API shape (final exported surface).
  - time64/ldconfig/timestamp conversion stabilization after reverts.
  - rtld audit hook final wiring/cleanup.
  - libmvec expansion completion and any follow-up ABI corrections.
  - malloc hugepage/THP tunable semantics and follow-up fixes.

- Per-file merged conclusions are intentionally deferred because this task is chunk-scoped only.

## 8) Practical Takeaways for Repository Research

- Treat this chunk as a **high-change release-finalization window**.
- When mapping feature provenance, include both initial add and replacement/revert commits in chronology.
- For API claims, require corroboration from:
  - the next chunk,
  - current headers, and
  - architecture `abilist`/`Versions` files.
- For behavior claims in loader/threading/time paths, assume architecture-specific divergence until per-arch files are inspected directly.

### Chunk 2: `chunk-4f9c7b31ccae-00002-of-00002`

# Chunk Research Report

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.24`
- Chunk id: `chunk-4f9c7b31ccae-00002-of-00002`
- Byte range analyzed: `262144-485516` (223,372 bytes)
- Line count in extracted slice: ~5,607 lines
- Time window visible in this chunk: `2021-11-25` down to `2021-08-01` (reverse chronological changelog ordering)
- Approximate commit entries in this slice: 313

## Boundary Integrity Notes
- The chunk **starts mid-entry**. First visible lines are file-change bullets (e.g., `fanotify_mark.c`, multiple `syscalls.list` edits) without an opening date/author/commit header in this slice.
- The chunk ends cleanly at an entry (`2021-08-01 Open master branch for glibc 2.35 development`).
- Because the first entry header is missing, attribution for those opening bullet lines is an unresolved cross-chunk dependency (see Cross-Chunk section).

## High-Level Change Themes in This Chunk
- Heavy Linux syscall/header synchronization activity (Linux 5.13/5.14/5.15 constants and syscall tables).
- New/public API surface in math C2X and GNU areas (notably `fmaximum`/`fminimum` families, narrowing math helpers, `close_range` declaration exposure).
- Loader (`elf/`) behavior and infrastructure churn: DSO sorting, bootstrap correctness, tunables/minimal malloc interactions, symbol/property handling.
- Broad architecture updates (x86_64, powerpc, riscv, aarch64, hurd, etc.), with many ABI list touchpoints.
- Multiple bug-fix clusters for memory safety/leaks/races/deadlocks in runtime paths and tests.

## Visible APIs, ABI, and Data Surface

### 1) Syscall and kernel interface surface
- `Update syscall lists for Linux 5.14` and `Linux 5.15` across nearly all arch-specific `arch-syscall.h` files.
- Newly tracked syscall constants include `__NR_process_mrelease` (broad arch coverage) and `__NR_clone3` addition noted in `riscv/rv32` list.
- `sysdeps/unix/sysv/linux/syscalls.list` and many arch `syscalls.list` files modified, including the opening truncated entry (fanotify-related additions likely tied to this).

Implication:
- Internal syscall wrappers and generated syscall metadata are being kept in sync with newer kernels; this is compatibility-critical and cross-arch-sensitive.

### 2) Public/network/protocol constants
- `sysdeps/unix/sysv/linux/bits/socket.h`:
  - `PF_MCTP` and `AF_MCTP` added.
  - `PF_MAX` updated.
- `inet/netinet/in.h`:
  - `INADDR_DUMMY` added.
- `sysdeps/unix/sysv/linux/bits/ptrace-shared.h`:
  - `__ptrace_rseq_configuration` support added for `PTRACE_GET_RSEQ_CONFIGURATION`.

Implication:
- User-visible constants/ABI-facing headers changed; downstream software may compile against newly available macro symbols.

### 3) `close_range`/`closefrom` API restructuring
- `posix/unistd.h`: GNU `close_range` declaration added in this refactor window.
- `io/close_range.c`: new centralized implementation path for `__close_range`.
- Linux/Hurd specific `bits/unistd_ext.h` declarations adjusted (removed in sysdeps-level headers, consolidated behavior).
- Fallback semantics gated via kernel feature macros (`__ASSUME_CLOSE_RANGE`) in `kernel-features.h` and `closefrom_fallback.c`.

Implication:
- Public API exposure and internal fallback policy were both changed; behavior depends on compile-time kernel version assumptions and runtime fallback code paths.

### 4) Math/C2X API expansions and gating behavior
- `math/bits/mathcalls.h` and `math/tgmath.h` changed significantly:
  - Added `fmaximum`, `fminimum`, `fmaximum_num`, `fminimum_num`, `fmaximum_mag`, `fminimum_mag`, `fmaximum_mag_num`, `fminimum_mag_num`.
  - Added narrowing math entry points/macros (`fsqrt`, `dsqrt`, `ffma`, `dfma`) in C2X/IEC60559-gated contexts.
  - Added `exp10` macro support.
  - Follow-up adjustments removed/restricted some C2X tgmath macro definitions (`fmaxmag`/`fminmag` policy correction).
- `math/Versions` and many per-arch `libm.abilist` files updated, signaling explicit ABI surface updates.

Implication:
- This is not just implementation change; it is ABI/API contract growth with standards-gated behavior and multi-arch symbol list churn.

### 5) New internal libc ABI entry: `__memcmpeq`
- `string/Versions` plus broad `libc.abilist` updates across many architectures indicate ABI introduction of `__memcmpeq`.
- Follow-up includes hidden defs and x86_64 optimized implementations (`sse2`, `avx2`, `evex`) and tests/benchmarks.

Implication:
- Internal-use symbol with ABI bookkeeping across targets; potential linkage/versioning sensitivity if any arch list drifted.

### 6) Locale/data updates
- `NEWS` notes and locale machinery updates include:
  - Generic `C.UTF-8` locale addition.
  - Unicode 14.0.0 update.
  - Collation/codepoint-related support changes.

Implication:
- Behavioral/data changes in locale handling can affect string collation and environment-dependent program behavior.

## Control Flow and Behavioral Changes (from changelog-visible function mentions)

### 1) Loader and namespace flow changes
- `elf/dl-load.c` and related loader paths repeatedly modified:
  - `la_activity (LA_ACT_ADD)` moved to execute after namespace list insertion.
  - DSO sorting behavior fixed/optimized and made tunables-aware.
  - bootstrap/dynamic-info access (`elf_get_dynamic_info`) corrected across `rtld.c`, `dl-load.c`, `dl-reloc-static-pie.c`, and machine headers.
- `r_debug` structure extended for multi-namespace support (noted in NEWS/entries).

Control-flow risk area:
- Startup/relocation code path ordering is delicate; slight ordering shifts can alter audit hooks and namespace visibility timing.

### 2) Threading/signal/mutex paths
- `nptl/pthread_create.c::start_thread` updated for signal-mask/setjmp interactions.
- `pthread_kill` behavior tightened to target specific thread; race tests added.
- PI mutex path enhancements include `FUTEX_LOCK_PI2` support and `CLOCK_MONOTONIC` support; lock fast paths adjusted (new read-lock macro, CAS load optimizations).

Control-flow risk area:
- Synchronization and signal paths can regress in rare timing windows; the changelog explicitly references prior races/deadlocks.

### 3) `close_range` fallback selection flow
- Fallback function placement and compilation conditions changed (`fstatat` and `close_range` related fallbacks both adjusted).
- Conditional compilation around kernel assumptions (`__ASSUME_CLOSE_RANGE`, `__ASSUME_STATX`) modifies whether fallback code is emitted.

Control-flow risk area:
- Behavior divergence across kernel versions/build assumptions; potential for missing fallback on mismatched environments.

### 4) Regex and parser safety flows
- `posix/regexec.c::re_search_internal` changed to fix buffer read overrun.
- Additional regex refactors (unnesting nested functions in `regcomp.c`) suggest cleanup + correctness pressure.

Control-flow risk area:
- Regex engine search loops and boundary checks are historically fragile and performance-sensitive.

## Dependency and Toolchain Signals

### Kernel feature dependencies
- Linux 5.13/5.14/5.15 constants/syscalls adopted.
- Feature macros in `kernel-features.h` expanded (`__ASSUME_CLOSE_RANGE`, `__ASSUME_FUTEX_LOCK_PI2`).

### Linker/toolchain dependencies
- Multiple `configure`/`configure.ac` updates around linker behavior:
  - LLD acceptance/version handling.
  - `-fuse-ld=lld` macro handling fixes.
  - `-mtls-dialect=gnu2` linker support checks.
  - `R_RISCV_ALIGN` / `-mno-relax` gating.
  - x86 checks cleanup for AVX512 toolchain probing.
- Build scripts (`build-many-glibcs.py`) updated for kernel/binutils variants.

### Test/benchmark infrastructure dependencies
- New/modified support helpers and test drivers for loader ordering and concurrency race tests.
- Expanded microbench and benchtest datasets for libmvec/string functions.

## Risk Assessment (within this chunk)

### High risk
- Loader (`elf/`) bootstrap, namespace, and DSO ordering changes:
  - Impacts process start, relocation, LD_AUDIT behavior, and tunables-dependent code paths.
- Broad ABI list updates (`libc.abilist`, `libm.abilist`, `Versions`):
  - Cross-arch consistency risk; any missed list update can cause symbol/version test failures.

### Medium risk
- `close_range`/`closefrom` refactor and fallback gating:
  - Compile-time and runtime behavior can differ across kernel/toolchain combinations.
- Threading/mutex/signal race fixes:
  - Likely correct but timing-sensitive regressions remain plausible.
- C2X math API gating/macros:
  - Header macro policy churn (add/remove/re-add in gated forms) can break edge-case compilations.

### Lower risk (but broad impact)
- Benchmark/test-only additions and input file comment cleanup.
- Style/refactor-only entries (e.g., unnest nested functions) unless they intersect parser/loader critical paths.

## Unresolved Cross-Chunk References
- Opening truncated bullet list (starts with `fanotify_mark.c` and multiple `syscalls.list` modifications) lacks:
  - date/author
  - commit hash
  - title rationale
- To fully attribute and interpret that initial syscall/fanotify change set, the preceding chunk is required.
- No other hard truncation gaps were observed at the end boundary of this chunk.

## Practical Index of Notable Commits in This Slice
- `456b3c08b6fe...`: `io: Refactor close_range and closefrom`
- `c52ef24829f9...`: `regex: fix buffer read overrun in search [BZ#28470]`
- `3387c40a8bba...`: `Update syscall lists for Linux 5.15`
- `89dc0372a905...`: `Update syscall lists for Linux 5.14`
- `bdeb7a8fa998...`: `Add PF_MCTP, AF_MCTP from Linux 5.15 to bits/socket.h`
- `98149b16d645...`: `Add PTRACE_GET_RSEQ_CONFIGURATION from Linux 5.13 to sys/ptrace.h`
- `fb8948963676...`: `Add INADDR_DUMMY from Linux 5.13 to netinet/in.h`
- `44829b3ddb64...`: `String: Add support for __memcmpeq() ABI on all targets`
- `90f0ac10a74b...`: `Add fmaximum, fminimum functions`
- `b3f27d8150d4...`: `Add narrowing fma functions`
- `abd383584b16...`: `Add narrowing square root functions`
- `15a0c5730d1d...`: `elf: Fix slow DSO sorting behavior in dynamic loader (BZ #17645)`
- `bf433b849ae6...`: `elf: Remove Intel MPX support (lazy PLT, ld.so profile, and LD_AUDIT)`
- `466f2be6c080...`: `Add generic C.UTF-8 locale (Bug 17318)`

## Worker Output Constraint Check
- Per instruction, only chunk-level research output was produced.
- No merged per-file report was created.
