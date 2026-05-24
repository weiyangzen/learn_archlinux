# Research: sources/base-system/glibc/conform/data/stdnoreturn.h-data

Source group: `group-002263-78999c2e62b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/conform/data/aio.h-data`
- **Purpose:** Conformance spec for `<aio.h>` async I/O surface outside strict ISO/XPG4 profiles.
- **Key symbols/config:** `struct aiocb` field checks, `AIO_*`/`LIO_*` constants, `aio_*` and `lio_listio` prototypes; gated by feature macros.
- **Dependencies/integration:** Explicitly allows self-containment via `fcntl.h`, `signal.h`, `sys/types.h`, `time.h`; used by conform tests to validate header namespace and signatures.
- **Risks/study notes:** Prototype/type exactness is critical (`aio_suspend` array qualifiers, `ssize_t` return); profile gating is easy to regress.

### `sources/base-system/glibc/conform/data/assert.h-data`
- **Purpose:** Minimal conformance checks for `<assert.h>`.
- **Key symbols/config:** Requires `assert`; `static_assert` only for ISO11/ISO23.
- **Dependencies/integration:** Pure macro contract, no function/type checks except permissive `*_t` in non-ISO modes.
- **Risks/study notes:** Distinguish C keyword `_Static_assert` vs macro exposure policy across standard modes.

### `sources/base-system/glibc/conform/data/complex.h-data`
- **Purpose:** Comprehensive `<complex.h>` API/namespace contract.
- **Key symbols/config:** Complex macros (`complex`, `I`, optional imaginary macros), full `c*`/`c*f`/`c*l` families, ISO11 `CMPLX*` macro-functions, and allowed GNU extensions (`cerf*`, `clgamma*`, etc.).
- **Dependencies/integration:** Acts as a high-volume signature oracle for math complex layer under many profile gates.
- **Risks/study notes:** Easy to break via wrong return types (`long double` vs `long double complex`) or missing optional/extension names.

### `sources/base-system/glibc/conform/data/cpio.h-data`
- **Purpose:** Validates `<cpio.h>` archive mode/type bit macros and magic string.
- **Key symbols/config:** `C_*` octal constants and `MAGIC == "070707"`.
- **Dependencies/integration:** Mostly constant-value conformance for legacy archive format.
- **Risks/study notes:** Octal exactness matters; symbolic compatibility with file mode semantics is expected.

### `sources/base-system/glibc/conform/data/ctype.h-data`
- **Purpose:** Conformance for character classification/transformation APIs.
- **Key symbols/config:** Core `is*`/`to*`, optional legacy (`isascii`, `_tolower`), locale-suffixed `_l` variants under POSIX/XOPEN2K8 gates.
- **Dependencies/integration:** Verifies both base and locale-aware interfaces plus namespace allowlists.
- **Risks/study notes:** Ambiguity between macro/function forms and profile-dependent availability is a frequent portability trap.

### `sources/base-system/glibc/conform/data/dirent.h-data`
- **Purpose:** Contract for directory iteration APIs and `struct dirent` shape.
- **Key symbols/config:** `DIR`, `struct dirent` (`d_name`, optional `d_ino`), `opendir/readdir/readdir_r`, XOPEN extras (`scandir`, `alphasort`, `fdopendir`).
- **Dependencies/integration:** Bridges filesystem traversal APIs with profile-specific symbol sets.
- **Risks/study notes:** `readdir_r` is legacy/deprecated in practice, but still part of conformance matrix here.

### `sources/base-system/glibc/conform/data/dlfcn.h-data`
- **Purpose:** Dynamic loader interface conformance.
- **Key symbols/config:** `RTLD_*` macros and `dlopen/dlsym/dlclose/dlerror`.
- **Dependencies/integration:** Ensures runtime linking entry points are visible in non-ISO/POSIX/XPG4 modes.
- **Risks/study notes:** Namespace leakage and flag macro completeness are key failure points.

### `sources/base-system/glibc/conform/data/errno.h-data`
- **Purpose:** Validates errno macro availability/ranges by standard profile.
- **Key symbols/config:** Requires positive integer `E*` constants, allows `errno` variable, includes extensive POSIX/non-POSIX split and POSIX2008 additions (`ENOTRECOVERABLE`, `EOWNERDEAD`).
- **Dependencies/integration:** Central error namespace contract shared across libc subsystems.
- **Risks/study notes:** Platform/profile gating is dense; missing or wrongly exposed legacy codes is common regression area.

### `sources/base-system/glibc/conform/data/fcntl.h-data`
- **Purpose:** Conformance for file control/open flags, locking structs, and related APIs.
- **Key symbols/config:** `F_*`, `O_*`, `S_*`, `SEEK_*`, `struct flock` fields; includes `xfail` notes for known ABI bugs (e.g., Bug 23081, 18228).
- **Dependencies/integration:** Core bridge between file descriptors, locking, and open/openat semantics.
- **Risks/study notes:** Value/type ABI details are brittle; duplicated `openat` declaration and expected-failure markers indicate historical compatibility issues.

### `sources/base-system/glibc/conform/data/fenv.h-data`
- **Purpose:** Floating-point environment API conformance.
- **Key symbols/config:** `fenv_t`, `fexcept_t`, `FE_*` constants (many optional), `FE_DFL_ENV`, and `fe*` function family.
- **Dependencies/integration:** Connects math exception/rounding control with runtime FP state.
- **Risks/study notes:** Optional constants reflect hardware variance; tests must tolerate partial feature sets.

### `sources/base-system/glibc/conform/data/float.h-data`
- **Purpose:** Numeric limits and FP model macro conformance.
- **Key symbols/config:** `FLT_*`, `DBL_*`, `LDBL_*`, ISO11 subnormal/decimal-dig macros, and conditional `DECIMAL_DIG`/`FLT_EVAL_METHOD`.
- **Dependencies/integration:** Fundamental compile-time numeric contract consumed widely by headers and applications.
- **Risks/study notes:** Uses inequality-based checks to stay portable; exact values vary by architecture/libc ABI.

### `sources/base-system/glibc/conform/data/fmtmsg.h-data`
- **Purpose:** Legacy `<fmtmsg.h>` message classification interface conformance.
- **Key symbols/config:** `MM_*` classification/severity/action macros/constants and `fmtmsg()` prototype.
- **Dependencies/integration:** Niche XSI/legacy diagnostic path.
- **Risks/study notes:** Dual macro+constant checks require both namespace forms; low-usage area prone to bitrot.

### `sources/base-system/glibc/conform/data/fnmatch.h-data`
- **Purpose:** Pattern-matching API contract for `<fnmatch.h>`.
- **Key symbols/config:** `FNM_*` flags (including conditional `FNM_NOSYS`) and `fnmatch()` prototype.
- **Dependencies/integration:** Used by globbing/path-matching stack.
- **Risks/study notes:** Flag exposure differs by POSIX level; avoid overexposing legacy constants.

### `sources/base-system/glibc/conform/data/ftw.h-data`
- **Purpose:** File tree walk interface checks (`ftw`/`nftw`).
- **Key symbols/config:** `FTW_*` visit/type flags, optional `struct FTW` fields, profile-gated callbacks and functions.
- **Dependencies/integration:** Integrates with `sys/stat.h` for traversal metadata.
- **Risks/study notes:** Callback signature correctness and XPG4 gating are key.

### `sources/base-system/glibc/conform/data/glob.h-data`
- **Purpose:** Globbing result structure and APIs conformance.
- **Key symbols/config:** `glob_t` fields (`gl_pathc`, `gl_pathv`, `gl_offs`), `GLOB_*` flags/status codes, `glob/globfree`.
- **Dependencies/integration:** Depends on `size_t` aliasing behavior under POSIX preprocessor paths.
- **Risks/study notes:** Subtle typedef remapping (`#define size_t __size_t`) indicates parser/header-order sensitivity.

### `sources/base-system/glibc/conform/data/grp.h-data`
- **Purpose:** Group database API conformance.
- **Key symbols/config:** `struct group` fields, `getgr*` plus reentrant variants, optional enumeration (`getgrent` etc.).
- **Dependencies/integration:** NSS/account database integration with profile-gated type declarations.
- **Risks/study notes:** POSIX compatibility relies on correct hidden typedef remaps and reentrant prototype correctness.

### `sources/base-system/glibc/conform/data/iconv.h-data`
- **Purpose:** Character set conversion API contract.
- **Key symbols/config:** `iconv_t`, `iconv_open/iconv/iconv_close` signatures.
- **Dependencies/integration:** Links locale/encoding conversion layer with `size_t` handling in newer profiles.
- **Risks/study notes:** Pointer-to-pointer argument types in `iconv` are frequent source of signature mismatch bugs.

### `sources/base-system/glibc/conform/data/inttypes.h-data`
- **Purpose:** Integer formatting/scanning and max-int utility conformance.
- **Key symbols/config:** Includes `stdint` expectations, `imaxdiv_t`, conversion functions (`strtoimax`, `wcstoimax`), large `PRI*`/`SCN*` macro matrix.
- **Dependencies/integration:** Tight coupling to exact integer typedef model from `<stdint.h>`.
- **Risks/study notes:** Macro completeness and naming correctness are critical; this file is a broad namespace audit.

### `sources/base-system/glibc/conform/data/iso646.h-data`
- **Purpose:** Alternative operator token macro checks.
- **Key symbols/config:** `and`, `or`, `not`, `xor`, etc.
- **Dependencies/integration:** Pure preprocessing/token compatibility surface.
- **Risks/study notes:** Must avoid unintended exposure under strict profiles.

### `sources/base-system/glibc/conform/data/langinfo.h-data`
- **Purpose:** Locale information item constants and APIs conformance.
- **Key symbols/config:** Many `nl_langinfo` item constants (`DAY_*`, `MON_*`, `CODESET`, etc.), `nl_item`, `nl_langinfo[_l]`.
- **Dependencies/integration:** Works with locale and optional `nl_types.h`.
- **Risks/study notes:** Constant set is large and profile-gated; missing one token can break tests.

### `sources/base-system/glibc/conform/data/libgen.h-data`
- **Purpose:** Legacy path manipulation API checks.
- **Key symbols/config:** `basename` and `dirname` prototypes.
- **Dependencies/integration:** Small, standalone extension header.
- **Risks/study notes:** Mutation semantics of input buffers are external behavior concerns not covered here.

### `sources/base-system/glibc/conform/data/limits.h-data`
- **Purpose:** Extensive integer/system limit macro conformance across C/POSIX/XOPEN.
- **Key symbols/config:** Core type bounds (`CHAR_BIT`, `INT_MAX`, etc.), `_POSIX_*` mandated constants, optional feature limits, many profile-gated allowances.
- **Dependencies/integration:** Central compile-time system capability contract, intersects with `unistd.h` and runtime `sysconf/pathconf`.
- **Risks/study notes:** Very high complexity; exact constants and conditional branches are regression-prone, especially historical value changes noted inline.

### `sources/base-system/glibc/conform/data/locale.h-data`
- **Purpose:** Locale category/state API and `struct lconv` layout checks.
- **Key symbols/config:** `LC_*` constants and masks, `locale_t` APIs (`newlocale`, `uselocale`), `localeconv/setlocale`.
- **Dependencies/integration:** Core locale substrate consumed by string/time/wctype localized variants.
- **Risks/study notes:** Field completeness and mask macro exposure vary by standard mode; easy to under/over expose.

### `sources/base-system/glibc/conform/data/math.h-data`
- **Purpose:** Broad scalar math API/macro conformance with profile gating and extensions.
- **Key symbols/config:** `HUGE_VAL`, classification macros, math constants (`M_PI` etc.), huge function matrix for `double/float/long double`, optional legacy variables (`signgam`), many conditional blocks and known historical APIs.
- **Dependencies/integration:** Base for `<tgmath.h>`, `<complex.h>`, numeric runtime behavior.
- **Risks/study notes:** One of the densest conformance files; profile-specific availability and prototype types are high-risk.

### `sources/base-system/glibc/conform/data/monetary.h-data`
- **Purpose:** Monetary formatting API checks.
- **Key symbols/config:** `strfmon`, optional `strfmon_l`, required `size_t/ssize_t` and conditional `locale_t`.
- **Dependencies/integration:** Locale subsystem integration.
- **Risks/study notes:** Varargs signature and locale-specific variant gating must align with POSIX level.

### `sources/base-system/glibc/conform/data/mqueue.h-data`
- **Purpose:** POSIX message queue interface conformance.
- **Key symbols/config:** `mqd_t`, `struct mq_attr`, `struct sigevent` fields, `mq_*` APIs, optional timed calls; contains `xfail` ABI bug note (Bug 21279).
- **Dependencies/integration:** Depends on signal/time/fcntl/system types and threading attributes for notification callback.
- **Risks/study notes:** Struct field types and timed-function optionality vary by arch/profile.

### `sources/base-system/glibc/conform/data/ndbm.h-data`
- **Purpose:** Legacy DBM key/value API conformance.
- **Key symbols/config:** `datum` layout, `DBM` type, `DBM_INSERT/REPLACE`, `dbm_*` functions.
- **Dependencies/integration:** Niche legacy database compatibility layer.
- **Risks/study notes:** Often optional in modern builds; presence and ABI compatibility can drift.

### `sources/base-system/glibc/conform/data/netdb.h-data`
- **Purpose:** Network database/address resolution API and struct layout checks.
- **Key symbols/config:** `hostent/netent/protoent/servent/addrinfo`, `AI_*`, `NI_*`, `EAI_*`, `h_errno` family, classic `gethost*` and modern `getaddrinfo/getnameinfo`; includes `xfail` for known type bug (Bug 21260).
- **Dependencies/integration:** Pulls socket/address types and cross-header contracts (`netinet/in.h`, `inttypes.h`).
- **Risks/study notes:** Legacy and modern APIs coexist with heavy gating; type widths/aliases are architecture-sensitive.

### `sources/base-system/glibc/conform/data/nl_types.h-data`
- **Purpose:** Message catalog API conformance.
- **Key symbols/config:** `nl_catd`, `nl_item`, `NL_SETD`, `NL_CAT_LOCALE`, `catopen/catgets/catclose`.
- **Dependencies/integration:** Supports locale message catalogs and ties into `langinfo`.
- **Risks/study notes:** Minimal surface but easy to omit in slim libc builds.

### `sources/base-system/glibc/conform/data/poll.h-data`
- **Purpose:** Polling API struct/constant checks.
- **Key symbols/config:** `struct pollfd` fields, `nfds_t`, `POLL*` events, `poll()` prototype.
- **Dependencies/integration:** Event I/O contract for fd multiplexing.
- **Risks/study notes:** Short/int field typing and event macro visibility are key ABI points.

### `sources/base-system/glibc/conform/data/pthread.h-data`
- **Purpose:** Large pthread conformance matrix including types, constants, initializers, and APIs.
- **Key symbols/config:** Full `pthread_*` object types and functions, cancellation/attr/mutex/cond/rwlock/spin/barrier APIs, robust mutex additions, macro-based cleanup handlers.
- **Dependencies/integration:** Core threading substrate; links with `sched.h`, `time.h`, signal/time types.
- **Risks/study notes:** Extremely profile-sensitive; optional functions and non-POSIX extensions must be correctly gated.

### `sources/base-system/glibc/conform/data/pwd.h-data`
- **Purpose:** Password database API conformance.
- **Key symbols/config:** `struct passwd` fields, `getpw*` and reentrant variants, optional iteration APIs.
- **Dependencies/integration:** NSS/account lookup layer; POSIX typedef remaps for uid/gid.
- **Risks/study notes:** Reentrant API buffer semantics are outside this file but signature correctness is critical.

### `sources/base-system/glibc/conform/data/regex.h-data`
- **Purpose:** POSIX regex type/constant/function conformance.
- **Key symbols/config:** `regex_t/re_nsub`, `regmatch_t`, `REG_*` compile/exec/error flags and codes, `regcomp/regexec/regerror/regfree`.
- **Dependencies/integration:** Text processing subsystem contract.
- **Risks/study notes:** Error code exposure (`REG_ENOSYS`) varies by standards profile.

### `sources/base-system/glibc/conform/data/sched.h-data`
- **Purpose:** Scheduler policy/priority API conformance.
- **Key symbols/config:** `struct sched_param` and optional sporadic fields, `SCHED_*` constants, `sched_*` functions.
- **Dependencies/integration:** Depends on time-related types and process IDs; used by pthread attributes too.
- **Risks/study notes:** Optional sporadic scheduling symbols can vary by implementation.

### `sources/base-system/glibc/conform/data/search.h-data`
- **Purpose:** Generic search/hash/tree utility APIs conformance.
- **Key symbols/config:** `ENTRY/struct entry`, `ACTION`, `VISIT`, and APIs (`hsearch`, `lfind`, `tsearch`, `twalk`, optional `insque/remque`).
- **Dependencies/integration:** Legacy utility layer used in some libc-based tools.
- **Risks/study notes:** Pointer callback signatures are easy to misdeclare.

### `sources/base-system/glibc/conform/data/semaphore.h-data`
- **Purpose:** POSIX semaphore interface checks.
- **Key symbols/config:** `sem_t`, `SEM_FAILED`, `sem_*` APIs including conditional `sem_timedwait`.
- **Dependencies/integration:** Uses headers/time types conditionally; synchronization layer adjacent to pthread/mqueue.
- **Risks/study notes:** Historical POSIX-version handling for `sem_timedwait` is explicitly called out as compatibility nuance.

### `sources/base-system/glibc/conform/data/setjmp.h-data`
- **Purpose:** Non-local jump API/macro conformance.
- **Key symbols/config:** `jmp_buf`, `sigjmp_buf`, `setjmp`/`longjmp`, plus signal and legacy underscore variants.
- **Dependencies/integration:** Core control-flow primitive with profile-gated extensions.
- **Risks/study notes:** Macro-vs-function distinction for `setjmp` family is essential.

### `sources/base-system/glibc/conform/data/signal.h-data`
- **Purpose:** Extensive signal handling conformance including handlers, masks, realtime, siginfo/ucontext, and many constants.
- **Key symbols/config:** `SIG_*` handler macros, `sig_atomic_t/sigset_t`, `struct sigaction`, `siginfo_t`, `sigevent/sigval`, realtime and stack APIs; multiple architecture `xfail` bug markers.
- **Dependencies/integration:** Major cross-cutting header tied to threads, time, process control, async notifications.
- **Risks/study notes:** High complexity with deep profile and platform variance; struct field types and constant availability are common breakpoints.

### `sources/base-system/glibc/conform/data/spawn.h-data`
- **Purpose:** `posix_spawn` API and attribute/file-actions conformance.
- **Key symbols/config:** Spawn flags, `posix_spawnattr_t`, `posix_spawn_file_actions_t`, full getter/setter and action APIs, POSIX.1-2024 `addchdir/addfchdir`.
- **Dependencies/integration:** Integrates process creation with sched/signal/types headers.
- **Risks/study notes:** Newer POSIX2024 additions require careful feature gating.

### `sources/base-system/glibc/conform/data/stdalign.h-data`
- **Purpose:** C11 alignment macro conformance.
- **Key symbols/config:** `alignas`, `alignof`, and `__alignas_is_defined`/`__alignof_is_defined == 1`.
- **Dependencies/integration:** Pure C11/C23 language-support header.
- **Risks/study notes:** Must only appear in ISO11/ISO23 modes.

### `sources/base-system/glibc/conform/data/stdarg.h-data`
- **Purpose:** Variadic argument machinery conformance.
- **Key symbols/config:** `va_list`, `va_start/va_arg/va_end`, conditional `va_copy`.
- **Dependencies/integration:** Used by many varargs APIs across libc headers.
- **Risks/study notes:** Macro nature is required; conformance does not validate parameter semantics.

### `sources/base-system/glibc/conform/data/stdbool.h-data`
- **Purpose:** C99+ boolean macro surface checks.
- **Key symbols/config:** `bool`, `true==1`, `false==0`, `__bool_true_false_are_defined==1`.
- **Dependencies/integration:** Language-compat helper header.
- **Risks/study notes:** Correct profile gating prevents exposing C99-only macros in older modes.

### `sources/base-system/glibc/conform/data/stddef.h-data`
- **Purpose:** Fundamental type/macro conformance.
- **Key symbols/config:** `NULL`, `offsetof`, `ptrdiff_t`, `wchar_t`, `size_t`, and `max_align_t` for ISO11/23.
- **Dependencies/integration:** Foundational include dependency for many headers.
- **Risks/study notes:** `NULL==0` expectation and type presence are basic but critical.

### `sources/base-system/glibc/conform/data/stdint.h-data`
- **Purpose:** Fixed-width integer type/macro conformance with bounds and constructor macros.
- **Key symbols/config:** `intN_t/uintN_t`, least/fast/intptr/intmax families, `INT*_MIN/MAX`, `UINT*_MAX`, `*_C` macros, broad `allow` fallback due parser limitations.
- **Dependencies/integration:** Numeric ABI backbone used by many APIs.
- **Risks/study notes:** Width/range correctness is architecture-sensitive; comments indicate tooling limitations in exact pattern matching.

### `sources/base-system/glibc/conform/data/stdio.h-data`
- **Purpose:** Very broad stdio API, type, macro, and variable conformance.
- **Key symbols/config:** Buffer/seek/file macros, `FILE/fpos_t`, huge function set (standard + POSIX/XSI), `stdin/stdout/stderr`, optional globals for `getopt`.
- **Dependencies/integration:** Central I/O layer with many cross-headers and profile gates.
- **Risks/study notes:** Large conditional surface (removed `gets` in newer standards, unlocked APIs, memory streams) makes regressions likely.

### `sources/base-system/glibc/conform/data/stdlib.h-data`
- **Purpose:** Wide stdlib contract for memory, conversions, process control, RNG, env, temporary files, and extensions.
- **Key symbols/config:** `div_t/ldiv_t/lldiv_t`, `EXIT_*`, `RAND_MAX`, extensive function inventory with heavy legacy/POSIX/XOPEN gating.
- **Dependencies/integration:** Core utility hub; interacts with math, limits, wait/status macros, and process APIs.
- **Risks/study notes:** Many obsolete/legacy interfaces (`drand48`, `mktemp`, `valloc`, etc.) require precise mode gating.

### `sources/base-system/glibc/conform/data/stdnoreturn.h-data`
- **Purpose:** C11 noreturn macro exposure check.
- **Key symbols/config:** `noreturn` in ISO11/ISO23 only.
- **Dependencies/integration:** Language-annotation header.
- **Risks/study notes:** Strict conditional exposure required.

### `sources/base-system/glibc/conform/data/string.h-data`
- **Purpose:** String/memory API conformance including locale-aware variants.
- **Key symbols/config:** Core `mem*` and `str*` functions, POSIX/XOPEN additions (`stpcpy`, `strndup`, `strerror_l`, `strxfrm_l`), namespace allow patterns.
- **Dependencies/integration:** Foundational text/memory layer with optional locale linkage.
- **Risks/study notes:** There appears to be a typo in preprocessor conditions (`!defined ISO99 & !defined ISO11` uses single `&`), worth targeted follow-up.

### `sources/base-system/glibc/conform/data/strings.h-data`
- **Purpose:** Legacy BSD string API and case-insensitive compare conformance.
- **Key symbols/config:** `bcmp/bcopy/bzero/index/rindex`, `ffs`, `strcasecmp/strncasecmp` and `_l` variants.
- **Dependencies/integration:** Compatibility header complementing `<string.h>`.
- **Risks/study notes:** Legacy symbol availability depends strongly on POSIX/XOPEN level.

### `sources/base-system/glibc/conform/data/syslog.h-data`
- **Purpose:** Syslog facility/priority API checks.
- **Key symbols/config:** `LOG_*` option/facility/priority constants, `LOG_MASK` macro, `openlog/syslog/closelog/setlogmask`.
- **Dependencies/integration:** System logging interface used by daemons/services.
- **Risks/study notes:** Constant namespace completeness is important for facility routing compatibility.

### `sources/base-system/glibc/conform/data/tar.h-data`
- **Purpose:** `<tar.h>` archive format constants conformance.
- **Key symbols/config:** `TMAGIC/TVERSION`, typeflag chars (`REGTYPE`, etc.), permission bits (`TSUID`, `TUREAD`, ...).
- **Dependencies/integration:** Static constants for ustar metadata interpretation.
- **Risks/study notes:** Exact literal values (chars/octal) are required.

### `sources/base-system/glibc/conform/data/termios.h-data`
- **Purpose:** Terminal I/O control struct/constant/function conformance.
- **Key symbols/config:** `struct termios` fields, `cc_t/speed_t/tcflag_t`, control chars, input/output/control/local flags, baud rates, `tc*`/`cf*` APIs, many legacy optional constants.
- **Dependencies/integration:** TTY/serial subsystem interface; process-group linkage via `tcgetsid`.
- **Risks/study notes:** Very broad flag namespace; legacy Linux-specific allowances can diverge across platforms.

### `sources/base-system/glibc/conform/data/tgmath.h-data`
- **Purpose:** Type-generic math macro surface validation.
- **Key symbols/config:** Includes `math.h-data` and `complex.h-data`, then requires generic macros for real/complex ops.
- **Dependencies/integration:** Thin dispatcher layer over math/complex families.
- **Risks/study notes:** Correct macro generic resolution behavior is runtime/compiler-level; here only symbol presence is checked.

### `sources/base-system/glibc/conform/data/threads.h-data`
- **Purpose:** C11 `<threads.h>` API conformance.
- **Key symbols/config:** `thrd_*`, `mtx_*`, `cnd_*`, `tss_*`, `call_once`, `thread_local`, result/status constants, includes `time.h-data`.
- **Dependencies/integration:** Standard C threading wrapper, typically mapped onto pthread internals.
- **Risks/study notes:** Availability is ISO11/ISO23-gated and may be partial on some libcs.

### `sources/base-system/glibc/conform/data/time.h-data`
- **Purpose:** Time/date/timer API and type/constant conformance.
- **Key symbols/config:** `struct tm/timespec/itimerspec`, `clockid_t/timer_t`, `clock_*`/`timer_*`/`nanosleep`, locale/`strftime_l`, timezone globals, with arch `xfail` notes (Bug 16437).
- **Dependencies/integration:** Cross-cutting foundation for scheduling, signals, threads, and locale formatting.
- **Risks/study notes:** Heavy standards gating plus legacy globals (`timezone`, `daylight`) make portability delicate.

### `sources/base-system/glibc/conform/data/uchar.h-data`
- **Purpose:** C11 UTF-16/UTF-32 conversion API checks.
- **Key symbols/config:** `char16_t/char32_t`, `mbrtoc16/c16rtomb/mbrtoc32/c32rtomb`, `mbstate_t`.
- **Dependencies/integration:** Multibyte conversion layer tied to locale/encoding state.
- **Risks/study notes:** Only available in ISO11/ISO23 modes.

### `sources/base-system/glibc/conform/data/ucontext.h-data`
- **Purpose:** Legacy user-context switching API conformance.
- **Key symbols/config:** `ucontext_t/mcontext_t`, context fields, `getcontext/setcontext/makecontext/swapcontext`; includes known `xfail` bug for `uc_mcontext` typing.
- **Dependencies/integration:** Signal stack/context machinery, largely legacy/deprecated on some platforms.
- **Risks/study notes:** Highly platform-specific ABI; often unsupported or restricted in modern environments.

### `sources/base-system/glibc/conform/data/ulimit.h-data`
- **Purpose:** Legacy file-size limit API checks.
- **Key symbols/config:** `UL_GETFSIZE`, `UL_SETFSIZE`, `ulimit()` varargs prototype.
- **Dependencies/integration:** Compatibility-only interface.
- **Risks/study notes:** Non-portable and obsolete in many standards modes.

### `sources/base-system/glibc/conform/data/unistd.h-data`
- **Purpose:** Very large POSIX/system interface conformance file for constants, feature-test values, types, and syscall-like APIs.
- **Key symbols/config:** `_POSIX_*`, `_SC_*`, `_CS_*`, `_PC_*`, fd constants, uid/gid/pid/off types, and extensive function list (`fork/exec/read/write/pathconf/sysconf`, etc.), plus getopt globals.
- **Dependencies/integration:** Central UNIX API header tying together process, file, terminal, and feature discovery.
- **Risks/study notes:** Highest gating complexity; macro exposure must match profile precisely to avoid namespace and compatibility regressions.

### `sources/base-system/glibc/conform/data/utime.h-data`
- **Purpose:** File timestamp update API conformance.
- **Key symbols/config:** `struct utimbuf` (`actime`, `modtime`) and `utime()` prototype.
- **Dependencies/integration:** Simple bridge between filesystem metadata and `time_t`.
- **Risks/study notes:** Legacy API, superseded by `utimensat`/`futimens` in newer interfaces.

### `sources/base-system/glibc/conform/data/utmpx.h-data`
- **Purpose:** User accounting database API/struct conformance.
- **Key symbols/config:** `struct utmpx` key fields and record type constants (`USER_PROCESS`, etc.), `getutx*`/`setutxent`, known layout `xfail` (Bug 18235).
- **Dependencies/integration:** Depends on `sys/time.h`; interacts with login/session tooling.
- **Risks/study notes:** ABI layout compatibility across bi-arch systems is explicitly problematic.

### `sources/base-system/glibc/conform/data/varargs.h-data`
- **Purpose:** Legacy pre-ANSI varargs interface checks.
- **Key symbols/config:** `va_alist`, `va_dcl`, `va_list`, `va_start/va_arg/va_end` for XPG profiles.
- **Dependencies/integration:** Backward-compatibility only.
- **Risks/study notes:** Obsolete API; easy to drop accidentally if compatibility goals are unclear.

### `sources/base-system/glibc/conform/data/wchar.h-data`
- **Purpose:** Extensive wide-character and multibyte API conformance.
- **Key symbols/config:** Wide I/O (`fwprintf` etc.), conversion/state APIs, wide string/memory functions, classification/transforms, locale-aware `_l` variants, `WCHAR_*`, `WEOF`.
- **Dependencies/integration:** Connects stdio, locale, time formatting, and multibyte conversion subsystems.
- **Risks/study notes:** Huge surface with many profile gates and typedef remaps (`FILE`, `va_list`), making breakage likely during header refactors.

### `sources/base-system/glibc/conform/data/wctype.h-data`
- **Purpose:** Wide character classification/translation API conformance.
- **Key symbols/config:** `wint_t/wctype_t/wctrans_t`, `isw*`, `tow*`, `wctype/wctrans`, locale `_l` variants, `WEOF`.
- **Dependencies/integration:** Locale-sensitive classification layer complementing `<wchar.h>` and `<ctype.h>`.
- **Risks/study notes:** Ensure `_l` variants are gated correctly; symbol-family allow patterns are broad.

### `sources/base-system/glibc/conform/data/wordexp.h-data`
- **Purpose:** Shell-like word expansion API conformance.
- **Key symbols/config:** `wordexp_t` fields, `WRDE_*` flags/errors, `wordexp/wordfree`.
- **Dependencies/integration:** User-space parsing/expansion helper with POSIX profile controls.
- **Risks/study notes:** Security-sensitive behavior (`WRDE_NOCMD`) exists, but this file checks interface presence rather than semantics.

