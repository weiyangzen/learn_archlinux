# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.6

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.6`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.6/chunk-4121e9f46a11-00001-of-00002_research.md` |
| 2 | 262144-391343 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.6/chunk-4121e9f46a11-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4121e9f46a11-00001-of-00002`

# Chunk Research Report

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.6`
- Chunk: `chunk-4121e9f46a11-00001-of-00002`
- Byte range analyzed: `0-262144`
- Approx visible size in this chunk: 7,109 lines
- Chronological coverage visible in this chunk: from `Thu Sep 5 1996` entries up to `Sun Jan 26 1997` entries (reverse chronological order as typical for changelogs)
- Boundary condition: chunk ends mid-entry at line content beginning `* sysdeps/mach/hurd/profil.c (profile_tick): ...`, so some final change details are incomplete and continue in next chunk.

## What This Chunk Is
- This is historical maintenance metadata (a changelog), not executable source.
- It records per-date modifications across many glibc subsystems.
- Practical value for repository research:
  - Reveals introduction/removal/renaming of files.
  - Captures API/ABI and behavior changes (including standards compliance and security hardening decisions).
  - Captures build-system controls and platform support evolution.

## High-Signal Surface Area in This Chunk
- Dominant path root touched: `sysdeps/` (architecture/OS-specific behavior)
- Other heavily touched roots:
  - `libio/`, `stdio-common/`, `time/`, `elf/`, `nss/`, `resolv/`, `posix/`, `stdlib/`, `inet/`, `manual/`
- Frequent themes:
  - POSIX/XPG conformance updates
  - Thread-safety and reentrant behavior (`_LIBC_REENTRANT`, `_IO_MTSAFE_IO`, `errno`/`h_errno` indirection)
  - Dynamic linker/loader behavior and security in setuid contexts
  - Linux syscall table and per-arch syscall wiring
  - Timezone/tzcode data synchronization and `tzname` semantics
  - Build/install variable normalization and distribution packaging maintenance

## Visible APIs, Config Knobs, and Data Contracts

### Runtime/Public API Signals
- Reentrant declarations and visibility widened:
  - `readdir_r`, `ttyname_r`, `strtok_r`, various `*_r` declarations in headers under POSIX feature gates.
- Option parsing semantics:
  - `getopt` behavior corrected to return `-1` (not `EOF`) when exhausted.
  - POSIX `-W` handling added in `posix/getopt.c`.
- Network/name service and resolver APIs:
  - `getaddrinfo` implementation introduced (`resolv/netdb.h` and related sources).
  - `h_errno` handling hardened/centralized via aliases and setter macros.
- stdio/libio behavior:
  - flocking and unlocking plumbing (`flockfile`/`funlockfile` and internal variants).
  - `vfprintf`/fileops changes to set `errno=EBADF` in invalid stream mode cases for POSIX expectations.
- time APIs/behavior:
  - `strftime` substantial compatibility work (E/O modifiers, `%z`, edge-time handling).
  - `tzset`/`tzname` conformance and consistency updates.

### Loader/ELF and Execution Behavior
- `ldd` gains relocation-test related options (`-d`, `-r`) and improved error behavior.
- rtld argument handling expanded (`--data-relocs`, `--function-relocs`).
- New internal error interception path in loader:
  - `_dl_receive_error`, `_dl_signal_error`, `_dl_sysdep_error`, associated function pointer type.
- Trusted-directory handling and LD environment interpretation tightened for setuid contexts.

### Build/Configure/Install Controls
- New or adjusted configure/build variables seen in this chunk:
  - `has_ldconfig`, `rootsbindir`, `libc_cv_rootsbindir`
  - `install_root` plus `inst_*` prefixed install dir variables
  - `GETOPT_INTERFACE_VERSION` bumped to `2`
  - feature probes like `.previous` / `.popsection` support
- Build/distribution changes include:
  - malloc implementation consolidation (`new-malloc` moved/merged into `malloc` path)
  - `--enable-new-malloc` removal
  - multiple `Dist` file updates (what headers/files ship)
  - shared object link/install dependency and naming rules in `Makerules`/`Makeconfig`/`elf/Makefile`

### Data Assets and Tables
- Timezone data updates from ADO packages (`tzcode`/`tzdata` updates) and table files (`zone.tab`, region files).
- Locale/PO catalog updates and domain naming normalization (`libc` domain changes).
- RPC/NSS/database generation updates (e.g., passwd db behavior and duplicate UID handling).

## Control Flow and Behavioral Evolution (Inferred from Changelog Entries)
- Since the file is a changelog, control flow is not directly executable here; however, change narratives expose behavior pathways:
  - Dynamic loader flow:
    - object lookup path modified to incorporate trusted-dir filtering in setuid mode.
    - trace mode and relocation checking branches expanded.
    - error-reporting path gained callback interception.
  - stdio/libio flow:
    - lock/unlock management routes refactored toward internal cleanup macros and reentrant-safe wrappers.
    - error propagation (`errno`) behavior made more standards-aligned in read/write path checks.
  - time subsystem flow:
    - timezone initialization and transition lookup logic altered to ensure correct `tzname` setup and POSIX behavior.
  - syscall dispatch/integration flow:
    - several `syscalls.list` adjustments indicate changed syscall symbol mapping, aliases, and architecture-specific entry choices.

## Dependency Mapping (from references in this chunk)
- Kernel interface dependency pressure:
  - Many entries update Linux header-derived definitions (`net`, `procfs`, termios/kernel structs, ioctls, wait/sched flags).
- Toolchain dependency pressure:
  - Assembly directives capability probing (`.previous`, `.popsection`).
  - GCC behavior workarounds and warning suppressions.
- Thread library dependency pressure:
  - `_IO_MTSAFE_IO` and reentrant paths imply pthread/cancellation/locking dependencies.
- External data dependency:
  - timezone upstream data imports (ADO tzcode/tzdata).
- Packaging/deployment dependency:
  - `ldconfig` presence checks and root sbin install destination logic.

## Risk Notes Captured by This Chunk
- Security-sensitive loader behavior:
  - Multiple changes around setuid + `LD_LIBRARY_PATH`/`LD_PRELOAD` indicate historical vulnerability risk area.
  - `tzfile` reading restrictions in setuid programs noted explicitly.
- ABI/API compatibility risk:
  - Repeated interface/prototype adjustments to match POSIX/XPG may alter expected call signatures/visibility.
- Cross-architecture divergence risk:
  - Frequent arch-specific syscall and asm updates (`i386`, `m68k`, `alpha`, `sparc`) suggest behavior skew if not consistently mirrored.
- Build reproducibility risk:
  - Ongoing Makefile/Dist/install-variable churn indicates susceptibility to packaging/install-path regressions.
- Error-handling consistency risk:
  - Many `errno`/`h_errno` setter and alias changes imply prior inconsistency; downstream code assumptions may break.

## Notable Introductions/Removals/Renames Seen
- Introduction examples:
  - Linux/Sparc support file set under `sysdeps/unix/sysv/linux/sparc/`
  - `sysdeps/generic/errno-loc.c`
  - multiple Linux-specific headers (`errnos.h`, `schedbits.h`, `waitflags.h`, etc.)
- Removal/consolidation examples:
  - old split malloc implementation paths collapsed; `new-malloc` moved to `malloc`
  - many obsolete/stub/math/sysdeps files removed in cleanup passes
- Renames/moves examples:
  - `kernel_termios.h` relocation into `sys/` path
  - assorted math/sysdeps source renames (e.g., `sqrt.c`/`copysign` naming alignment)

## Unresolved Cross-Chunk References
- Hard boundary truncation at end of this chunk leaves at least one entry incomplete:
  - `Thu Sep 5 13:18:25 1996 Thomas Bushnell...` entry ends mid-bullet (`sysdeps/mach/hurd/profil.c ...`).
  - Full intent and any subsequent bullets for this date continue in `chunk-4121e9f46a11-00002-of-00002`.
- Additional unresolved context that likely continues in next chunk:
  - Final details of Hurd profiling/proc argument location updates initiated in the last visible lines.

## Research Constraints Compliance
- No web browsing used.
- Analysis restricted to specified byte range only.
- Output written only to chunk report path under `Docs/researches/chunks/...`.
- No merged per-file report produced.

### Chunk 2: `chunk-4121e9f46a11-00002-of-00002`

# Chunk Research Report

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.6`
- Chunk: `chunk-4121e9f46a11-00002-of-00002`
- Byte range analyzed: `262144-391343`
- Approx visible size in this chunk: 3,440 lines
- Chronological coverage visible in this chunk: `Thu Jun 6 1996` through `Thu Sep 5 1996` (reverse chronological changelog ordering)
- Boundary conditions:
  - Chunk starts mid-entry (first line fragment: `le_tick.`), so earliest visible bullet is incomplete.
  - Chunk reaches file tail and ends with `See ChangeLog.5 for earlier changes.`

## What This Chunk Contains
- Historical change metadata for glibc 1.92/1.93-era development (not executable code).
- Dense change activity across:
  - Dynamic loader (`elf/*`)
  - Name Service Switch (`nss/*`) and resolver/sunrpc integration
  - Locale and multibyte/wide-char conversion (`locale/*`, `wcsmbs/*`)
  - Login/utmp/shadow/pwd/grp subsystems
  - Linux/Alpha and other architecture sysdeps
  - Build/configure/makerules plumbing

## Visible APIs, Config, and Data Contracts

### Public/API Surface Changes (visible in this chunk)
- Added/expanded libc/string APIs:
  - `strndup` introduced (`string/strndup.c`, `string/string.h`), plus GNU macro `strndupa`.
  - `getsubopt` introduced (`stdlib/getsubopt.c`, `stdlib/stdlib.h`).
  - `qecvt`/`qfcvt`/`qgcvt` family prototypes and long-double variants added (`misc/qefgcvt*.c`, `stdlib/stdlib.h`).
- Added select/socket-related interfaces:
  - New wrapper headers `sys/select.h`, `sys/socket.h`.
  - `pselect` support added (generic implementation via `select`).
  - `isfdtype` added (generic declaration + stub implementation path).
- Added network/Ethernet lookup interfaces:
  - `ether_*` conversion/lookup function set and `netinet/ether.h`.
- Added/shaped NSS-facing interfaces:
  - New user/service-developer header `nss/nss.h` + wrapper `nss.h`.
  - NSS reentrant interface machinery expanded (`getXXent_r`, `getXXbyYY_r`, `_nss_*` naming cleanups).
- Added utmp/shadow-related surface:
  - New `shadow.h` wrapper and shadow parsing/get functions (`fgetspent*`, `getspent*`, `getspnam*`, `putspent`).
  - `utmp.h` namespace-clean reentrant aliases (`__getut*`, `__setut*`, `__putut*`) and weak aliases.

### Dynamic Loader / Execution Interface Changes
- `rtld` behavioral controls:
  - `LD_TRACE_LOADED_OBJECTS` path implemented/refined in `elf/rtld.c`.
  - `--verify` option added for direct `rtld` invocation, used by `ldd.sh` for safer behavior.
  - `/etc/ld.so.preload` handling added with secure-context sensitivity.
- Security state plumbing:
  - `__libc_enable_secure` introduced and wired through loader/sysdep code, replacing `_dl_secure` usage.
- Preload/dependency graph interface evolution:
  - `_dl_map_object_deps` gains explicit preload vector arguments and ordering semantics.

### Build/Configure Knobs and Packaging/Link Rules
- Configure/build additions and behavior changes:
  - `BUILD_CC` support for cross-build scenarios (`host != build`).
  - Add-on/sysdeps hierarchy detection and integration in `configure.in`/`Makeconfig`/`Makerules`.
  - Linux header/version requirement macros centralized in `sysdeps/unix/sysv/linux/configure.in` (e.g., `LIBC_LINUX_VERSION`, `libc_cv_linuxVER`).
  - `AUTOLOCK` variable and `autolock.sh` introduced to serialize archive (`ar`) operations.
- Shared-library/link graph changes:
  - `extra_solibs` target and extra-lib behavior updates.
  - `rtld-installed-name` and `built-program-cmd` adjustments.
  - Library version/control updates for `libnss_*`, `libresolv`, `libdb`, `libcrypt` over time.

### Data/Format Contract Updates
- NSS database/data contracts:
  - `nss/databases.def` introduced (canonical database names).
  - `nss_db` backend introduced (`db-XXX.c`, `makedb` tool), with key-shape and parser contract changes in `files-parse.c`/`files-XXX.c`.
- Locale contracts:
  - Locale source keyword shift `CHARMAP` -> `CHARCONV` in locale program parsing.
  - Collation symbols/classes emission and loader globals expanded.
  - Added `_NL_CTYPE_CODESET_NAME` field and related locale binary magic updates.
- Timezone assets:
  - `time/europe` and `time/northamerica` updated from ADO 96i.

## Control-Flow and Behavioral Evolution (inferred from change entries)
- Loader control flow was significantly hardened and refactored:
  - Branching behavior for tracing (`LD_TRACE_LOADED_OBJECTS`) versus normal execution paths.
  - Verification flow (`--verify`) added and consumed by `ldd` script to avoid unsafe direct execution.
  - Secure-mode checks centralized through `__libc_enable_secure`, impacting preload/cache/path decisions.
  - Relocation helpers moved toward compile-time macro strategy (`RESOLVE`, `RTLD_BOOTSTRAP`) instead of runtime pointer tests.
- NSS lookup and parse flow was redesigned:
  - `nss_lookup_function` rewritten around `__tsearch` insertion/lookup pattern.
  - Service-list parsing extracted (`nss_parse_service_list`), default-config fallback logic added.
  - Files backend parser contract (`LINE_PARSER`, `ENTDATA_DECL`, EOL handling, ERANGE behavior) repeatedly tightened.
- Login/utmp flow received correctness fixes:
  - Better ESRCH handling and state invalidation semantics in `getut*`/`pututline_r`.
  - `logwtmp` behavior adjusted to append semantics and dead-process handling.
- Wide-char/multibyte conversion flow moved from stubs to real UTF-8<->UCS4 conversions:
  - `mbrtowc`/`mbsrtowcs`/`wcrtomb`/`wcsrtombs` replaced with concrete conversion logic.
  - `mbstate_t` redefined from dummy to structural state model.

## Dependency Mapping
- Internal subsystem dependencies highlighted:
  - NSS now strongly coupled with `libresolv` and optionally `libdb` (`nss_db` backend).
  - Resolver and inet call paths re-routed through NSS modules.
  - Loader depends on sysdep security state provider (`dl-sysdep.c` + `enbl-secure.c`).
- Toolchain/build dependencies:
  - GCC/assembler behavior workarounds (weak alias directives, warning-driven casts, prototype conformance).
  - Build-time helper script dependency via `autolock.sh`.
- OS/arch dependencies:
  - Heavy Linux/Alpha-specific syscall/ABI/assembly updates (`PSEUDO_END`, syscall naming, ECOFF/ELF handling).
  - Arch loader backends touched for i386/m68k/mips/alpha/sparc.

## Risks and Regression Hotspots
- Dynamic loader security risk surface:
  - Multiple edits around preload, trace, verify, and secure-mode variables indicate high sensitivity to privilege boundaries and startup behavior.
- NSS behavior regression risk:
  - Rapid parser contract churn and default-service fallback logic changes can alter lookup ordering/semantics unexpectedly.
  - Transition from legacy resolver paths to NSS introduces integration risk with `libnss_*` module resolution and symbol naming.
- ABI/API consistency risk:
  - Repeated namespace-cleaning (`__name` + weak alias) and prototype conversions may break consumers relying on previous declarations.
- Arch-specific correctness risk:
  - Frequent Alpha/i386/m68k loader and syscall macro changes suggest elevated risk of architecture-only breakage.
- Build/distribution risk:
  - Library extraction/reintegration cycles (`crypt`, `libdb`, `libresolv` placement and versioning) can destabilize packaging/link order.

## Notable Introductions/Removals/Renames in This Chunk
- Introductions:
  - NSS core and modules (`nsswitch.*`, `files-*`, `dns-*`, `rpc/pwd/grp/ethers lookup` paths)
  - `db/makedb.c` and `nss_db` backend scaffolding
  - `strndup`, `getsubopt`, `pselect`, `isfdtype`, `ether_*`, `shadow/*` functions
  - `sys/select.h` and `sys/socket.h` wrappers
- Removals:
  - Legacy resolver files superseded by NSS (`resolv/getnet*`, `sethostent.c`)
  - Legacy pwd/grp open/read helpers (`grpopen/grpread/pwdopen/pwdread`)
  - Several obsolete arch/sysdep files (e.g., `elf/linux-compat.c`, `sysdeps/unix/sysv/linux/sys/socket.h` old path)
- Renames/refactors:
  - `host-lookup.c` -> `hosts-lookup.c`
  - `getnetbypt*` -> `getnetbyad*`
  - widespread `__`-prefixed symbol introduction with weak aliases

## Unresolved Cross-Chunk References
- Start-of-chunk truncation:
  - Leading fragment (`le_tick.` and `(__profile_frequency): New function.`) is continuation from chunk `00001`; full context is not reconstructible from this chunk alone.
- Intra-log backward references requiring earlier context:
  - Several entries explicitly mention undo/fix of prior dated changes (e.g., “Undo change of Wed Aug 21...”, “Fix typo in last change”), where precise before/after semantics may require adjacent entries from chunk `00001`.
- External historical boundary:
  - File ends with `See ChangeLog.5 for earlier changes`, indicating unresolved prior-history context outside `ChangeLog.6`.

## Research Constraints Compliance
- No web browsing used.
- Analysis restricted to requested byte range (`262144-391343`) of the specified source file.
- Output written only to:
  - `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.6/chunk-4121e9f46a11-00002-of-00002_research.md`
- No merged per-file report produced.
