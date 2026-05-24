# Research: sources/base-system/glibc/include/struct___timespec64.h

Source group: `group-002331-474b29a5bb1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/include/netdb.h`
- **Purpose:** Internal netdb wrapper over `<resolv/netdb.h>` that exposes libc/private resolver, host/service/proto/netgroup APIs and NSS backend prototypes.
- **Important symbols/config:** TLS `h_errno` remapping (`__libc_h_errno`/`__h_errno`), `__set_h_errno`, many `__get*_*_r`/`__old_*` entry points, `AI_DEFAULT`, `__gai_suspend_time64` handling via `__TIMESIZE`, `DECLARE_NSS_PROTOTYPES(service)` for `compat/dns/files/hesiod`.
- **Dependencies/integration:** Couples resolver, NSS, and netgroup parsing (`_nss_netgroup_parseline`) into libc internal call paths.
- **Risks/study notes:** Large ABI surface with legacy + current variants; easy to mis-handle `h_errno`/`errnop` propagation and time64 conditional paths.

## FILE: `sources/base-system/glibc/include/netgroup.h`
- **Purpose:** Thin forward include of `<nss/netgroup.h>`.
- **Dependencies/integration:** Keeps include tree stable for internal users.
- **Risks/study notes:** No logic here; semantics live in NSS netgroup headers/impl.

## FILE: `sources/base-system/glibc/include/next-prime.h`
- **Purpose:** Declares `next_prime` utility for rounding a small integer up to the next prime.
- **Important symbols/config:** `_LIBC` rename to `__next_prime`; requires config in non-libc builds; `_GL_ATTRIBUTE_CONST`.
- **Dependencies/integration:** Used by hash/table sizing code.
- **Risks/study notes:** Behavior skips primes below 10 by contract; watch name-mangling differences libc vs gnulib contexts.

## FILE: `sources/base-system/glibc/include/nl_types.h`
- **Purpose:** Forward include of `<catgets/nl_types.h>`.
- **Risks/study notes:** No local behavior.

## FILE: `sources/base-system/glibc/include/nss.h`
- **Purpose:** Internal NSS helpers and field validation/hash declarations.
- **Important symbols/config:** `NSS_INVALID_FIELD_CHARACTERS`, `__nss_valid_field`, `__nss_valid_list_field`, `__nss_rewrite_field`, `__nss_hash`.
- **Dependencies/integration:** Shared by NSS parsers and nscd cache mapping.
- **Risks/study notes:** Sanitization contract is security-relevant; hash compatibility matters for cache file interoperability.

## FILE: `sources/base-system/glibc/include/nss_dns.h`
- **Purpose:** Internal header for NSS `dns` module function exports.
- **Important symbols/config:** `NSS_DECLARE_MODULE_FUNCTIONS(dns)`, hidden `_nss_dns_gethost*`/`getnet*` symbols, `__nss_dns_functions`.
- **Dependencies/integration:** Bridges NSS module loader and dns backend implementation.
- **Risks/study notes:** Symbol list must stay aligned with `function.def`/module dispatcher expectations.

## FILE: `sources/base-system/glibc/include/nss_files.h`
- **Purpose:** Internal infrastructure for NSS `files` backend I/O, parsing, per-file state, and module exports.
- **Important symbols/config:** `__nss_files_fopen`, `__nss_readline`, `__nss_readline_seek`, `__nss_parse_line_result`, `nss_files_per_file_data`, `enum nss_files_file`, `__nss_files_data_*`, parse function typedef + parsers, `_nss_files_init`, `__nss_fgetent_r`.
- **Dependencies/integration:** Core adapter from flat files (`/etc/*`) into NSS get*ent/get*by* flows.
- **Risks/study notes:** ERANGE/offset re-seek handling is subtle; lock-size ABI caveat (`libc` vs `nss_files`) is explicitly noted.

## FILE: `sources/base-system/glibc/include/nsswitch.h`
- **Purpose:** Forward include of `<nss/nsswitch.h>`.
- **Risks/study notes:** Dispatch policy behavior is elsewhere.

## FILE: `sources/base-system/glibc/include/obstack.h`
- **Purpose:** Internal obstack include wrapper.
- **Important symbols/config:** Hidden `_obstack_newchunk`.
- **Dependencies/integration:** Internal dynamic chunk growth for obstacks.
- **Risks/study notes:** Growth semantics and allocator hooks are implementation-sensitive.

## FILE: `sources/base-system/glibc/include/plural-exp.h`
- **Purpose:** Wraps gettext plural-expression parser header.
- **Important symbols/config:** Hidden alias of `__gettextparse`.
- **Dependencies/integration:** i18n plural rule parsing.
- **Risks/study notes:** Parser symbol exposure is internal-only.

## FILE: `sources/base-system/glibc/include/poll.h`
- **Purpose:** Internal include indirection to `sys/poll`.
- **Risks/study notes:** No local logic.

## FILE: `sources/base-system/glibc/include/printf.h`
- **Purpose:** Internal `printf` extension/dispatch interface.
- **Important symbols/config:** registered specifier tables, `__register_printf_specifier`, `union printf_arg`, callback invoke helpers, translated-number-width helper, buffer-based printf entry points, float formatting helpers.
- **Dependencies/integration:** Connects `vfprintf`/`vfwprintf` core with extension hooks and locale-sensitive formatting.
- **Risks/study notes:** ABI interactions with `_Float128`/long-double redirects and callback signatures are easy break points.

## FILE: `sources/base-system/glibc/include/printf_buffer.h`
- **Purpose:** Core buffer abstraction for printf-family output (narrow + wide) with mode-based flush dispatch.
- **Important symbols/config:** `struct __printf_buffer`, `enum __printf_buffer_mode`, failure stickiness, put/write/pad APIs, done/flush APIs, wide equivalents, mode-specific flush declarations, tuned size constants.
- **Dependencies/integration:** Central engine used by `snprintf`, file output, asprintf/dprintf, fp conversions, obstack integration.
- **Risks/study notes:** Flush-mode correctness is critical; failure mode is sticky by design; 64-bit `written` avoids per-write overflow checks but final `int` conversion can fail.

## FILE: `sources/base-system/glibc/include/pthread.h`
- **Purpose:** Internal pthread wrapper with hidden barrier and init symbols.
- **Important symbols/config:** `__pthread_barrier_init/wait`, weak `__pthread_initialize`, `__pthread_kill`, `__pthread_self`.
- **Dependencies/integration:** Internal libc/libpthread interactions and startup wiring.
- **Risks/study notes:** C++ compatibility note explains explicit prototypes vs `__typeof`.

## FILE: `sources/base-system/glibc/include/pty.h`
- **Purpose:** Internal PTY wrapper.
- **Important symbols/config:** hidden `forkpty`, `openpty`.
- **Dependencies/integration:** login/pty subsystem.
- **Risks/study notes:** No extra logic here.

## FILE: `sources/base-system/glibc/include/pwd.h`
- **Purpose:** Internal passwd/NSS interfaces.
- **Important symbols/config:** `__getpwent_r`, `__getpwuid_r`, `__getpwnam_r`, `__fgetpwent_r`, legacy `__old_*`, NSS service prototypes macro for `compat/files/hesiod`.
- **Dependencies/integration:** Bridges libc passwd APIs to NSS backends.
- **Risks/study notes:** Legacy/new symbol coexistence and buffer/error semantics must stay consistent.

## FILE: `sources/base-system/glibc/include/random-bits.h`
- **Purpose:** Inline fast pseudo-random bit source from monotonic clock.
- **Important symbols/config:** `random_bits()` uses `__clock_gettime64(CLOCK_MONOTONIC)` and xor/rotate-style mixing.
- **Dependencies/integration:** Lightweight entropy-ish helper where cryptographic strength is not required.
- **Risks/study notes:** Not cryptographically secure; entropy bias in upper bits is explicitly documented.

## FILE: `sources/base-system/glibc/include/re_comp.h`
- **Purpose:** Forward include of `<posix/re_comp.h>`.
- **Risks/study notes:** No local behavior.

## FILE: `sources/base-system/glibc/include/regex.h`
- **Purpose:** Internal regex engine/proxy declarations.
- **Important symbols/config:** `__re_*` low-level APIs, hidden `__regcomp`, `__regexec`, `__regfree`.
- **Dependencies/integration:** Internal regex implementation and POSIX wrapper path.
- **Risks/study notes:** Internal/public API split is delicate; match/search register handling is stateful.

## FILE: `sources/base-system/glibc/include/regexp.h`
- **Purpose:** Forward include of `<misc/regexp.h>`.
- **Risks/study notes:** Legacy interface location.

## FILE: `sources/base-system/glibc/include/register-atfork.h`
- **Purpose:** Internal registration/execution model for `pthread_atfork` handlers.
- **Important symbols/config:** `struct fork_handler`, unregister macro/hook, pre/post-fork runners with ordering + locking contract, `__register_atfork`.
- **Dependencies/integration:** Used by fork path and DSO lifecycle management.
- **Risks/study notes:** Handler ordering (reverse on prepare, forward on parent/child) and locking guarantees are correctness-critical.

## FILE: `sources/base-system/glibc/include/resolv.h`
- **Purpose:** Internal resolver wrapper and hidden libresolv/libc symbol plumbing.
- **Important symbols/config:** `RES_SET_H_ERRNO`, TLS `__resp`/`_res` remap, host-file helpers (`_getht*`), resolver internals (`__res_vinit`, `__res_iclose`), many hidden parser/print helpers, libc-prefixed resolver symbol aliases.
- **Dependencies/integration:** Core glue between libc, libresolv, and NSS DNS paths.
- **Risks/study notes:** Thread-local resolver state and dual-library symbol visibility are major maintenance hotspots.

## FILE: `sources/base-system/glibc/include/rounding-mode.h`
- **Purpose:** Shared libc logic for deciding round-away behavior under FP rounding modes.
- **Important symbols/config:** `round_away(...)`, uses `FE_*` plus arch-specific `<get-rounding-mode.h>`.
- **Dependencies/integration:** Numeric formatting/conversion paths.
- **Risks/study notes:** Incorrect mode mapping causes subtle numeric mis-rounding; defaults abort on unknown mode.

## FILE: `sources/base-system/glibc/include/rtld-malloc.h`
- **Purpose:** Dynamic linker malloc indirection between early minimal allocator and final libc allocator.
- **Important symbols/config:** `__rtld_{malloc,calloc,realloc,free}` function pointers, inline wrappers, init phases (`_stubs`, `_real`), completeness check.
- **Dependencies/integration:** Early rtld self-relocation and RELRO transition path.
- **Risks/study notes:** Early-boot allocator switching is fragile; comment forbids taking wrapper function addresses.

## FILE: `sources/base-system/glibc/include/sched.h`
- **Purpose:** Internal scheduler and clone/getcpu declarations.
- **Important symbols/config:** hidden `__sched_*`, Linux-specific `__clone`/`__clone2`, `__getcpu`.
- **Dependencies/integration:** Thread/process control and timing APIs.
- **Risks/study notes:** Varargs clone prototypes and platform-specific availability are high-risk ABI areas.

## FILE: `sources/base-system/glibc/include/scratch_buffer.h`
- **Purpose:** Reusable growable scratch-buffer utility with stack-first then heap fallback.
- **Important symbols/config:** `struct scratch_buffer`, init/free, grow/grow_preserve/set_array_size with hidden libc implementations and inline wrappers.
- **Dependencies/integration:** Common pattern for retry-on-ERANGE internals.
- **Risks/study notes:** On grow failure old buffer may be freed by design; callers must follow documented loop pattern.

## FILE: `sources/base-system/glibc/include/search.h`
- **Purpose:** Internal declarations for hash/tree search APIs and hidden aliases.
- **Important symbols/config:** hidden `__hcreate_r/__hsearch_r`, `__tsearch/__tfind/__tdelete/__twalk/__tdestroy`, `__twalk_r`.
- **Dependencies/integration:** Misc lookup structures and cleanup hooks.
- **Risks/study notes:** Mixed public/internal symbol names can confuse linkage if hidden attributes are missed.

## FILE: `sources/base-system/glibc/include/set-freeres.h`
- **Purpose:** Central registry header for libc “free resources” hooks used by leak-checking/tooling.
- **Important symbols/config:** large list of `__*_freemem` routines and module cleanup entry points, compatibility-gated RPC hooks, numerous freemem pointer globals.
- **Dependencies/integration:** Used by `__libc_freeres` orchestration across libc/NSS/stdio/resolver/etc.
- **Risks/study notes:** Incomplete registration yields false leak reports; symbol/version guards (`SHLIB_COMPAT`) must match build matrix.

## FILE: `sources/base-system/glibc/include/setjmp.h`
- **Purpose:** Internal nonlocal-jump interfaces and fortify redirections.
- **Important symbols/config:** `__longjmp`, `____longjmp_chk`, macro remap `longjmp/siglongjmp -> __longjmp_chk`, `__sigjmp_save`, unwind helpers, rtld hidden `__sigsetjmp`.
- **Dependencies/integration:** Exception-like control flow, signal mask save/restore.
- **Risks/study notes:** Control-flow integrity and C++/fortify interactions are sensitive.

## FILE: `sources/base-system/glibc/include/sgtty.h`
- **Purpose:** Forward include of `<misc/sgtty.h>`.
- **Risks/study notes:** Legacy compatibility wrapper.

## FILE: `sources/base-system/glibc/include/shadow.h`
- **Purpose:** Internal shadow-password and NSS interfaces.
- **Important symbols/config:** `__getspent_r`, `__getspnam_r`, parsers (`__sgetspent_r`, `__fgetspent_r`), lock/unlock (`__lckpwdf`, `__ulckpwdf`), NSS prototypes macro.
- **Dependencies/integration:** Shadow DB lookup pipeline via NSS.
- **Risks/study notes:** Privileged data path; locking correctness matters for passwd DB updates.

## FILE: `sources/base-system/glibc/include/shlib-compat.h`
- **Purpose:** Macro framework for ABI version compatibility and symbol versioning.
- **Important symbols/config:** `LIB_COMPAT`, `SHLIB_COMPAT`, `OTHER_SHLIB_COMPAT`, `versioned_symbol`, `compat_symbol`, `compat_symbol_reference`, `TEST_COMPAT`.
- **Dependencies/integration:** Core to glibc ELF symbol version management.
- **Risks/study notes:** Misuse can silently export wrong default/compat symbols; shared vs static branches differ significantly.

## FILE: `sources/base-system/glibc/include/shm-directory.h`
- **Purpose:** Shared helper for POSIX shm/sem filesystem naming.
- **Important symbols/config:** `SHMDIR` (`/dev/shm/`-based), `struct shmdir_name`, `__shm_get_name`.
- **Dependencies/integration:** POSIX shared memory and semaphore object path construction.
- **Risks/study notes:** Name length and prefix handling (`sem.`) are key validation points.

## FILE: `sources/base-system/glibc/include/signal.h`
- **Purpose:** Internal signal API declarations and hidden symbol setup.
- **Important symbols/config:** hidden set ops (`sigemptyset` etc.), `__sigaction`, `__sigprocmask`, waits (`__sigwait*`, `__sigtimedwait64`), `__sigaltstack`, rt signal allocation, TLS-safe rtld overrides.
- **Dependencies/integration:** Process/thread signal handling core.
- **Risks/study notes:** time64 conditional APIs and rtld dual definitions are subtle ABI edges.

## FILE: `sources/base-system/glibc/include/spawn.h`
- **Purpose:** Internal `posix_spawn` wrappers/hidden aliases.
- **Important symbols/config:** `__posix_spawn` plus file_actions/attr hidden variants.
- **Dependencies/integration:** Spawn implementation internals avoid PLT and keep internal linkage stable.
- **Risks/study notes:** Hidden aliases must track public signatures exactly.

## FILE: `sources/base-system/glibc/include/stab.h`
- **Purpose:** Forward include of `<misc/stab.h>`.
- **Risks/study notes:** Debug/legacy support wrapper.

## FILE: `sources/base-system/glibc/include/stackinfo.h`
- **Purpose:** Wrapper around arch `stackinfo.h` enforcing stack-direction invariants and PF->PROT translation helper.
- **Important symbols/config:** `_STACK_GROWS_{UP,DOWN}` validation, `PF_TO_PROT`, `pf_to_prot`.
- **Dependencies/integration:** Used in loader/memory mapping logic.
- **Risks/study notes:** Wrong arch definitions break stack assumptions; permission translation must match target ABI constants.

## FILE: `sources/base-system/glibc/include/stap-probe.h`
- **Purpose:** SystemTap probe macro layer with no-op fallback preserving argument evaluation.
- **Important symbols/config:** `LIBC_PROBE`, `LIBC_PROBE_ASM`, fallback `STAP_PROBE0..4`.
- **Dependencies/integration:** Optional tracing instrumentation across libc modules.
- **Risks/study notes:** Fallback semantics intentionally evaluate args to avoid bit-rot; assembler/non-assembler branches differ.

## FILE: `sources/base-system/glibc/include/stdbit.h`
- **Purpose:** Internal stdbit rotate helpers with builtin fast paths and generic fallbacks.
- **Important symbols/config:** `stdc_rotate_left/right` + typed variants, `_Generic` dispatch, inline `__rol*`/`__ror*`.
- **Dependencies/integration:** Bit-manipulation utilities for C23-ish interfaces.
- **Risks/study notes:** Word-size-dependent dispatch and signedness/shift masking are key correctness areas.

## FILE: `sources/base-system/glibc/include/stdc-predef.h`
- **Purpose:** Compiler-preincluded macro definitions for standards conformance markers.
- **Important symbols/config:** `__STDC_IEC_559__`, `__STDC_IEC_60559_*`, `__STDC_ISO_10646__`.
- **Dependencies/integration:** Consumed by user compilation before `features.h`.
- **Risks/study notes:** Must remain self-contained (no `features.h`) due to implicit include ordering.

## FILE: `sources/base-system/glibc/include/stdint.h`
- **Purpose:** Wrapper around internal stdint with Clang built-in macro conflict workaround.
- **Important symbols/config:** undefines `__INT64_C`/`__UINT64_C` before include.
- **Risks/study notes:** Toolchain-compatibility shim; no runtime behavior.

## FILE: `sources/base-system/glibc/include/stdio.h`
- **Purpose:** Large internal stdio API surface, hidden aliases, fortify/check interfaces, ldbl redirect handling, and internal diagnostics/hooks.
- **Important symbols/config:** hidden prototypes for scanf/printf families, `_chk` fortified calls, C23/C99 redirect bridging, tempname helpers, fatal/assert/message plumbing, locking wrappers, libio symbol remaps, many hidden PLT-avoidance aliases.
- **Dependencies/integration:** Central integration point for libio, format engines, fortify, locale, and rtld/libc symbol hygiene.
- **Risks/study notes:** Extremely high coupling; long-double redirect branches and macro remaps (`sscanf`, `fopen`, etc.) are regression-prone.

## FILE: `sources/base-system/glibc/include/stdio_ext.h`
- **Purpose:** Internal extension wrapper for stdio locking control.
- **Important symbols/config:** macro implementation of `__fsetlocking` manipulating `_IO_USER_LOCK`.
- **Dependencies/integration:** Exposes lock-mode control used by GNU stdio extensions.
- **Risks/study notes:** Direct `FILE` flag manipulation couples tightly to libio internals.

## FILE: `sources/base-system/glibc/include/stdlib.h`
- **Purpose:** Very broad internal stdlib declarations, hidden aliases, C23 conversions, memory/env/random/process helpers.
- **Important symbols/config:** locale conversion internals (`__strto*`/`____strto*_l_internal`), C23 redirect macros, random/drand48 internals, env/atexit/cxa hooks, arc4random internals, abort lock helpers, readonly checks, rtld allocator include.
- **Dependencies/integration:** Core substrate for parsing, RNG, environment, process lifecycle, allocation.
- **Risks/study notes:** Dense macro redirection and ABI-conditional behavior; high risk in time/locale/numeric parsing correctness.

## FILE: `sources/base-system/glibc/include/string.h`
- **Purpose:** Internal string/memory API declarations, hidden aliases, fortified variants, rtld overrides.
- **Important symbols/config:** hidden `__str*`/`__mem*` set, explicit_bzero/memset_explicit internal redirection, builtin hidden proto declarations, `_chk` fortified APIs.
- **Dependencies/integration:** Used pervasively across libc and rtld; avoids PLT and controls IFUNC exposure.
- **Risks/study notes:** Macro/builtin redirections are easy to break; IFUNC-avoidance paths are deliberate and security-relevant.

## FILE: `sources/base-system/glibc/include/strings.h`
- **Purpose:** Forward include of `<string/strings.h>`.
- **Risks/study notes:** No local logic.

## FILE: `sources/base-system/glibc/include/struct___timeb64.h`
- **Purpose:** Internal Y2038-safe `timeb` abstraction.
- **Important symbols/config:** alias to `timeb` when `__TIMESIZE==64`, otherwise defines `struct __timeb64`.
- **Dependencies/integration:** Internal compatibility layer for old interfaces.
- **Risks/study notes:** Layout compatibility matters for conversions.

## FILE: `sources/base-system/glibc/include/struct___timespec64.h`
- **Purpose:** Defines internal 64-bit timespec on 32-bit time_t platforms.
- **Important symbols/config:** `__timespec64` alias or struct with endian-dependent padding for `tv_nsec`.
- **Dependencies/integration:** Fundamental to time64 syscall wrappers.
- **Risks/study notes:** Padding/endian rules are kernel ABI-sensitive.

## FILE: `sources/base-system/glibc/include/struct___timeval64.h`
- **Purpose:** Internal 64-bit timeval representation.
- **Important symbols/config:** alias when `__TIMESIZE==64`, else struct with `__time64_t` + `__suseconds64_t`.
- **Dependencies/integration:** Intermediate format for safe conversions/time APIs.
- **Risks/study notes:** Explicitly not kernel-passed format; must convert via safe APIs.

## FILE: `sources/base-system/glibc/include/stubs-prologue.h`
- **Purpose:** Template prologue for generated `gnu/stubs.h`.
- **Important symbols/config:** guards against `_LIBC` in applications; comments indicate autogenerated stub macro expansion.
- **Dependencies/integration:** Build-time generated ABI stubs list.
- **Risks/study notes:** Not normal C source; includes assembler-comment style lines.

## FILE: `sources/base-system/glibc/include/syscall.h`
- **Purpose:** Forward include of `<misc/syscall.h>`.
- **Risks/study notes:** No local behavior.

## FILE: `sources/base-system/glibc/include/sysexits.h`
- **Purpose:** Forward include of `<misc/sysexits.h>`.
- **Risks/study notes:** No local behavior.

## FILE: `sources/base-system/glibc/include/syslog.h`
- **Purpose:** Forward include of `<misc/syslog.h>`.
- **Risks/study notes:** No local behavior.

## FILE: `sources/base-system/glibc/include/tar.h`
- **Purpose:** Forward include of `<posix/tar.h>`.
- **Risks/study notes:** No local behavior.

## FILE: `sources/base-system/glibc/include/termios.h`
- **Purpose:** Internal termios speed/attr wrappers with hidden prototypes.
- **Important symbols/config:** `__cfget*`/`__cfset*` for speed/baud, `__tcgetattr`, `__tcsetattr`, `__libc_tcdrain`.
- **Dependencies/integration:** tty configuration internals.
- **Risks/study notes:** Distinguishes speed_t vs baud_t variants; hidden alias consistency matters.

## FILE: `sources/base-system/glibc/include/tgmath.h`
- **Purpose:** tgmath wrapper with clang special-case.
- **Important symbols/config:** for `_ISOMAC && __clang__` uses `#include_next`, otherwise glibc math tgmath.
- **Dependencies/integration:** Toolchain compatibility.
- **Risks/study notes:** Compiler-dependent include path divergence.

## FILE: `sources/base-system/glibc/include/time.h`
- **Purpose:** Major internal time subsystem header: time64 aliases, conversion helpers, hidden syscall wrappers, tz internals.
- **Important symbols/config:** extensive `__TIMESIZE`-conditional aliases/functions (`__clock_gettime64`, `__nanosleep64`, timers, utime*, gettimeofday/settimeofday, gmtime/localtime/ctime variants), structs `__itimerspec64/__itimerval64/__utimbuf64`, conversion inlines, range checks, tzfile internals, `clock_from_timebase`.
- **Dependencies/integration:** Central bridge across POSIX APIs, kernel interfaces, timezone parsing, Y2038 strategy.
- **Risks/study notes:** Very high complexity; conversion/range checks and 32/64-time splits are key study focus for correctness.

## FILE: `sources/base-system/glibc/include/ttyent.h`
- **Purpose:** Internal tty entry API wrappers.
- **Important symbols/config:** hidden `__getttyent`, `__setttyent`, `__endttyent`.
- **Dependencies/integration:** tty database parsing.
- **Risks/study notes:** Mostly symbol visibility plumbing.

## FILE: `sources/base-system/glibc/include/uchar.h`
- **Purpose:** Forward include of `<wcsmbs/uchar.h>`.
- **Risks/study notes:** No local behavior.

## FILE: `sources/base-system/glibc/include/ucontext.h`
- **Purpose:** Forward include of `<stdlib/ucontext.h>`.
- **Risks/study notes:** No local behavior.

## FILE: `sources/base-system/glibc/include/ulimit.h`
- **Purpose:** Internal `ulimit` wrapper declaration.
- **Important symbols/config:** `__ulimit(int, ...)`.
- **Dependencies/integration:** resource limit legacy interface.
- **Risks/study notes:** Variadic legacy API; portability caveats likely external.

## FILE: `sources/base-system/glibc/include/unistd.h`
- **Purpose:** Large internal unistd/process/file descriptor/syscall wrapper header.
- **Important symbols/config:** hidden prototypes for core syscalls (`read/write/close/fork/exec/lseek/pread/pwrite/dup/pipe/...`), secure-mode flag `__libc_enable_secure`, fallback closefrom logic, many `__libc_*` internal entry points, rtld special includes.
- **Dependencies/integration:** Core low-level runtime and POSIX API substrate.
- **Risks/study notes:** Extremely broad and security-sensitive; aliasing between public/internal syscall wrappers must remain coherent.

## FILE: `sources/base-system/glibc/include/unistd_ext.h`
- **Purpose:** Small helper utilities for robust full-length read/write loops with fatal error reporting.
- **Important symbols/config:** inline `write_all`, `read_all`, localized `gettext` error messages, uses `error(EXIT_FAILURE, ...)`.
- **Dependencies/integration:** Utility used by specific tools (`gencat`, `memusage*`).
- **Risks/study notes:** `read_all` loop does not explicitly treat `ret==0` as EOF error; caller expectations should be checked.

## FILE: `sources/base-system/glibc/include/utime.h`
- **Purpose:** Internal utime wrapper.
- **Important symbols/config:** hidden `utime` prototype.
- **Dependencies/integration:** io time-setting path.
- **Risks/study notes:** No extra logic here.

## FILE: `sources/base-system/glibc/include/utmp.h`
- **Purpose:** Internal utmp/wtmp API declarations and hidden wrappers.
- **Important symbols/config:** `__updwtmp`, `__utmpname`, `__getut*`, `__pututline`, reentrant variants, plus hidden `login/logout/logwtmp`.
- **Dependencies/integration:** Session/accounting record management.
- **Risks/study notes:** Stateful file handling and record matching semantics are sensitive.

## FILE: `sources/base-system/glibc/include/values.h`
- **Purpose:** Obsolete compatibility constants bridging to `<limits.h>` and `<float.h>`.
- **Important symbols/config:** `*_BITS`, `MIN*/MAX*`, floating limits aliases.
- **Dependencies/integration:** Legacy source compatibility.
- **Risks/study notes:** Header explicitly obsolete; avoid for new code.

## FILE: `sources/base-system/glibc/include/verify.h`
- **Purpose:** Minimal compile-time/runtime assumption macros.
- **Important symbols/config:** `verify(R)` as `_Static_assert`, `assume(R)` via `__builtin_unreachable`.
- **Dependencies/integration:** Used for invariant checking and optimization hints.
- **Risks/study notes:** `assume` on false UB-path can mask bugs if predicate wrong.

## FILE: `sources/base-system/glibc/include/wait.h`
- **Purpose:** Forward include of `<posix/wait.h>`.
- **Risks/study notes:** No local behavior.

## FILE: `sources/base-system/glibc/include/wchar.h`
- **Purpose:** Extensive internal wide-char API header: hidden aliases, C23 numeric parsing redirects, wide I/O helpers, conversion internals.
- **Important symbols/config:** `__wcsto*` internals, `__isoc23_wcsto*` redirections, locale variants, mb/wc conversion internals (`__mbrtowc`, `__wcsrtombs`, etc.), wide printf/scanf `_chk` and ISO variants, many hidden prototypes.
- **Dependencies/integration:** Wide-char numeric parsing, locale, stdio, multibyte conversion subsystems.
- **Risks/study notes:** Similar complexity to `stdlib/string/stdio`; redirection and long-double/float128 branches need careful ABI review.

## FILE: `sources/base-system/glibc/include/wctype.h`
- **Purpose:** Internal wide-ctype wrappers and hidden symbol declarations.
- **Important symbols/config:** `__iswctype`, `__wctype`, `__towctrans`, locale variants, libc-only macro fast-path for `iswdigit`.
- **Dependencies/integration:** Character classification/transformation in locale-aware code.
- **Risks/study notes:** Macro override of `iswdigit` is intentional spec optimization; must not break locale expectations for digits.

## FILE: `sources/base-system/glibc/include/wordexp.h`
- **Purpose:** Internal wordexp wrapper.
- **Important symbols/config:** hidden `wordfree`.
- **Dependencies/integration:** shell-like expansion APIs.
- **Risks/study notes:** No extra local logic.

## FILE: `sources/base-system/glibc/include/xalloc-oversized.h`
- **Purpose:** Allocation-overflow guard macros for `n * size` computations.
- **Important symbols/config:** `__xalloc_oversized`, `xalloc_oversized` with compiler-feature branches using `__builtin_mul_overflow*`.
- **Dependencies/integration:** Defensive allocation checks across gnulib/glibc-style code.
- **Risks/study notes:** Macro arguments must be side-effect free; note about casting in `malloc (N * (size_t) S)` is important to avoid narrow-type pitfalls.

