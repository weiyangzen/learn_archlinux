# Chunk Research Report

## Scope
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.16`
- Chunk: `chunk-f8f4587d1a8f-00001-of-00002`
- Byte range analyzed: `0-262144`
- Coverage in this chunk: ChangeLog entries from **2006-05-03** down to **2005-12-13**, with the final entry truncated at chunk boundary.
- Structural note: this is historical ChangeLog metadata, not executable code; findings describe recorded code changes and inferred impact.

## High-Level Observations
- This chunk is dense and broad: 266 dated entries, 4344 touched-file lines (3673 unique paths), heavily concentrated in `sysdeps/*`.
- Dominant themes:
  - Resolver and address selection behavior (`getaddrinfo`, RFC3484, `/etc/gai.conf`).
  - `nscd` reliability/privilege/control changes.
  - NIS/NIS+ parser and batch-read refactoring.
  - Linux syscall surface growth (`tee`, `splice`, `sync_file_range`, `vmsplice`, `unshare`, `*at`, `ppoll`, `pselect`) and symbol version exports.
  - Major long-double ABI/redirect (`__LDBL_COMPAT`, nldbl, header redirection) work.
  - Build/config system reorganization.
  - Massive repository-wide source relocation from `sysdeps/generic/*` into subsystem directories (started in this chunk, not finished here due truncation).

## Visible APIs / Config / Data

### Resolver and address selection APIs/config
- `getaddrinfo` behavior and sorting logic evolved repeatedly:
  - Added `/etc/gai.conf` support with configurable label/precedence tables and byte-order fix for defaults (`sysdeps/posix/getaddrinfo.c`, `posix/gai.conf`) (lines 3-9).
  - Added/updated tests `tst-rfc3484`, `tst-rfc3484-2`, `tst-getaddrinfo3` (lines 8-9, 79-80, 374-375).
  - Added `struct in6addrinfo` and extended `__check_pf` interaction for deprecated/temporary IPv6 source address handling (lines 354-368).
  - Implemented additional RFC3484 sort rules via `rfc3484_sort` and new `in6aicmp` (lines 362-365).
- New user-visible config file introduced: `posix/gai.conf` (line 7).

### NSS / NIS / NIS+ interfaces and knobs
- New/centralized NSS default handling for libnsl:
  - `nis/nss-default.c` and `nis/libnsl.h` introduced (lines 421-422).
  - `nis/Versions (libnsl) [GLIBC_PRIVATE]` exports `_nsl_default_nss` (line 419).
- New flag/config variable for batch iteration behavior:
  - `SETENT_BATCH_READ` added to parser/docs/flags (`nis/nss-default.c`, `nis/nss`, `nis/libnsl.h`) (lines 139-141).
  - NIS/NIS+ passwd/group/service code updated to support it (lines 115, 146-147).
- NIS+ parser API tightening:
  - `_nss_nisplus_parse_pwent` gained an `entry` parameter.
  - `_nss_nisplus_parse_pwent_chk` introduced (lines 108-115).
- NIS symbol export pruning:
  - No longer exporting some parser helpers (`_nss_nisplus_parse_grent/_pwent/_spent`) (lines 405-406).

### NSCD control/config interfaces
- `nscd.conf` gains `auto-propagate` lines and parser support (`nscd_parse_file`) (lines 203-205).
- `struct database_dyn` gains `propagate` field and earlier changed filename storage to array to avoid relocations (lines 85-86, 202).
- Privilege handling path adjusted toward `setresuid/setresgid` and optional capabilities flow (`libcap`) (lines 161-164, 213-221).

### Exported symbols and syscall surface
- Linux API exposure expanded in this chunk:
  - `vmsplice` exported as `vmsplice@@GLIBC_2.5` (lines 186-188).
  - `tee` exported as `tee@GLIBC_2.5` (lines 391-393).
  - `splice` exported with `GLIBC_2.5` and `sync_file_range` exported `GLIBC_2.5` (lines 800-818).
  - `unshare` declared/exported and added to syscall lists (`GLIBC_2.4`) (lines 2004-2007).
  - `ppoll` introduced, declared in `io/sys/poll.h`, exported for `GLIBC_2.4` (lines 2534-2539).
- Fortify/check interface expansion:
  - `__readlinkat_chk` prototype/alias/inline and export (`debug/Versions`) with tests (lines 293-303).
- `*at` family maturing:
  - Broad syscall-path adoption and tests for `linkat/symlinkat/readlinkat/mkdirat/mknodat/mkfifoat` (lines 2487-2494, 2517-2529).

### Dynamic loader / dlinfo API data extensions
- `dlfcn/dlfcn.h` adds `RTLD_DI_TLS_MODID`, `RTLD_DI_TLS_DATA` and related enum updates; implementation wired in `dlinfo.c` (lines 1253-1258).
- `struct dl_phdr_info` gains `dlpi_tls_modid`, `dlpi_tls_data` and iterate-phdr population (lines 1263-1265).
- New internal dynamic-linker helper `_dl_tls_get_addr_soft` declared/exported as `GLIBC_PRIVATE` (lines 1260-1263).

### Long-double compatibility data/model
- Extensive `__LDBL_COMPAT` and nldbl redirect machinery added/adjusted:
  - New macros (`__LDBL_REDIR*`) in `misc/sys/cdefs.h` and multiple new `*-ldbl.h` headers for stdio/wchar/stdlib/syslog/printf areas (lines 2689-2710, 2729-2760).
  - `nldbl-abi.h` integration and `LONG_DOUBLE_COMPAT_VERSION` use in ldbl-opt versioning (lines 2720-2725).

## Control Flow and Behavioral Changes

### Resolver flow changes
- `getaddrinfo` call path and sorting flow were reworked:
  - Rewrite to avoid looping over `gaih` array since only one provider used at that time (lines 349-350).
  - Ensures `in6ai` initialization and error-reporting typo fix (lines 199-200, 286).
  - Added source address flag propagation into sorting path and rules 3/7 treatment (lines 362-368).
- Net effect: higher determinism and better RFC3484 behavior, but more dependency on platform address metadata and config.

### NSCD request/cache behavior
- `cache_addgr/cache_addpw` changed logic: optionally suppress cross-index inserts when propagation disabled (lines 206-208).
- `main_loop_poll` explicitly closes rejected descriptors under limits (lines 795-796).
- `nscd_helper get_mapping` switched request send path from `writev` to `send` (lines 763-764).

### Privilege/capability transition control flow
- On restart/drop-privileges paths, identity restoration now uses `setresuid/setresgid` (lines 161-164).
- With libcap detected, explicit capability preservation/install hooks are invoked (lines 213-221).

### Cancellation/syscall fallback flow (`*at`, `pselect`, `ppoll`)
- `openat` and related not-cancel APIs renamed/reworked (`__openat_nocancel`, macro wrappers) (lines 1964-1968, 1975-1981).
- `faccessat/fchmodat/...` moved toward direct syscall use when available, with compatibility checks retained (`__have_atfcts`, `__ASSUME_ATFCTS`) (lines 2517-2533).
- `pselect` flow made overrideable via `CALL_PSELECT6` and architecture-specific helper assembly added (lines 2464-2469).

### Build-system and dependency graph control flow
- Subdir/sysdir ordering and rule generation substantially refactored:
  - `gen-sorted.awk` now processes Subdirs/Depend directly, with explicit ordering semantics (`first`, `inhibit`, `elf last`) (lines 1369-1375).
  - `Makerules` now uses `$(subdirs)` for `Versions.v.i`, not `$(all-subdirs)` (lines 1383-1384).
  - Add-on handling generalized for absolute paths and contributed sysdeps directories (lines 1356-1365, 1402-1410).
- This materially changes build inclusion order and header/install rule derivation (lines 2588-2594).

## Dependencies

### Kernel / architecture dependencies
- Strong Linux-kernel feature gating patterns: `__ASSUME_*` macros (`__ASSUME_PROC_SELF_FD_SYMLINK`, `__ASSUME_SET_ROBUST_LIST`, `__ASSUME_PSELECT`, `__ASSUME_PPOLL`, `__ASSUME_ATFCTS`, `__ASSUME_TMPFS_NAME`) (lines 341-342, 830-831, 2531-2532, 2615-2617).
- Widespread per-arch header and syscall-list synchronization for new syscalls (`alpha/i386/ia64/powerpc/s390/sh/sparc/x86_64`) (e.g., lines 188-195, 393-400, 803-811).

### Library/toolchain dependencies
- Optional `libcap` integration in `nscd` build/runtime (`configure.in` check + `nscd/Makefile` link flags) (lines 213-216).
- GCC expectations and compiler behavior adjustments:
  - `regex.h` C++/restrict handling note (line 14).
  - install docs updated to prefer/require newer GCC for long-double-enabled targets (lines 2059-2061).

### Runtime/config file dependencies
- New runtime config dependency: `/etc/gai.conf` for resolver policy (line 4).
- NIS default source relocation to dedicated parsing unit (`nss-default.c`) and `/etc/default/nss` handling move (line 420-421).

### Intra-project module dependencies
- Dynamic loader internals and exposed headers become more coupled via `link.h` inclusion model change (lines 1267-1269).
- Long-double redirect headers introduce broad cross-header dependency surfaces across stdio/wchar/stdlib/misc/math (lines 2743-2760).

## Risks and Potential Regressions

### High-risk areas
- ABI and symbol-version transitions:
  - New GLIBC versioned exports (`GLIBC_2.4`, `GLIBC_2.5`) and private exports can cause compat regressions if symbol maps/header declarations drift.
- Resolver policy semantics:
  - Introducing `/etc/gai.conf` and RFC3484 rule changes may alter connection preference order unexpectedly in existing deployments.
- `nscd` privilege and propagation changes:
  - Misconfiguration or partial deployment of `auto-propagate` may produce stale or asymmetric cache behavior.
  - Capability-preservation branches can fail subtly on systems with varying libcap/SELinux setups.
- Long-double redirect machinery:
  - Extensive macro-based redirection is sensitive to include order and C/C++ differences; likely source of subtle compile or runtime symbol-mismatch failures.

### Medium-risk areas
- `*at` and syscall fallback logic:
  - Conditional syscall dispatch and error remapping (`openat`, `fxstatat`, `faccessat`) can produce edge-case behavior differences across kernels.
- Build graph refactor:
  - Changes to `subdirs/sysdirs` and pattern rule emission can break niche out-of-tree/add-on builds.
- Mass file relocation (`sysdeps/generic/*` to subsystem directories):
  - Operationally huge rename/move set raises risk for stale includes, make rules, or missing references.

### Explicit quality/safety signals in chunk
- Large wave of Coverity-driven fixes appears in this range (many CIDs noted), indicating active remediation of leaks/error paths/null checks and unwind robustness.
- Numerous new tests added around touched APIs (`getaddrinfo`, `pselect`, `*at`, `printf`, `strfmon`, clone behavior, etc.), partially offsetting regression risk.

## Unresolved Cross-Chunk References
- **Chunk-end truncation**: final line is cut mid-entry:
  - `* sysdeps/ieee754/ldbl-96/printf_fphex.c: Adjust for files movin...` (line 6642; truncated).
  - The completion of this entry and any following actions must be read from chunk `00002-of-00002`.
- The huge `2005-12-13` relocation entry is likely continued beyond this chunk boundary; full moved-file mapping completeness requires next chunk.
- Any downstream fixes referencing these moved paths (post-`2005-12-13`) may also be split across chunk boundary.

## Notable Evidence Pointers (line-numbered)
- `/etc/gai.conf` introduction and resolver table overrides: lines 3-7.
- `SETENT_BATCH_READ` additions and adoption: lines 139-147.
- NIS default parser split/new files/export: lines 418-427.
- NSCD propagation/auto-propagate behavior: lines 202-208.
- `vmsplice` export: lines 186-188.
- `tee` export: lines 391-393.
- `sync_file_range` + `splice` exports and `Versions.def` GLIBC_2.5: lines 800-818.
- `unshare` declaration/export/syscall-list: lines 2004-2007.
- `__readlinkat_chk` introduction/export/tests: lines 293-303.
- `ppoll` introduction/export/declaration: lines 2534-2539.
- `pselect` syscall indirection + i386 helper: lines 2464-2471.
- dlinfo TLS enum and dl_phdr_info data extension: lines 1253-1265.
- Build system subdir/sysdir rework: lines 1356-1414.
- Massive relocation entry start and continuity marker: lines 5092 onward; see also 6020-6642.

## Worker Contract Compliance
- Analyzed only requested byte range (`0-262144`) of `ChangeLog.16`.
- Wrote only this chunk report output file under `Docs/researches/chunks/...`.
- Did not perform full-file reconcile/merge.
