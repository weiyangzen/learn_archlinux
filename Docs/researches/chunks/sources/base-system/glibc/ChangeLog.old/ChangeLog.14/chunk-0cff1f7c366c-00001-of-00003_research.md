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
