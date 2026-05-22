# Chunk Research: `ChangeLog.19` (chunk-238e26ceed92-00004-of-00007)

## Scope
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.19`
- Byte range analyzed: `786432-1048576`
- Analysis limited to visible content in this slice only.
- This chunk starts and ends mid-entry, so some items are partial by definition.

## Boundary Integrity Notes
- Start boundary is mid-change (no date header at first line), beginning with continuation of `scandir`/`scandirat`/`scandir64` consolidation notes.
- End boundary is mid-entry in a long `_Float32` ABI list (`sysdeps/unix/sysv/linux/tile/...` line is cut).
- Therefore, both leading and trailing entries require adjacent chunks for complete closure.

## High-Level Change Themes Observed
- Large Linux syscall-wrapper consolidation across architectures (`scandir64`, `getdents64`, `readdir64`, `sigaction`, `opendir`, `umount`, `arch-fork` paths).
- Extensive GNU/Hurd + HTL internal refactoring (headers, hidden defs/protos, lock/thread internals, cthreads compatibility edges, abilist/version maintenance).
- Math/libm evolution: new algorithms/tables, new tests, narrowing arithmetic entry points, `_Float32` surfacing, multiarch assembly tuning.
- ELF/rtld correctness and metadata expansion (`SHN_ABS` handling, symbol address computation paths, new ELF constants, static PIE support work).
- Locale/time internationalization changes (alternative month names, locale collation/test updates, parser/formatter behavior coverage).
- Heavy build/test infrastructure churn (many `Makefile` flags, compiler behavior tweaks, regenerated files, CI-oriented tests and xfails).

## Visible APIs / Config / Data Changes

### Public or quasi-public interface surface
- Added/updated macros and constants:
- `HWCAP_ASIMDFHM` (AArch64 hwcap) and `_DL_HWCAP_COUNT` increment; later also `HWCAP_SHA3` appears in this slice.
- `RWF_APPEND` in `bits/uio-ext.h` + Linux variant; documented in manual and used in tests.
- `SHT_X86_64_UNWIND`, `NT_ARM_SVE`, `DF_1_STUB` additions in ELF headers.
- `RLIM_SAVED_MAX`, `RLIM_SAVED_CUR`, and termios exposure adjustments (`IXANY`, `IUCLC`, `OLCUC`, `OFDEL`, `XCASE`) in conditional feature blocks.

- Symbol/version/ABI declarations touched heavily:
- Repeated multi-arch `libc.abilist`/`libm.abilist` updates (broad architecture sweep).
- `math/Versions`, `stdlib/Versions`, `wcsmbs/Versions` updated for new function sets (`_Float32`, narrowing ops).
- Several Hurd/HTL version-script and GLIBC_PRIVATE export adjustments.

### Internal headers/types and struct layout-affecting changes
- New type/header split and include movement:
- `bits/types/struct_sched_param.h` added and referenced from multiple places.
- `sysdeps/pthread/bits/types/sigevent_t.h` introduced (pthread-aware structure field typing).

- Signal internals refactor:
- `sysdeps/generic/internal-signals.h` introduces helpers (`__clear_internal_signals`, `__is_internal_signal`, block/restore helpers).
- Callers (`sigaction`, `sigaddset`, `sigdelset`, `sigfillset`, BSD signal wrappers) moved to helper-based behavior.

### Config/build data and release metadata
- Release state transitions are present in-chunk:
- `version.h` toggled through development/stable markers and `VERSION` values (`2.27.9000` and `2.27` visible here).
- `include/features.h` minor version update to 2.27 noted.
- Kernel syscall name table updated to Linux `4.16` in this slice.

- Build-system policy/config changes include:
- `Makeconfig` changes around `-fno-math-errno` and `-no-pie` gating.
- Static PIE support plumbing appears (`--enable-static-pie`, new static reloc objects, rtld support helpers).
- Numerous regenerated files (`configure`, `INSTALL`, architecture preconfigure outputs).

## Control-Flow / Behavioral Changes (Visible)
- Directory-entry stack behavior normalized:
- `getdents`/`getdents64` and `readdir`/`readdir64` logic shifted toward common Linux base implementations with compatibility symbols when required.
- Arch-specific duplicates are removed in many places, implying shared code paths and reduced divergence.

- Signal behavior hardening:
- Internal NPTL signals are explicitly filtered/checked through new helper APIs.
- Block/restore signal mask routines are corrected to actually enforce intended behavior.
- `sigaction` machinery standardized with hooks (`STUB`, `SET_SA_RESTORER`, `RESET_SA_RESTORER`) and arch cleanup.

- Dynamic loader address computation correctness:
- `SHN_ABS` handling and symbol-address macros changed across generic and arch machine code paths.
- Impacts resolution behavior in `dl-runtime`, `dl-symaddr`, and relocation routines.

- Math behavior/performance shifts:
- New `e_exp`/`eexp.tbl` path and removal/replacement of older slow path in places.
- Narrowing arithmetic test/function expansion (`fadd`/`fsub` families).
- `_Float32` support surfaced via versions and docs.

- Hurd/HTL runtime behavior refactors:
- Locking/thread internals moved/reorganized (`hurdlock`, `lowlevellock`, cleanup frame struct changes, thread state macros).
- Hidden symbol management expanded for internal calls.
- Some legacy files removed while replacement abstractions introduced.

## Dependency and Coupling Signals
- Strong coupling between:
- `sysdeps/unix/sysv/linux/*` wrappers and feature macros (`_DIRENT_MATCHES_DIRENT64`, restorer hooks, internal-signal helpers).
- `elf/*`, `sysdeps/*/dl-machine.h`, and generic loader macros (`SYMBOL_ADDRESS`/lookup behavior).
- `math/*` implementations, generated tables, `Versions`, and per-arch abilists.
- Hurd + HTL headers, version scripts, and hidden symbol declarations (internal ABI discipline).
- Locale data files, locale tools (`gperf` output), and time parser/formatter tests.

- Toolchain/test dependencies visible:
- Many updates mention GCC warnings/behavior (`-Wmaybe-uninitialized`, volatile counters, regenerated inline behavior).
- Tests added/xfail’d across POSIX/UNIX profiles for Hurd i386-gnu reveal conformance gating dependencies.

## Risk Hotspots
- ABI/compat risk:
- Broad `abilist` churn and new versioned exports across many arches can introduce symbol drift if any list is incomplete.

- Cross-arch behavior risk:
- Removal of arch-specific syscall wrappers in favor of shared implementations can regress edge architectures if assumptions diverge.

- Signal correctness risk:
- Internal-signal filtering and mask logic rewrites are high-impact for cancellation, timer internals, and async behavior.

- Loader/linker risk:
- `SHN_ABS` and symbol address calculation changes touch relocation-critical code paths across many machine backends.

- Hurd/HTL migration risk:
- Significant internal header/type/lock refactoring plus hidden symbol changes can break subtle runtime semantics or old compatibility expectations.

- Locale/time parsing risk:
- `alt_mon` and time parsing/formatting changes affect user-facing date parsing in locale-sensitive flows; regressions can be data-driven.

## Notable Bug IDs Explicitly Visible in this Chunk
- Examples include: `BZ #19818`, `#22391`, `#23037`, `#22947`, `#22577`, `#22568`, `#22524`, `#21314`, `#10871`.
- The chunk contains many more BZ references; only representative set listed here.

## Unresolved Cross-Chunk References
- Leading unresolved context:
- The first lines continue a prior entry about `scandir` tail/commonization and dirent64 matching semantics; opening rationale and full file list begin in previous chunk.

- Trailing unresolved context:
- The `_Float32` architecture abilist update sequence is cut at the end (`tile/...` path truncated), so full completion continues in next chunk.

- Additional unresolveds by nature of ChangeLog format:
- Some “Likewise” lines in this slice depend on earlier bullets within same or adjacent entries for full semantic detail; boundary cuts may hide the anchor bullet.

## Worker Output Status
- Per-chunk research document created.
- No per-file merged report produced (as required).
