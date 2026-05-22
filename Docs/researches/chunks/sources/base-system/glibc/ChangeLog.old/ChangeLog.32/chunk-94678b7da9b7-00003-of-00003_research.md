# Chunk Research Report

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.32`
- Chunk id: `chunk-94678b7da9b7-00003-of-00003`
- Byte range analyzed: `524288-550720`
- Slice size: `26432` bytes (`795` decoded lines)
- Temporal span visible in this chunk: `2025-08-14` down to `2025-07-28` (reverse-chronological changelog order)
- Boundary notes:
  - Chunk starts mid-entry (`fied.` plus symbol/file bullets), so the first commit header/title is not visible in this slice.
  - Chunk ends cleanly at the `2025-07-28` version bump entry.

## High-Level Themes In This Slice
1. ABI/versioning updates on x86 (`GLIBC_ABI_*` additions in `sysdeps/*/Versions` and related `Makefile`s).
2. Heavy allocator churn in `malloc/` with rapid patch+revert cycles on `2025-08-04`, followed by re-landed fixes through `2025-08-10`.
3. `scanf` behavior hardening and test expansion (especially BZ `#12701`), including field-width enforcement for real-number parsing.
4. Loader/runtime correctness fixes (`_dl_find_object`, `rtld` phdr handling), plus new ELF regression tests.
5. Test and support hygiene updates (temp-file cleanup, subprocess handling, chroot-related test behavior, FUSE payload handling).

## Quantitative Snapshot (Chunk-Local)
- Dated entries: `69`
- Commit IDs visible: `69` (`69` unique)
- File-change bullets (`* path:`): `142` (`105` unique paths)
- Symbol/action bullets (`(symbol):`): mostly function-level updates with:
  - `97` `Modified function` markers
  - `18` `New function` markers
  - `13` `Remove function` markers
- New files: `8`
- Dominant path roots by file-bullet frequency:
  - `sysdeps`: `65`
  - `malloc`: `30`
  - `elf`: `9`
  - `benchtests`: `8`
  - `stdio-common`: `6`

## Visible APIs / ABI / Config / Data Surfaces

### 1) ABI and symbol-version surfaces
- x86/i386 version namespace additions:
  - `x86-64: Add GLIBC_ABI_DT_X86_64_PLT` (BZ `#33212`)
  - `i386: Add GLIBC_ABI_GNU_TLS` (BZ `#33221`)
  - `x86-64: Add GLIBC_ABI_GNU2_TLS` (BZ `#33129`)
- Files touched: `sysdeps/x86_64/Versions`, `sysdeps/i386/Versions`, arch `Makefile`s.
- Hurd ABI lists are touched in the leading truncated fragment (`sysdeps/mach/hurd/*/{libc,libpthread}.abilist`), indicating symbol-surface adjustments tied to the missing prior header context.

### 2) Public/header-adjacent surfaces
- `inet/bits/inet-fortified.h`: namespace-fix entry (`bug 33227`) touches `__NTH` usage.
- `sysdeps/gnu/errlist.h`: architecture error-list completion for MIPS/SPARC.
- `version.h`: release metadata bump (`RELEASE`, `VERSION`) to `2.42.9000`.

### 3) Config/build surfaces
- `Makeconfig`: machine compiler flags filtered into assembler flags.
- `scripts/build-many-glibcs.py`: toolchain/version baseline updates and LoongArch gnu-sf build-failure fix.
- Arch `Makefile` subdirectory-check consolidations (`i386`, `x86_64`).

### 4) Test/data surfaces
- New regression tests:
  - `localedata/tst-scanf-width-digit.c`
  - `localedata/tst-scanf-width-point.c`
  - `sysdeps/unix/sysv/linux/tst-copy_file_range-large.c`
  - `elf/tst-link-map-contiguous-{ldso,libc,main}.c`
  - `iconv/tst-iconvconfig.sh`
- Locale data addition: `localedata/locales/en_SE` (ISO8601-focused locale profile).
- Benchmark input/data changes: `benchtests/atan2-inputs`, randomized memcpy/memset benchmark arrays.

## Control-Flow and Behavioral Changes (Inferred from Changelog Statements)

### 1) `scanf` parsing path hardening
- `stdio-common/vfscanf-internal.c` updates include:
  - Rejecting significands without digits (BZ `#12701`).
  - Not reading real-number input beyond field width.
  - Introduction of helper `inchar_in_field` in non-wide path.
- Broad test-matrix expansion across float/double/long-double formats (`a/e/f/g`), implying parser state-machine and boundary-condition tightening.

### 2) Allocator path changes (`malloc/*`)
- Key paths touched: `sysmalloc`, `sysmalloc_mmap`, `tcache_thread_shutdown`, `checked_request2size`, `__libc_free`, `__libc_realloc`, `tcache_key_initialize`, THP-related code.
- Notable control-flow turbulence on `2025-08-04`:
  - A sequence of allocator refactors landed (`Change mmap representation`, dumped-heap removal, tcache shutdown change, THP/`__curbrk` updates, MALLOC_DEBUG update).
  - Multiple immediate reverts then follow the same day for those changes.
  - Later entries (Aug 8-10) reintroduce selected fixes in narrower form.
- Risk implication: high short-term regression sensitivity in allocator invariants and debug/compat behavior.

### 3) ELF loader/object mapping behavior
- `_dl_find_object` and related flow updated to handle `ld.so` with non-contiguous `LOAD` segments (bug `31943`).
- `rtld_setup_phdr` extracted then used in follow-up commits; phdr setup flow becomes explicit and reusable.
- New targeted ELF tests indicate behavior is validated against contiguous/non-contiguous link-map assumptions.

### 4) Support/test harness behavior
- Temp-file lifecycle cleanup in subprocess/test helpers (`support_subprocess`, `tst-fopen-threaded`, `tst-env-setuid`).
- `tst-freopen4-main.c` chroot subprocess handling was added then reverted next day; this is a visible behavior rollback.
- FUSE support enum extended with `COPY_FILE_RANGE` payload type, improving event-model coverage.

### 5) NPTL and abort/fork correctness
- `nptl/cancellation.c`: `__syscall_cancel` fix for return values larger than `INT_MAX` (BZ `33245`).
- `stdlib/abort.c`: post-fork lock-reset path adjusted (`__abort_fork_reset_child`) to address double-lock init issue (BZ `#32994`).

## Dependencies and Coupling Signals
- Kernel/OS coupling:
  - Linux copy-file-range behavior and FUSE interaction.
  - Loader/phdr assumptions in ELF runtime.
- Architecture coupling:
  - x86 ABI namespace/version changes.
  - Hurd ABI list edits in truncated boundary fragment.
  - LoongArch toolchain profile fix in build scripts.
- Test-infra coupling:
  - Many behavioral fixes are paired with new tests, suggesting dependency on support harness correctness (`support_*`, localedata tests, ELF tests).
- Compatibility coupling:
  - `malloc-debug` includes `SHLIB_COMPAT`-guarded paths in revert entries, indicating legacy state-format compatibility constraints.

## Risks and Maintenance Hotspots
1. Allocator instability window (`2025-08-04`): rapid patch/revert cycles in core heap paths increase risk of partial backports or downstream divergence.
2. ABI/version tag expansion on x86: symbol-version namespace mistakes can cause runtime linker incompatibilities if not consistently propagated.
3. Parser correctness/security surface (`vfscanf`): field-width and significand validation are historically bug-prone and can regress silently without full matrix coverage.
4. Test harness side effects: temp-file/chroot/subprocess handling changes can create nondeterministic CI failures across permissions/filesystem environments.
5. Truncated leading fragment: includes `__pthread_setschedprio` and many `libc_hidden_proto` updates without visible commit title, so intent/risk classification is incomplete in this chunk alone.

## Unresolved Cross-Chunk References
- Leading partial entry (lines 1-23 of this slice) is incomplete:
  - Missing date/commit/title/primary file list.
  - Visible clues include repeated `libc_hidden_proto` edits, `__pthread_setschedprio` new function, and Hurd `libc/libpthread.abilist` updates.
  - Full interpretation requires previous chunk: `chunk-94678b7da9b7-00002-of-00003`.
- The Aug 4 allocator revert storm references commit subjects that are visible here, but full causal context may start slightly earlier in chunk `00002`.

## Merge Readiness Note
- All three chunk reports for this source now exist (`00001`, `00002`, `00003`), but this worker output intentionally remains chunk-scoped and does not produce a merged per-file report.
