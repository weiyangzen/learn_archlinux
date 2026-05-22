# Research Report: ChangeLog.14 (chunk-0cff1f7c366c-00003-of-00003)

## Scope and Method
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.14`
- Byte range analyzed: `524288-641688` (117,400 bytes)
- Chunk starts mid-entry (first visible text is continuation: `ew variables.`), then covers dated entries from `2002-12-11` down to `2002-10-03` and ends with `See ChangeLog.13 for earlier changes.`
- This is a ChangeLog slice, so findings are inferred from commit notes rather than direct code bodies.

## High-Level Findings
- This chunk documents intensive stabilization for the glibc 2.3.x cycle (notably around 2.3.1/2.3.2 and the 2.3 release marker).
- Most concentrated areas:
  - TLS/rtld startup and dynamic loader behavior
  - Symbol visibility/versioning and internal aliasing (`__libc_*`, `GLIBC_PRIVATE`, hidden defs/protos)
  - Linux syscall wrappers and per-arch syscall ABI harmonization
  - Regex engine correctness/memory handling
  - Header unification and ABI-sensitive `bits/*` consolidation
  - Build/configure machinery modernization
  - Resolver/iconv/i18n correctness and performance work

## Visible APIs, Config, and Data

### API and symbol surface changes mentioned
- New/updated externally relevant functions:
  - `lchmod` added (`io/Makefile`, `io/sys/stat.h`, new impl files, version entry)
  - `creat` internal split: `__libc_creat` plus weak alias handling for public `creat`
- Internal alias families expanded across subsystems:
  - `__libc_select`, `__libc_sigsuspend`, `__libc_sigwait`, `__libc_sigwaitinfo`, `__libc_sigpause`, `__libc___xpg_sigpause`, `__libc_poll`, `__libc_waitid`, `__libc_pselect`
  - `__libc_res_nquery`, `__libc_res_nsearch`, `__libc_res_nsend`, `__libc_res_nquerydomain`
  - `__libc_dlopen_mode` introduced as renamed/extended internal entry from `__libc_dlopen`
- Many notes add `libc_hidden_def`/`libc_hidden_proto` to internal symbols (`raise`, `iswalnum`, stdio/signal paths, etc.).

### Versioning and ABI governance
- Multiple edits to version scripts and version namespaces:
  - `Versions.def`, `elf/Versions`, `csu/Versions`, `resolv/Versions`, `posix/Versions`, `io/Versions`
- Repeated movement of internals into `GLIBC_PRIVATE` and compat symbol shaping for TLS-related variables (`errno`, `h_errno`, `_res`) depending on thread model (`USE___THREAD` conditions).

### Config/build data and generated-artifact changes
- Tool/config variables and checks introduced or revised:
  - `AUTOCONF`, `OBJDUMP`, `includedir`, `MIG`, binutils version checks, TLS model attribute checks (`HAVE_TLS_MODEL_ATTRIBUTE`)
- New/changed generator scripts/rules:
  - `scripts/abilist.awk`, `scripts/output-format.sed`, `scripts/versions.awk`, dynsym/symlist generation and make rule adjustments
- Header/data reorganization and additions:
  - large `bits/*.h` migrations/removals/additions (`typesizes`, `xtitypes`, `ipctypes`, `socket`, `resource`, `statfs`, `statvfs`, `time`, `utmp*`)
- Locale/timezone/catalog data updates:
  - multiple `po/*.po` updates and tzdata refresh files (`timezone/asia`, `australasia`, etc.)
- iconv tables/modules:
  - added `CP1125` and broad conversion macro changes (`ONEBYTE_BODY`, btowc fast-path infrastructure)

## Control-Flow and Behavioral Changes

### TLS / dynamic loader flow
- Repeated rewrites and fixups around `__libc_setup_tls`, `_dl_tls_setup`, and loader startup sequence (`_dl_start`, `dl_main`, `_dl_map_object_from_fd`).
- Error signaling for TLS setup changed to string-return style in `TLS_INIT_TP` callers.
- PT_TLS handling behavior tightened for dynamic loading edge cases.
- `slotinfo`/DTV list maintenance receives several correctness fixes for partial init/close and cleanup behavior.

### Locking and lifecycle behavior
- rtld locking shifted from generic lock macros to loader-specific `__rtld_lock_*` macros in many elf files.
- `closedir` behavior changed to avoid destroying mutexes while still in use.
- syslog cleanup flow refactored via new `log_cleanup` path.

### Regex engine execution paths
- Significant control-path updates in `regexec`/`regcomp`/`regex_internal`:
  - new helper functions and structs for backreference/subexpression handling
  - retry/pruning logic adjustments
  - memory-failure and cleanup path hardening
  - bug tests added (`bug-regex13`, `bug-regex14`)

### Resolver/NSS behavior
- Resolver internals reworked to use `__libc_res_*` wrappers and adaptive answer buffer sizing/reallocation.
- DNS helper functions adjusted for alias parsing correctness and overflow checks.

### stdio/libio behavior
- Seek/tell internals refactored to unlocked helpers (`_IO_seekoff_unlocked`, `_IO_seekpos_unlocked`) with explicit overflow checks in tell/getpos paths.

## Dependency and Coupling Signals

### Internal dependency shifts
- Stronger dependence between:
  - loader + TLS internals (`elf/*` and `sysdeps/generic/*tls*`)
  - symbol-visibility infrastructure (`include/libc-symbols.h`, version scripts)
  - resolver call graph (`res_query`, `res_send`, `nss_dns` users)
- Introduction of `libc_freeres_fn` / `libc_freeres_ptr` sections centralizes deferred cleanup and couples many modules to freeres section mechanics.

### Cross-arch dependency footprint
- Extensive synchronized edits across i386, x86_64, alpha, sparc, s390, powerpc, ia64, mips, hppa, arm, sh, etc.
- Header deduplication removes per-arch copies in favor of shared definitions, increasing consistency but raising blast radius for mistakes.

### Build-tool dependencies
- Autoconf/binutils compatibility handling is explicit; generator behavior depends on sed/awk/sort/objdump expectations.

## Risks and Regression Hotspots
- ABI/layout risk:
  - `bits/*` unifications and field-type changes (`msghdr`, utmp/resource/stat types) can impact binary compatibility and structure layout assumptions.
- Startup critical-path risk:
  - TLS/rtld changes affect early process initialization and `dlopen` behavior.
- Symbol visibility risk:
  - movement between exported/private/internal aliases can break nonstandard linkage expectations.
- Architecture-specific syscall risk:
  - inline syscall macro rewrites and error-handler changes may regress on specific ABIs.
- Regex semantic/performance risk:
  - deep matcher rewrites may alter edge-case behavior while fixing prior bugs.

## Unresolved or Cross-Chunk References
- Start-of-chunk truncation:
  - The first entry is incomplete; root context is in previous chunk (`chunk-...00002-of-00003`).
- “Undo/Revert/Likewise” references:
  - Many entries depend on earlier same-file context outside this slice (often immediately prior entries not fully visible due to truncation or earlier date blocks).
- Prior-file handoff:
  - End marker explicitly points to `ChangeLog.13` for earlier history.

## Chronology Notes (Within This Chunk)
- Latest fully visible date in this chunk: `2002-12-11`.
- Earliest visible date in this chunk: `2002-10-03`.
- Terminal project milestone in slice: `glibc 2.3 released.`

## Deliverable Compliance
- No web browsing used.
- Only the specified byte range was analyzed.
- Only this chunk report file was modified.
- No merged per-file report was created.
