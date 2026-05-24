# Research: sources/base-system/openssh-portable/openbsd-compat/getrrsetbyname-ldns.c

Source group: `group-004284-3d2491802170`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/openbsd-compat/Makefile.in`
- **Purpose:** Builds `libopenbsd-compat.a`, the portability/static shim library used by portable OpenSSH.
- **Important symbols/config:** Autoconf-substituted vars (`@CC@`, `@CFLAGS@`, `@CPPFLAGS@`, `@COMPATINCLUDES@`), object groups `OPENBSD`, `COMPAT`, `PORTS`.
- **Dependencies:** Relies on `../config.h` generation and the listed `.c` sources.
- **Integration role:** Central manifest deciding which compatibility objects are archived and linked.
- **Risks/study notes:** Object ordering and compile flags (`CFLAGS_NOPIE`, `PICFLAG`) can affect ABI/link behavior on strict toolchains.

### `sources/base-system/openssh-portable/openbsd-compat/arc4random.c`
- **Purpose:** Provides ChaCha-based `arc4random()`/`arc4random_buf()` when libc lacks them.
- **Important symbols/config:** `HAVE_ARC4RANDOM`, `HAVE_ARC4RANDOM_BUF`, `REKEY_BASE`, `RSBUFSZ`, `_ssh_compat_getentropy`, `_rs_*` state machine.
- **Dependencies:** `chacha_private.h`, `arc4random.h`, `log.h`, `explicit_bzero`, compatibility `getentropy`.
- **Integration role:** Core RNG fallback used by many other compatibility paths (e.g., key derivation failure fills, privileged port randomization).
- **Risks/study notes:** Fork-safety and reseed behavior are critical; verify assumptions around single-threaded locking macros and entropy source failure paths.

### `sources/base-system/openssh-portable/openbsd-compat/arc4random.h`
- **Purpose:** Portability helpers for arc4random internals (allocation, fork detection, failure handling).
- **Important symbols/config:** `_ARC4_LOCK/_UNLOCK` no-ops, `_rs_forked`, `_rs_forkdetect`, `_rs_allocate`.
- **Dependencies:** `mmap`/`munmap` or `calloc` fallback; `fatal()` from logging.
- **Integration role:** Shared internal support included by `arc4random.c`.
- **Risks/study notes:** No-op locking is acceptable for OpenSSH’s process model but not general-purpose threading; mmap-vs-heap behavior impacts secrecy/lifetime.

### `sources/base-system/openssh-portable/openbsd-compat/arc4random_uniform.c`
- **Purpose:** Bias-free bounded random integer generation.
- **Important symbols/config:** `HAVE_ARC4RANDOM_UNIFORM`; rejection threshold `min = -upper_bound % upper_bound`.
- **Dependencies:** `arc4random()`.
- **Integration role:** Used where modulo bias would be security/quality issue.
- **Risks/study notes:** Loop is probabilistic; correct by design but worth auditing for misuse with `upper_bound < 2`.

### `sources/base-system/openssh-portable/openbsd-compat/base64.c`
- **Purpose:** Fallback Base64 encode/decode (`b64_ntop`, `b64_pton`).
- **Important symbols/config:** `HAVE_B64_NTOP`, `HAVE___B64_NTOP`, `HAVE_B64_PTON`, `HAVE___B64_PTON`.
- **Dependencies:** Ctype/string/inet headers; `base64.h`.
- **Integration role:** Supports key/record text encoding paths on platforms missing libc helpers.
- **Risks/study notes:** Strict decoding checks include pad/overflow/channel checks; return `-1` path handling in callers is important.

### `sources/base-system/openssh-portable/openbsd-compat/base64.h`
- **Purpose:** Declares/wraps Base64 fallback APIs and alias macros.
- **Important symbols/config:** `__b64_ntop`, `__b64_pton` macro mapping.
- **Dependencies:** `includes.h`.
- **Integration role:** Normalizes call sites regardless of libc symbol naming.
- **Risks/study notes:** Macro aliasing can hide which implementation is active; useful when debugging portability issues.

### `sources/base-system/openssh-portable/openbsd-compat/basename.c`
- **Purpose:** Fallback `basename()` implementation.
- **Important symbols/config:** `HAVE_BASENAME`, static buffer `bname[MAXPATHLEN]`.
- **Dependencies:** `strlen`, `memcpy`, `errno`.
- **Integration role:** Path parsing utility when libc lacks function.
- **Risks/study notes:** Static buffer implies non-reentrant/thread-unsafe behavior.

### `sources/base-system/openssh-portable/openbsd-compat/bcrypt_pbkdf.c`
- **Purpose:** Implements `bcrypt_pbkdf` KDF fallback.
- **Important symbols/config:** `HAVE_BCRYPT_PBKDF`, `BCRYPT_HASHSIZE`, SHA512 via `crypto_api.h`.
- **Dependencies:** Blowfish APIs (`blf.h`), `crypto_hash_sha512`, `arc4random_buf`, `freezero`.
- **Integration role:** Used for private key passphrase derivation in certain formats.
- **Risks/study notes:** Parameter validation is strict; failure path intentionally randomizes output buffer to reduce misuse impact; high-cost loop impacts performance.

### `sources/base-system/openssh-portable/openbsd-compat/bindresvport.c`
- **Purpose:** Fallback binding to privileged reserved ports.
- **Important symbols/config:** `HAVE_BINDRESVPORT_SA`, `STARTPORT..ENDPORT`, randomized start via `arc4random_uniform`.
- **Dependencies:** socket APIs, IPv4/IPv6 structs.
- **Integration role:** Needed for legacy protocols/environments requiring reserved ports.
- **Risks/study notes:** Iterative bind loop handles `EADDRINUSE/EINVAL`; privileged-port semantics vary by OS/capabilities.

### `sources/base-system/openssh-portable/openbsd-compat/blf.h`
- **Purpose:** Blowfish context and API declarations for fallback crypto routines.
- **Important symbols/config:** Gated by `!HAVE_BCRYPT_PBKDF && !HAVE_BLH_H`; `blf_ctx`, key size constants.
- **Dependencies:** `includes.h`.
- **Integration role:** Interface consumed by `blowfish.c` and `bcrypt_pbkdf.c`.
- **Risks/study notes:** Compile guards are subtle; typo-like `HAVE_BLH_H` guard merits attention during portability audits.

### `sources/base-system/openssh-portable/openbsd-compat/blowfish.c`
- **Purpose:** Blowfish cipher primitives and modes fallback implementation.
- **Important symbols/config:** Feistel macros, huge static initial state tables, compile gate tied to missing blowfish APIs.
- **Dependencies:** `blf.h`, integer types.
- **Integration role:** Supports bcrypt PBKDF and any OpenSSH legacy fallback requiring Blowfish primitives.
- **Risks/study notes:** Legacy cipher code is security-sensitive; verify constant-time expectations are not assumed here.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-asprintf.c`
- **Purpose:** Fallback `vasprintf`/`asprintf`.
- **Important symbols/config:** `BROKEN_SNPRINTF` forces local implementation; `INIT_SZ`.
- **Dependencies:** `vsnprintf`, malloc/realloc.
- **Integration role:** Ensures dynamic formatted-string APIs across libc variants.
- **Risks/study notes:** Returns `ENOMEM` on diverse failures; caller must handle `*str == NULL`.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-closefrom.c`
- **Purpose:** Close file descriptors >= `lowfd` using best available strategy.
- **Important symbols/config:** Multi-path via `HAVE_FCNTL_CLOSEM`, `HAVE_LIBPROC_H`, `/proc` scan, optional `close_range`.
- **Dependencies:** fd/process APIs, directory traversal.
- **Integration role:** Hardens daemon/process setup by sanitizing inherited FDs.
- **Risks/study notes:** Platform branches differ semantically/performance-wise; fallback brute-force can be expensive.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-cygwin_util.c`
- **Purpose:** Cygwin-specific helpers for binary open, environment filtering, pattern matching.
- **Important symbols/config:** `HAVE_CYGWIN`, `NO_BINARY_OPEN`, wildcard matcher with Unicode case-folding.
- **Dependencies:** Cygwin internals, `xmalloc`, wide-char APIs.
- **Integration role:** Makes Windows/Cygwin behavior align with OpenSSH expectations.
- **Risks/study notes:** Locale/mb conversion failure paths are easy to miss; pattern-list parser has fixed subpattern buffer.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-cygwin_util.h`
- **Purpose:** Declarations/macros for Cygwin utility layer.
- **Important symbols/config:** `open` macro remap to `binary_open` unless `NO_BINARY_OPEN`.
- **Dependencies:** Cygwin/io headers.
- **Integration role:** Injects Cygwin behavior at compile time.
- **Risks/study notes:** Global `open` macro remap can surprise unrelated code if include order changes.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-err.c`
- **Purpose:** Fallback `err`, `errx`, `warn`.
- **Important symbols/config:** `HAVE_ERR/HAVE_ERRX/HAVE_WARN`.
- **Dependencies:** stdio/errno/string.
- **Integration role:** Uniform diagnostics on systems missing BSD err APIs.
- **Risks/study notes:** Output format is simple and always stderr; not localization-aware.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-flock.c`
- **Purpose:** Emulates `flock()` with `fcntl()` locking.
- **Important symbols/config:** `HAVE_FLOCK`, `F_SETLK/F_SETLKW`.
- **Dependencies:** `fcntl`.
- **Integration role:** File lock portability for state/pid/key file operations.
- **Risks/study notes:** `flock` vs `fcntl` semantics differ across processes/filesystems.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-getentropy.c`
- **Purpose:** Compatibility entropy provider `_ssh_compat_getentropy`.
- **Important symbols/config:** `SSH_RANDOM_DEV`, `WITH_OPENSSL`, `OPENSSL_PRNG_ONLY`, `HAVE_GETENTROPY`, `HAVE_GETRANDOM`.
- **Dependencies:** OpenSSL RAND (optional), `/dev/urandom`, `seed_from_prngd`, logging.
- **Integration role:** Entropy backend for arc4random fallback and other random consumers.
- **Risks/study notes:** Fatal-on-failure strategy is deliberate; fallback ordering and partial-read loops are critical reliability points.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-getline.c`
- **Purpose:** Fallback `getline` (with local `getdelim`).
- **Important symbols/config:** `!HAVE_GETLINE || BROKEN_GETLINE`.
- **Dependencies:** stdio allocation/realloc.
- **Integration role:** Portable line-reading utility.
- **Risks/study notes:** Function named `getdelim` is static/local; behavior on EOF/error should match caller expectations.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-getpagesize.c`
- **Purpose:** Fallback `getpagesize`.
- **Important symbols/config:** `HAVE_GETPAGESIZE`; defaults to `4096`.
- **Dependencies:** `sysconf(_SC_PAGESIZE)` when available.
- **Integration role:** Supports memory-size-sensitive routines (notably realloc/zeroing helpers).
- **Risks/study notes:** Hardcoded fallback may be wrong on unusual platforms but intentionally conservative.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-getpeereid.c`
- **Purpose:** Fallback peer credential lookup for local sockets.
- **Important symbols/config:** Branches for `SO_PEERCRED`, `HAVE_GETPEERUCRED`, or trivial fallback.
- **Dependencies:** socket creds APIs.
- **Integration role:** Used in privilege/account checks over UNIX-domain sockets.
- **Risks/study notes:** Final fallback (`geteuid/getgid`) is weak and only approximate.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-malloc.c`
- **Purpose:** gnulib-style replacements ensuring malloc/calloc/realloc never treat zero-size unexpectedly.
- **Important symbols/config:** `HAVE_MALLOC == 0`, etc; `rpl_*` symbols.
- **Dependencies:** libc allocators.
- **Integration role:** Normalizes allocator semantics across platforms/configure outcomes.
- **Risks/study notes:** Behavior changes for zero-sized allocations can affect latent assumptions.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-misc.c`
- **Purpose:** Large collection of misc portability shims for missing libc/syscalls.
- **Important symbols/config:** Many `HAVE_*` gates (`utimensat`, `fchmodat`, `nanosleep`, `pledge`, `unveil`, `clock_gettime`, etc).
- **Dependencies:** broad POSIX APIs, `select`, `ioctl`, file APIs.
- **Integration role:** Core compatibility backbone for many OpenSSH subsystems.
- **Risks/study notes:** Several implementations are explicitly limited to OpenSSH use-cases (e.g., `*at` functions); easy place for behavioral drift/regressions.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-misc.h`
- **Purpose:** Prototypes/macros complementing `bsd-misc.c` and related shims.
- **Important symbols/config:** Defines missing constants/types (`AT_FDCWD`, `timespec`, flock flags, etc).
- **Dependencies:** compile-time feature macros from configure.
- **Integration role:** Header-level contract letting source compile against absent platform APIs.
- **Risks/study notes:** Macro emulations can silently alter semantics; include ordering is important.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-nextstep.c`
- **Purpose:** NeXTSTEP-specific POSIX compatibility wrappers.
- **Important symbols/config:** `HAVE_NEXT`, `posix_wait`, termios/ioctl wrappers.
- **Dependencies:** NeXT wait/tty ioctls.
- **Integration role:** Legacy platform enablement.
- **Risks/study notes:** Niche path; likely lightly exercised and high bit-rot risk.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-nextstep.h`
- **Purpose:** NeXTSTEP compatibility declarations/macros.
- **Important symbols/config:** remaps `wait(a)` to `posix_wait(a)`, `dirent` to `direct`.
- **Dependencies:** NeXT headers/types.
- **Integration role:** Header glue for compiling on old NeXT environments.
- **Risks/study notes:** Macro remaps can impact third-party headers or mixed code unexpectedly.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-openpty.c`
- **Purpose:** Fallback `openpty()` across several PTY models (STREAMS, AIX, BSD, IRIX).
- **Important symbols/config:** `HAVE_OPENPTY`, `HAVE_DEV_PTMX`, `HAVE__GETPTY`, `SSHD_ACQUIRES_CTTY`.
- **Dependencies:** tty/ioctl/pty APIs, `ssh_signal`, logging.
- **Integration role:** Critical for session/pty allocation when libc lacks `openpty`.
- **Risks/study notes:** Complex platform branches; controlling-TTY workaround for STREAMS is subtle and security-relevant.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-poll.c`
- **Purpose:** Fallback `ppoll` and/or `poll` built atop `pselect`.
- **Important symbols/config:** `!HAVE_PPOLL || !HAVE_POLL || BROKEN_POLL`.
- **Dependencies:** `pselect`, `fd_set`, `bsd-poll.h`.
- **Integration role:** Event loop compatibility for platforms lacking reliable poll APIs.
- **Risks/study notes:** Only supports subset of poll flags (`POLLIN/POLLOUT/POLLPRI`); missing POLLERR/HUP/NVAL semantics can matter.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-poll.h`
- **Purpose:** Compatibility types/constants/prototypes for poll/ppoll.
- **Important symbols/config:** defines `struct pollfd`, `nfds_t`, flag constants if missing.
- **Dependencies:** `<poll.h>` plus fallback type defs.
- **Integration role:** Unifies compile surface for event APIs.
- **Risks/study notes:** Partial API emulation means caller expectations must remain conservative.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-pselect.c`
- **Purpose:** Fallback `pselect` implemented via `select` + temporary signal handler plumbing.
- **Important symbols/config:** `HAVE_PSELECT`, `notify_pipe`, `saved_sighandler`.
- **Dependencies:** signal APIs, `pipe`, nonblocking `fcntl`, logging.
- **Integration role:** Enables race-reduced signal-aware waiting on platforms missing native `pselect`.
- **Risks/study notes:** Signal-handler interposition is fragile; global static state implies non-thread-safe behavior.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-setres_id.c`
- **Purpose:** Fallback `setresuid`/`setresgid`.
- **Important symbols/config:** `!HAVE_SETRES{U,G}ID` or broken variants; checks `ruid==suid`, `rgid==sgid`.
- **Dependencies:** `setreuid/setregid` or `set[e]uid/gid`, logging.
- **Integration role:** Privilege transition compatibility.
- **Risks/study notes:** Not full semantic equivalent on all systems; saved-ID behavior can differ.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-setres_id.h`
- **Purpose:** Prototype declarations for fallback setres* functions.
- **Important symbols/config:** `HAVE_SETRESUID/HAVE_SETRESGID`.
- **Dependencies:** uid/gid types.
- **Integration role:** Enables compilation of callers without native prototypes.
- **Risks/study notes:** None beyond matching source behavior limitations.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-sha2.h`
- **Purpose:** SHA-2 context/types/prototypes when system SHA APIs are missing.
- **Important symbols/config:** gates on `HAVE_SHA{256,384,512}UPDATE`; defines digest/block sizes and `SHA2_CTX`.
- **Dependencies:** `includes.h` integer typedefs.
- **Integration role:** Header for fallback SHA implementations elsewhere in tree.
- **Risks/study notes:** Ensure consistency with whichever implementation object is linked to avoid ABI mismatch.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-signal.c`
- **Purpose:** Minimal `strsignal` fallback.
- **Important symbols/config:** `!HAVE_STRSIGNAL`.
- **Dependencies:** stdio.
- **Integration role:** Diagnostic path support.
- **Risks/study notes:** Returns numeric string only, not descriptive signal text.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-signal.h`
- **Purpose:** Signal compatibility definitions, including `_NSIG` fallback.
- **Important symbols/config:** `_NSIG` derivation, `strsignal` prototype guard.
- **Dependencies:** `<signal.h>`.
- **Integration role:** Shared by signal-related compat code.
- **Risks/study notes:** `_NSIG` default (128) is heuristic.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-snprintf.c`
- **Purpose:** Large fallback `snprintf`/`vsnprintf` implementation for missing/broken libc variants.
- **Important symbols/config:** `BROKEN_SNPRINTF`, format parser state machine/macros.
- **Dependencies:** stdarg/ctype/limits/errno.
- **Integration role:** Foundational safe formatting primitive used widely.
- **Risks/study notes:** Custom formatter is complex and historically bug-prone (comments reflect many fixes); float formatting is limited and nontrivial.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-statvfs.c`
- **Purpose:** Fallback `statvfs`/`fstatvfs` via `statfs` translation.
- **Important symbols/config:** `!HAVE_STATVFS || !HAVE_FSTATVFS`, `copy_statfs_to_statvfs`.
- **Dependencies:** `statfs/fstatfs` availability.
- **Integration role:** Filesystem stats portability for SFTP/quotas/space reporting.
- **Risks/study notes:** Some fields are approximated (`f_frsize`, `f_fsid`, `f_favail`).

### `sources/base-system/openssh-portable/openbsd-compat/bsd-statvfs.h`
- **Purpose:** Defines `struct statvfs` and related types/constants if missing.
- **Important symbols/config:** fallback `fsblkcnt_t`, `fsfilcnt_t`, `ST_RDONLY`, `ST_NOSUID`.
- **Dependencies:** filesystem headers.
- **Integration role:** Compile-time ABI for statvfs fallback.
- **Risks/study notes:** Struct layout must match callers’ assumptions; approximations are platform-sensitive.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-timegm.c`
- **Purpose:** Fallback UTC `timegm`.
- **Important symbols/config:** `HAVE_TIMEGM`, leap-year helper.
- **Dependencies:** `<time.h>`.
- **Integration role:** Timestamp conversion utility.
- **Risks/study notes:** Input validation is basic; behavior for out-of-range/edge tm values is limited.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-waitpid.c`
- **Purpose:** Fallback `waitpid` using `wait4`.
- **Important symbols/config:** `!HAVE_WAITPID`.
- **Dependencies:** BSD `union wait`, `wait4`.
- **Integration role:** Process supervision compatibility.
- **Risks/study notes:** Semantics tied to legacy wait status encoding.

### `sources/base-system/openssh-portable/openbsd-compat/bsd-waitpid.h`
- **Purpose:** Macros and prototype emulating POSIX wait status APIs.
- **Important symbols/config:** `WIF*`, `WEXITSTATUS`, `WTERMSIG`, `WCOREDUMP` macros over `union wait`.
- **Dependencies:** pid/status types.
- **Integration role:** Lets code compile uniformly with fallback waitpid.
- **Risks/study notes:** Macro reinterpretation of status bits is platform-dependent.

### `sources/base-system/openssh-portable/openbsd-compat/chacha_private.h`
- **Purpose:** Embedded ChaCha core used by arc4random fallback.
- **Important symbols/config:** `chacha_ctx`, `QUARTERROUND`, `chacha_keysetup/ivsetup/encrypt_bytes`, `KEYSTREAM_ONLY`.
- **Dependencies:** basic integer types/macros.
- **Integration role:** Internal cryptographic primitive for RNG keystream generation.
- **Risks/study notes:** Header-inline crypto code means compiler settings directly affect emitted logic/perf; no external API boundary.

### `sources/base-system/openssh-portable/openbsd-compat/charclass.h`
- **Purpose:** POSIX character-class table for `fnmatch`/`glob`.
- **Important symbols/config:** `cclasses[]`, `NCCLASSES`.
- **Dependencies:** ctype funcs.
- **Integration role:** Shared data for bracket class parsing.
- **Risks/study notes:** Locale behavior depends on ctype implementation.

### `sources/base-system/openssh-portable/openbsd-compat/daemon.c`
- **Purpose:** Fallback `daemon()` (fork, setsid, optional chdir/std{in,out,err} redirection).
- **Important symbols/config:** `HAVE_DAEMON`, `_PATH_DEVNULL`.
- **Dependencies:** process and file APIs.
- **Integration role:** Supports daemonization on older libc.
- **Risks/study notes:** Single-fork style; behavior may differ from platform-native `daemon`.

### `sources/base-system/openssh-portable/openbsd-compat/dirname.c`
- **Purpose:** Fallback `dirname()`.
- **Important symbols/config:** `HAVE_DIRNAME`, static `dname[MAXPATHLEN]`.
- **Dependencies:** string APIs, `errno`.
- **Integration role:** Path utility fallback.
- **Risks/study notes:** Static buffer, non-reentrant semantics like `basename` fallback.

### `sources/base-system/openssh-portable/openbsd-compat/explicit_bzero.c`
- **Purpose:** Secure memory wipe function resistant to compiler dead-store elimination.
- **Important symbols/config:** `HAVE_EXPLICIT_BZERO`, `HAVE_EXPLICIT_MEMSET`, `HAVE_MEMSET_S`, volatile function-pointer trick.
- **Dependencies:** `bzero`/`memset`.
- **Integration role:** Used widely to clear keying material.
- **Risks/study notes:** Correctness depends on compiler behavior; special branch for MemorySanitizer integration is notable.

### `sources/base-system/openssh-portable/openbsd-compat/fake-rfc2553.c`
- **Purpose:** Minimal fallback for `getaddrinfo/getnameinfo/gai_strerror/freeaddrinfo`.
- **Important symbols/config:** `!HAVE_GETADDRINFO` etc; explicitly IPv4-centric.
- **Dependencies:** legacy resolver APIs (`gethostbyname`, `getservbyname`, inet helpers).
- **Integration role:** Enables basic name/service resolution on old systems.
- **Risks/study notes:** Not RFC-complete by design; limited AF support and legacy resolver calls are key constraints.

### `sources/base-system/openssh-portable/openbsd-compat/fake-rfc2553.h`
- **Purpose:** Declares RFC2553 fallback structs/constants/prototypes.
- **Important symbols/config:** defines missing sockaddr/in6/addrinfo symbols and EAI/AI/NI constants.
- **Dependencies:** netdb/types.
- **Integration role:** Compile-time scaffolding for fake-rfc2553 implementation.
- **Risks/study notes:** Can mask partial IPv6 support; must avoid misuse outside intended narrow SSH cases.

### `sources/base-system/openssh-portable/openbsd-compat/fmt_scaled.c`
- **Purpose:** Human-readable size format/parse (`fmt_scaled`, `scan_scaled`).
- **Important symbols/config:** `HAVE_FMT_SCALED`, scale tables B..E.
- **Dependencies:** stdlib/ctype/limits.
- **Integration role:** Used where OpenBSD-style scaled size strings are needed.
- **Risks/study notes:** Parsing supports signed/fractional inputs and strict unit checks; overflow handling is careful but worth regression tests.

### `sources/base-system/openssh-portable/openbsd-compat/fnmatch.c`
- **Purpose:** Full fallback `fnmatch` with BSD extensions.
- **Important symbols/config:** `HAVE_FNMATCH`, supports `FNM_LEADING_DIR`, `FNM_CASEFOLD`, bracket classes via `charclass.h`.
- **Dependencies:** ctype/string and local class table.
- **Integration role:** Pattern matching for config, host/user matching, and glob-like logic where libc fnmatch is absent/inadequate.
- **Risks/study notes:** Complex wildcard/range logic; comments note limited MBCS/locale correctness.

### `sources/base-system/openssh-portable/openbsd-compat/fnmatch.h`
- **Purpose:** Fallback fnmatch constants/prototype.
- **Important symbols/config:** defines `FNM_*` flags when system header missing.
- **Dependencies:** optional `<sys/cdefs.h>`.
- **Integration role:** Ensures consistent fnmatch API surface.
- **Risks/study notes:** Flag values/availability must align with implementation.

### `sources/base-system/openssh-portable/openbsd-compat/freezero.c`
- **Purpose:** Fallback `freezero` (wipe then free).
- **Important symbols/config:** `HAVE_FREEZERO`.
- **Dependencies:** `explicit_bzero`, `free`.
- **Integration role:** Memory hygiene helper for sensitive buffers.
- **Risks/study notes:** Caller-provided `sz` must be correct for effective wiping.

### `sources/base-system/openssh-portable/openbsd-compat/getcwd.c`
- **Purpose:** Fallback `getcwd` that walks parent directories upward.
- **Important symbols/config:** `!HAVE_GETCWD`, `ISDOT` macro, dynamic buffer growth.
- **Dependencies:** dirent/stat/lstat/opendir/readdir.
- **Integration role:** Working-directory resolution on systems lacking reliable libc getcwd.
- **Risks/study notes:** Complex path reconstruction and mount-point handling; classic area for edge-case bugs.

### `sources/base-system/openssh-portable/openbsd-compat/getgrouplist.c`
- **Purpose:** Fallback `getgrouplist`.
- **Important symbols/config:** `HAVE_GETGROUPLIST`, uses `setgrent/getgrent`.
- **Dependencies:** group database APIs.
- **Integration role:** Supplementary group enumeration for auth/session setup.
- **Risks/study notes:** Linear scan and duplicate checks; buffer-size contract via `*grpcnt` is important.

### `sources/base-system/openssh-portable/openbsd-compat/getopt.h`
- **Purpose:** Compatibility declarations/macros for getopt/getsubopt and long-option constants.
- **Important symbols/config:** `no_argument/required_argument/optional_argument`, external getopt globals.
- **Dependencies:** compiler throw macro compatibility.
- **Integration role:** Header support for local getopt implementation.
- **Risks/study notes:** `struct option` declaration block is disabled (`#if 0`), so consumers rely on local definitions elsewhere.

### `sources/base-system/openssh-portable/openbsd-compat/getopt_long.c`
- **Purpose:** Fallback getopt parser with internal long-option support logic.
- **Important symbols/config:** `!HAVE_GETOPT || !HAVE_GETOPT_OPTRESET`, `getopt_internal`, permutation flags.
- **Dependencies:** logging (`warnx` mapped to `logit`), env var `POSIXLY_CORRECT`.
- **Integration role:** CLI option parsing portability for OpenSSH tools.
- **Risks/study notes:** GNU/BSD behavior differences are nuanced; long-option public wrappers are disabled here (`#if 0`), so scope is intentional.

### `sources/base-system/openssh-portable/openbsd-compat/getrrsetbyname-ldns.c`
- **Purpose:** Implements `getrrsetbyname`/`freerrset` via libldns when system API absent.
- **Important symbols/config:** `!HAVE_GETRRSETBYNAME && HAVE_LDNS`, DNSSEC validation flags (`RRSET_VALIDATED`).
- **Dependencies:** `ldns`, `xmalloc/xcalloc`, logging, `getrrsetbyname.h`.
- **Integration role:** DNS RRset retrieval for SSHFP and related DNS-assisted trust features.
- **Risks/study notes:** Memory ownership is intricate; comments indicate coarse error mapping and direct struct field access in ldns objects, both worth careful maintenance review.

