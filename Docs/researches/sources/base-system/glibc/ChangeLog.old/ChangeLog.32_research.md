# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.32

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.32`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.32/chunk-94678b7da9b7-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.32/chunk-94678b7da9b7-00002-of-00003_research.md` |
| 3 | 524288-550720 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.32/chunk-94678b7da9b7-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-94678b7da9b7-00001-of-00003`

# Chunk Research Report

- Worker slot: 16
- Chunk id: `chunk-94678b7da9b7-00001-of-00003`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.32`
- Byte range analyzed: `0-262144` (only)
- Output: `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.32/chunk-94678b7da9b7-00001-of-00003_research.md`

## 1) Scope and Boundary

This chunk is a `glibc` ChangeLog segment (historical metadata), not executable code. It records commit-level changes, touched files, and many function-level symbols.

Boundary observations for this exact byte range:
- Starts at file beginning with entry date `2026-01-23`.
- Contains `324` dated entries and `324` commit IDs.
- Date span visible in this chunk: `2026-01-23` down to `2025-10-30`.
- Ends mid-entry at line 6501 with truncated title text: `riscv: memcpy_noalignment: Reorder to store via a3, then `.
- Therefore, the final visible entry continues in the next chunk.

## 2) What This Chunk Contains (High-Level)

The chunk captures release/maintenance activity across many glibc subsystems, heavily concentrated in `sysdeps/*` (architecture and platform code), with additional changes in threading, malloc, math, resolver, loader/elf, headers, build system, and documentation.

Quantitative profile from this chunk only:
- Entries: `324`
- Unique authors: `43`
- Path change lines (`* file: ...`): `1779`
- Unique touched paths: `1121`
- Function-level annotations: `1606`
- Conditional function annotations (`[COND](func): ...`): `878`
- File action labels observed:
  - `Modified.`: `1470`
  - `New file.`: `140`
  - `Delete file.`: `88`
  - `Move to...`: `40`
  - `... here.` (move metadata continuation): `40`

Most-touched path roots (counted from touched-path lines):
- `sysdeps` (`1149`)
- `nptl` (`70`)
- `math` (`61`)
- `htl` (`41`)
- `malloc` (`39`)
- `po` (`39`)
- `include` (`31`)
- `stdlib` (`30`)
- `benchtests` (`29`)

## 3) Visible APIs, Config Surfaces, and Data Surfaces

Because this is a ChangeLog, APIs/config are inferred from commit titles and touched files.

### 3.1 Public API and ABI-facing surfaces mentioned

Examples of user-facing or ABI-relevant headers/interfaces touched in this chunk:
- `include/features.h` (`__GLIBC_MINOR__` update)
- `version.h` (`RELEASE`, `VERSION`)
- `assert/assert.h` (C23 variadic assert support)
- `math/fromfp.h`, `math/compat_fromfp.h`, `math/bits/mathcalls.h`, `math/math.h`, `math/tgmath.h`
- `malloc/malloc.h` (C23-sized free family integration context)
- `sysdeps/unix/sysv/linux/bits/fcntl-linux.h` (adds `AT_EXECVE_CHECK`)
- `io/bits/statx-generic.h`, `io/bits/types/struct_statx.h` (new Linux `statx` flags/constants)
- `sysdeps/unix/sysv/linux/bits/openat2.h` and `linux: Add openat2` entry
- `elf/elf.h`, `include/link.h` (loader/ELF behavior changes)

API/semantic themes visible:
- C23 feature expansion (`assert` variadic macro, `long_double_t` and `_FloatN_t`, const-preserving macros, header version macros).
- Memory allocation API updates (C23 `free_sized`, `free_aligned_sized` integration and follow-up changes).
- Linux UAPI alignment updates (`statx`, `fcntl` flags, `openat2`).

### 3.2 Security/advisory data surfaces

Security metadata and fix tracks are explicit:
- Advisory files:
  - `advisories/GLIBC-SA-2026-0001` (new)
  - `advisories/GLIBC-SA-2026-0002` (new + modified)
  - `advisories/GLIBC-SA-2026-0003` (new + modified)
- CVE-referenced fixes in this chunk include:
  - `CVE-2025-15281` (`wordexp` reuse reset)
  - `CVE-2026-0951` (advisory addition/update)
  - `CVE-2026-0861` (`memalign` overflow check reinstate)
  - `CVE-2026-0915` (resolver NSS DNS `getnetbyaddr` fix)
- `NEWS` has multiple release-note curation commits (bugs, security advisories, editorial grouping).

### 3.3 Build/config/test surfaces

Config/build system paths repeatedly touched:
- `configure`, `configure.ac`, `config.h.in`, `Makerules`, numerous `*/Makefile`
- scripts such as `scripts/build-many-glibcs.py`, `scripts/test-installation.pl`, `scripts/dso-ordering-test.py`, `scripts/update-copyrights`

Test/benchmark surfaces:
- Added/updated tests in `posix`, `malloc`, `resolv`, `sysdeps/pthread`, `elf`, etc.
- Bench and perf coverage updates in `benchtests/*`.

Data/documentation churn surfaces:
- `po/*.po` and `po/libc.pot` regeneration/translation import.
- Manual/doc updates (`manual/*`, `INSTALL`, `NEWS`, contributor docs).

## 4) Control Flow and Behavioral Changes (Inferred)

This chunk contains many function-level modifications; notable control-flow/behavior tracks include:

- `posix/wordexp.c (parse_dollars)`:
  - Reset behavior with `WRDE_REUSE` for `wordexp_t` fields; indicates state-machine correctness hardening tied to CVE/BZ.

- Dynamic loader/environment handling (`elf` and related tests):
  - `LD_PROFILE` ignored if `LD_PROFILE_OUTPUT` not set (bug fix).
  - AArch64 loader security-related handling for `LD_AUDIT`, `LD_PRELOAD`, BTI, and GCS with new tests and logging (`LD_DEBUG=security`).

- Threading behavior (`nptl`, `htl`):
  - Cancellation and join semantics adjusted (`pthread_{clock,timed}join{_np}`, `pthread_exit`, futex wait path).
  - Synchronization/state transitions refined (`set_tid_address` usage removal context).

- Allocator control flow (`malloc`):
  - Major fastbin infrastructure removal/refactoring sequence (multiple commits in tight window).
  - Alignment overflow check reintroduced in `memalign` (security-critical guard path).
  - THP initialization/default behavior adjustments (including AArch64 defaults).

- Resolver behavior (`resolv`):
  - Fix for NSS DNS `getnetbyaddr` backend.
  - Test additions around NOERROR/NODATA handling.

- Math behavior:
  - `pow/powf` special-case fixes and xfail removal.
  - Ongoing C23-related type/API transitions around fromfp and related headers.

- Cross-arch low-level behavior (`sysdeps/*`):
  - Atomic machinery consolidation/removal of architecture-local macros across many targets.
  - IFUNC/relocation and platform loader fixes (e.g., LoongArch, x86, AArch64, Hurd paths).

## 5) Dependencies and Couplings

Dependencies visible from change descriptions and touched areas:
- Linux kernel interface coupling:
  - `openat2`, `statx` flag synchronization, `AT_EXECVE_CHECK`, vDSO handling.
- Architecture/security feature coupling:
  - AArch64 BTI/GCS behavior, loader security diagnostics, architecture-specific atomic and TLS code.
- Compiler/toolchain coupling:
  - Clang and `-Os` build fixes; support for `__attribute__` on `tcc`; `libgcc_s`-conditioned build behavior.
- Standards coupling:
  - Significant C23 enablement and macro/type semantics adjustments.
- Test infrastructure coupling:
  - `support/test-driver.h`, benchmark harness changes, targeted regression tests linked to BZ/CVE fixes.

## 6) Risks and Maintenance Signals

Risk indicators present in this chunk:
- Security-sensitive areas changed repeatedly:
  - Resolver, allocator bounds/alignment checks, wordexp state reuse, dynamic loader env handling.
- Broad refactor risk:
  - Multi-commit removal of fastbin paths in malloc could induce regressions if tests miss edge cases.
- Cross-architecture fragility:
  - Large `sysdeps/*` footprint and atomic/TLS/IFUNC edits suggest high platform-variance risk.
- Standards transition risk:
  - C23 macro/type changes in headers can affect ABI expectations, source compatibility, and diagnostics.
- Documentation vs implementation drift:
  - Heavy `NEWS`/manual churn indicates active reconciliation; stale downstream assumptions are possible.

## 7) Unresolved Cross-Chunk References

Items requiring subsequent chunk(s) to fully resolve:
- The final entry in this chunk is truncated:
  - `2025-10-30  Yao Zihong ... COMMIT: 09a94c86...`
  - Title line is cut mid-sentence; touched files/functions are not visible here.
- Any continuation of late-October 2025 commits and older history is outside this byte range and must be read from:
  - `chunk-94678b7da9b7-00002-of-00003` and `chunk-94678b7da9b7-00003-of-00003`.
- Several entries in this chunk show unusual formatting with author/co-author lines where commit IDs are absent on the immediate following line; full contextual interpretation may require neighboring chunk continuity and/or original git history.

## 8) Notes for Final Per-File Merge (Deferred)

Do not produce merged report yet. When all three chunks are available, merge should:
- Correlate multi-commit themes across chunks:
  - C23 rollout
  - malloc fastbin removal sequence
  - loader security hardening (BTI/GCS/LD_* semantics)
  - advisory/CVE timeline
- Separate documentation/translation churn from behavior-changing commits.
- Preserve the truncation boundary evidence from this chunk to avoid mis-attributing incomplete final entry details.

### Chunk 2: `chunk-94678b7da9b7-00002-of-00003`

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

### Chunk 3: `chunk-94678b7da9b7-00003-of-00003`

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
