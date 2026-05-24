# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.14

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.14`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.14/chunk-0cff1f7c366c-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.14/chunk-0cff1f7c366c-00002-of-00003_research.md` |
| 3 | 524288-641688 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.14/chunk-0cff1f7c366c-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0cff1f7c366c-00001-of-00003`

# Chunk Research Report

## Metadata
- Worker slot: `80`
- Chunk id: `chunk-0cff1f7c366c-00001-of-00003`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.14`
- Byte range analyzed: `0-262144`
- Nature of source: historical `glibc` ChangeLog entries (not implementation files themselves)

## Scope Notes
- This report is derived strictly from entries visible in this byte slice.
- Conclusions are limited to what the ChangeLog states; code-level validation requires opening referenced files (outside this task’s scope).
- The chunk starts at `2004-04-19` entries and ends mid-entry around `2003-07-16`, so the tail is truncated.

## High-Level Themes In This Chunk
- Major introduction and stabilization of POSIX message queue support in `librt` (`mq_*` family), including symbol versioning and tests.
- Significant dynamic loader (`ld.so`) hardening/refactoring work:
  - RELRO support plumbing (`PT_GNU_RELRO`, `attribute_relro`)
  - split of mutable/immutable runtime linker globals (`GL` vs `GLRO`)
  - lookup path/function consolidation and caller-validation hooks.
- Wide architecture-specific syscall ABI cleanup and consolidation for Linux 64-bit targets via `sysdeps/unix/sysv/linux/wordsize-64/*`.
- Locale-aware API refactor: moving implementations into `_l` variants and using wrapper front-ends.
- NIS/NSS and NSCD behavioral fixes around authoritative behavior, memory handling, and result-pointer semantics.
- Regex engine internal rewrites and bugfixes with many new regression tests.

## Visible APIs / Config / Data

## Public or externally visible API changes
- POSIX message queues added to `librt` with explicit symbol versioning:
  - `mq_*@@GLIBC_2.3.4` (from `rt/Versions`).
  - Headers introduced: `rt/mqueue.h`, `include/mqueue.h`, `bits/mqueue.h` variants.
- `sched_getaffinity` / `sched_setaffinity` interface changed (new second parameter) with compatibility interfaces on Linux and version updates in `sysdeps/unix/sysv/linux/Versions`.
- `strerror_r` redirection for XOPEN mode to `__xpg_strerror_r`; symbol `__xpg_strerror_r@@GLIBC_2.3.4` added.
- Resolver/IDN-facing flags and errors added in `resolv/netdb.h` and implemented in resolver paths:
  - `AI_IDN`, `AI_CANONIDN`, `AI_IDN_ALLOW_UNASSIGNED`, `AI_IDN_USE_STD3_ASCII_RULES`
  - `NI_IDN`, `NI_IDN_ALLOW_UNASSIGNED`, `NI_IDN_USE_STD3_ASCII_RULES`
  - `EAI_IDN_ENCODE`, `EAI_OVERFLOW`.
- Regex API-related macro support:
  - `REG_STARTEND` added in `posix/regex.h`.
- Additional Linux interface exposure:
  - `EPOLLONESHOT` in `sys/epoll.h`.
  - `readahead` prototype propagation into Linux `bits/fcntl.h` variants.
- Time and math interface-visible adjustments:
  - `__difftime` introduced/renamed with aliasing.
  - `HUGE_VAL*` / `NAN` macro implementations shifted toward compiler builtins.

## Symbol versioning and ABI management
- New base version introduced repeatedly in this slice: `GLIBC_2.3.4`.
- Multiple compatibility symbol arrangements across architectures, especially:
  - powerpc context/setjmp-longjmp families (`__novmx*` and VMX-enabled defaults)
  - i386 `vm86` symbol version correction.
- Explicit compatibility-section attributes introduced:
  - `attribute_compat_text_section`
  - `attribute_compat_data_section`
  - broad marking of legacy compat code paths.

## Build/configuration knobs and toolchain feature detection
- Linker feature detection and use:
  - `--as-needed` checks (`have-as-needed`)
  - `-z relro` checks (`have-z-relro`) and `relro-LDFLAGS`
  - `--enable-bind-now` support with `-z now` integration.
- `libidn` integration gate:
  - `HAVE_LIBIDN` and `libcidn` version namespace entry.
- Build system structural additions:
  - `extra-modules.mk`, `symbol-hacks.h` family.
- Removal of `glibcbug` script generation/installation from configure/build targets.

## Data structures and internal runtime state
- `struct link_map` additions: `l_text_end`, later RELRO fields (`relro_addr`, `relro_size`).
- Runtime linker global split into read-only and mutable segments:
  - creation/use of `struct rtld_global_ro` and macro `GLRO`.
- Dynamic loader bookkeeping updates:
  - add/remove counters for module lifecycle (`_dl_load_adds`, `_dl_load_subs`, later simplification).
- NSS/NIS control flags and defaults:
  - `NSS_FLAG_SERVICES_AUTHORITATIVE` and default-NSS evaluation helpers.

## Test coverage changes visible in chunk
- New tests around mqueue, timer, regex, vfork, getaddrinfo, dl module count, and others:
  - examples: `tst-mqueue1..9`, `tst-timer3`, `tst-timer4`, `bug-ga1`, `bug-ga2`, `bug-regex22`, `bug-regex23`, `tst-vfork1`, `tst-vfork2`, `tst-dlmodcount`, `tst-wcpncpy`, `testmb2`, `tst-raise`.

## Control Flow / Behavioral Changes

## Message queue path behavior
- `mq_unlink` Linux behavior changed to return `EACCES` instead of `EPERM` in a noted case.
- Test scaffolding for mqueue was repeatedly hardened (cleanup/prep refactors, robust wait handling, long-name component checks, kernel-without-mq handling).

## Dynamic loader behavior
- `_dl_map_object_from_fd` / startup sequence repeatedly updated to track text/RELRO bounds and vDSO layout details.
- Caller-origin validation introduced/refactored (`dl-caller.c`, `__check_caller`) and wired into execstack logic.
- `_dl_lookup_symbol_*` path consolidation, with wrappers around unified lookup code.
- ldconfig config parser gained `include` directive support with glob expansion and chroot-awareness switch.
- preload handling relaxed: missing `ld.so.preload` entry no longer hard-fails execution.

## Locale and conversion flow
- Non-`_l` functions increasingly converted to thin wrappers calling locale-specific `_l` implementations.
- String collation/transform/monetary/time parsing/formatting and wide-char variants were reorganized to reduce duplication and centralize locale-aware internals.

## NSS/NIS/NSCD flow
- NSS service lookup behavior made more controllable via authoritative flags.
- NSCD lookup APIs changed to return/store result-pointer information explicitly and normalize “not found” behavior to non-error return paths.
- NIS service/proto/rpc/etc memory handling consolidated to reduce fragmented allocations.

## Regex engine control flow
- Extensive internal rewrites:
  - DFA and match-context ownership reshaping
  - backreference and state-log management changes
  - node set operation rewrites for speed/correctness
  - optional subexpression handling refinements.
- Multiple bugfixes indicate historically fragile paths (allocation failure paths, bounds checks, off-by-one, translation semantics).

## Dependencies and Platform Coupling
- Heavy Linux kernel ABI coupling through:
  - `kernel-features.h` `__ASSUME_*` gates
  - syscall list reorganizations
  - architecture syscall register marshalling macro changes.
- Optional dependency on `libidn` add-on affects address resolution features.
- Significant architecture specialization in this chunk:
  - `alpha`, `powerpc` (32/64, VMX), `s390`, `sparc`, `ia64`, `x86_64`, `hppa`, `sh`, `mips`, `i386`.
- Toolchain assumptions shifted toward C89+/prototype usage and broader builtin reliance.

## Risks / Potential Regressions Inferred From Changelog
- ABI/compat risk:
  - broad symbol-version and compatibility-section edits can break legacy binary expectations if any mapping is wrong.
- Loader hardening risk:
  - GL/GLRO refactors and RELRO enforcement alter initialization/write windows; subtle ordering bugs are possible.
- Arch-specific syscall macro rewrites risk:
  - temporary-variable/register-load changes can introduce calling convention regressions on less-tested targets.
- Locale wrapper migration risk:
  - wrapper indirection and moved implementations may alter edge-case behavior if hidden prototypes/aliases mismatch.
- NSS/NIS behavior risk:
  - authoritative short-circuit semantics can change lookup fallback expectations in existing deployments.
- Regex rewrite risk:
  - large algorithmic edits can trade one class of bugs for another despite added tests.

## Unresolved Cross-Chunk References
- Tail truncation: final visible entry is cut mid-line (`2003-07-16 ...`), so impacted files and intent are incomplete in this chunk.
- Many entries are “Likewise” continuations referencing context in neighboring lines; although mostly captured here, some chains likely continue into later chunks.
- Verification gaps requiring other chunks or source file inspection:
  - final stabilized shape of `rtld_global_ro` split and all GLRO migrations
  - full completion of wordsize-64 syscall consolidation and `Implies` hierarchy impacts
  - complete set of GLIBC_2.3.4 symbol map updates across libraries.

## Practical Extraction Notes
- This chunk is predominantly integration history and migration notes rather than isolated feature drops.
- Highest-impact areas for downstream archaeology are:
  - `elf/*` and `sysdeps/generic/ldsodefs.h`
  - `rt/*` message queue introduction
  - `sysdeps/unix/sysv/linux/wordsize-64/*`
  - `posix/reg*` regex engine internals.

### Chunk 2: `chunk-0cff1f7c366c-00002-of-00003`

# Chunk Research Report

## Metadata
- Worker slot: `8`
- Chunk id: `chunk-0cff1f7c366c-00002-of-00003`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.14`
- Byte range analyzed: `262144-524288`
- Source type: historical glibc ChangeLog (entry log, not direct implementation code)

## Scope And Boundary Notes
- Analysis is strictly limited to the specified byte range.
- The chunk starts mid-entry and ends mid-entry:
  - First visible line is truncated (`tz  <drow@mvista.com>`), indicating carry-over from prior chunk.
  - Last visible line is truncated (`(CPPFLAGS-elf-init.oS, CFLAGS-elf-init.oS): N`), indicating continuation in next chunk.
- Because this is ChangeLog text, behavior and API statements below are inferred from commit notes and touched paths.

## High-Level Change Themes In This Chunk
- Linux cancellation-point and no-cancel syscall handling was heavily reworked.
- `sysdeps/unix/sysv/linux/kernel-features.h` gained many `__ASSUME_*` gates tied to kernel-version/arch capabilities.
- Dynamic loader and process startup hardening/feature detection expanded (`AT_SECURE`, vsyscall/sysinfo handling, `PT_GNU_STACK`, dl-cache variations).
- Cross-architecture syscall/header synchronization accelerated (alpha, powerpc, s390, mips, sparc, x86_64, ia64, arm, sh).
- Locale/iconv/stdio/parser performance and correctness work continued, with many new files and inlining/split refactors.
- Ongoing regex bug-fix/testing, SunRPC/XDR type corrections, and build-system hardening (tests, relocation checks, map files).

## Visible APIs, Config, And Data

## Public/externally visible API surface (from entry text)
- Header macro/interface additions or changes:
  - `elf/elf.h`: `AT_SECURE` and `PT_GNU_STACK` noted as new macros.
  - Linux `sys/epoll.h`: introduced in this slice (older 2002 entry) with `epoll_create`, `epoll_ctl`, `epoll_wait` appearing in Linux symbol/version and syscall lists.
  - `posix/bits/posix1_lim.h`: `_POSIX_NGROUPS_MAX` / `NGROUPS_MAX` definition adjustments.
  - `sysdeps/unix/sysv/linux/bits/statfs.h` (+ alpha/s390 variants): `_STATFS_F_FRSIZE`, `f_frsize` fields.
  - `time/sys/time.h`: namespace cleanup.
  - `sysdeps/generic/bits/in.h`: `IPV6_HOPOPTS`, `IPV6_DSTOPTS` and later more IPv6 constants in Linux bits headers.
- Function declaration/attribute surface changes:
  - `dlfcn/dlfcn.h`: `dlopen` marked with `__THROW` again.
  - `libio/stdio.h`: `popen`, `pclose` marked `__THROW` again.
  - `posix/unistd.h`: `ttyname`, `ttyname_r` marked `__THROW` again.
  - `io/fcntl.h`: `posix_fallocate` explicitly not marked `__THROW`.
  - resolver symbols/prototypes adjusted in `resolv/resolv.h` and `resolv/Versions` (`__p_rcode` set changes).

## Symbol/version/configuration map adjustments
- Frequent edits to `Versions` files (`elf/Versions`, `resolv/Versions`, Linux `Versions`), including new symbol sets and private/internal visibility corrections.
- Build and configure probes expanded:
  - `configure.in` checks for `.cfi_rel_offset`.
  - many Makefile `CFLAGS-*` target-specific changes (`-fexceptions`, test additions, special flags for loader objects).

## New files and removed files (visible in this range)
- Representative new files:
  - `sysdeps/generic/unwind.inc` (copied from GCC), updated `unwind-dw2.c`.
  - Linux `utimes.c`, `futimes.c`, `prof-freq.h`, various `kernel_stat.h` files.
  - `sysdeps/unix/sysv/linux/x86_64/sys/epoll.h` (earlier in range) and Linux generic `sys/epoll.h` (2002 section).
  - `sysdeps/generic/sysdep-cancel.h` and broad cancellation plumbing files.
  - `elf/check-textrel.c`, `iconvdata/gconv.map`, plus several test files.
- Representative removed files/functions:
  - `sysdeps/mach/hurd/set-init.c` removed; `times_init` removed from Hurd `times.c`.
  - many arch-specific `getpmsg/putpmsg` files removed as syscall list handling centralized.
  - multiple per-arch `atomicity.h` files removed in favor of generic/other mechanisms.

## Control Flow And Behavioral Changes

## Cancellation/no-cancel behavior
- Explicit “cancellation handling fixups” introduced:
  - no-cancel wrappers expanded (`waitpid_not_cancel`, closedir/opendir/popen/fclose/open_catalog paths switched to non-cancelable syscalls).
  - syscall list metadata updated so selected operations (e.g., `lseek`) are no longer cancellation points.
  - later (2002 section), a large wave marks network/io syscalls as cancelable via `sysdep-cancel.h` and syscall-list annotations (`C` prefix handling in `make-syscalls.sh`).
- POSIX and Linux wrappers (`pselect`, `open64`, `sigwait*`, `wait*`, socket send/recv families, pread/pwrite/readv/writev) were aligned to common cancellation handling rules.

## Kernel-feature-gated execution paths
- `kernel-features.h` expanded with many gates that alter runtime/syscall path selection:
  - `__ASSUME_FIXED_CLONE_SYSCALL`
  - `__ASSUME_TGKILL`
  - `__ASSUME_UTIMES`
  - `__ASSUME_AT_CLKTCK`
  - `__ASSUME_VSYSCALL`
  - `__ASSUME_AT_SECURE`
  - `__ASSUME_STATFS64`
  - additional `__ASSUME_*` entries in later lines for UID/GID and futex-related behavior.
- These gates drive fallback-vs-direct syscall logic and influence ABI interpretation for specific kernels/architectures.

## Loader/security/runtime behavior
- `AT_SECURE` support wired into startup:
  - parsed from auxv and used to set secure-execution flags.
- `_dl_sysdep_start` and related loader code repeatedly adjusted:
  - guard usage of `new_sysinfo`,
  - constrain setting of `GL(dl_sysinfo)` to consistent DSO conditions,
  - account for `HAVE_AUX_SECURE`.
- `PT_GNU_STACK` integration indicates executable-stack policy handling becoming explicit.

## Time/stat/syscall behavior updates
- `futimes/utimes` gained broader Linux support with NULL handling and architecture gating.
- `statfs/statfs64` conversion logic and `f_frsize` propagation adjusted; pathconf/statvfs behavior tied to updated `statfs` structure data.
- `clock_nanosleep` logic updated for clock-ID and cancellation interactions.

## Dependencies And Coupling
- Strong coupling to Linux kernel ABI evolution:
  - numerous syscall list edits and per-arch syscall assembly wrappers.
  - behavior keyed to kernel-version feature assumptions.
- Strong cross-architecture synchronization:
  - alpha/powerpc/s390/sparc/mips/x86_64/ia64/arm/sh touched in parallel, increasing consistency but also coupling.
- Toolchain/GCC dependency signals:
  - unwind sources copied/synced from GCC,
  - `.cfi_*` assembler capability checks,
  - inline/visibility macro reshaping across headers and low-level sysdep files.

## Risks And Regression Hotspots
- Cancellation semantics risk:
  - broad reclassification of cancelable vs non-cancelable operations can change thread interruption behavior and cleanup ordering.
- Kernel feature assumption risk:
  - incorrect `__ASSUME_*` thresholds can select unsupported syscalls on older kernels or bypass needed fallbacks.
- Loader/security initialization risk:
  - `AT_SECURE` and sysinfo/vsyscall initialization ordering bugs would affect process startup, security mode, or crash behavior.
- ABI/header drift risk:
  - repeated `bits/*`, `sys/*.h`, and symbol version map edits can break binary or source compatibility in edge cases.
- Architecture skew risk:
  - simultaneous assembly/syscall glue changes across many arches may leave target-specific regressions uncaught by generic tests.
- Build/test fragility risk:
  - many targeted Makefile/CFLAGS updates and newly added tests (`check-textrel`, regex tests, nanosleep tests) suggest prior instability and ongoing transition.

## Unresolved Cross-Chunk References
- Start-of-chunk unresolved context:
  - the opening truncated line and its corresponding entry details exist in `chunk-00001`.
- End-of-chunk unresolved context:
  - final `csu/Makefile` entry is truncated and continues in `chunk-00003`.
- Many entries use “Likewise”, “Fix typo”, “Backout last change”, or “original code renamed”, requiring neighboring entries for precise intent.
- Some thematic threads span all chunks and cannot be fully resolved from this slice alone:
  - full cancellation-model transition rollout,
  - final state of syscall-list cancelability annotations,
  - finalized symbol/version outcomes after reversions.

## Dominant Areas Touched In This Chunk (by observed frequency)
- `sysdeps/*` overwhelmingly dominates touched paths.
- Other high-activity areas:
  - `elf/*`, `include/*`, `posix/*`, `iconvdata/*`, `locale/*`, `nscd/*`, `resolv/*`, `sunrpc/*`, `stdio-common/*`.
- This distribution indicates low-level runtime/ABI work rather than isolated leaf-library edits.

## Compliance Notes
- No web browsing was used.
- Only the assigned chunk range was analyzed.
- Only this chunk output file was created under `Docs/researches/chunks/...`.
- No merged per-file report was produced.

### Chunk 3: `chunk-0cff1f7c366c-00003-of-00003`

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
