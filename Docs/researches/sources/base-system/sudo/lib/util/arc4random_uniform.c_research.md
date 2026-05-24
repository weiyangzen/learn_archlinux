# Research: sources/base-system/sudo/lib/util/arc4random_uniform.c

Source group: `group-008274-80c4c69c5278`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/lib/util/Makefile.in`
- **Purpose:** Autoconf-templated build script for `libsudo_util` plus its regress tests, fuzz target, static-analysis targets, install/uninstall, and generated signal-name sources.
- **Important symbols/config:** `LTOBJS`, `TEST_PROGS`, `FUZZ_PROGS`, `LT_LDFLAGS`, hardening flags (`ASAN_*`, `PIE_*`, `HARDENING_*`), shared-lib export/map generation (`util.exp` -> `util.map`/`util.opt`), `cross_compiling`, `DEVEL`.
- **Dependencies:** libtool toolchain, generated `config.h`, optional crypto/thread/dl/rt libs, fuzz engine, and many compat/test objects.
- **Integration role:** Central orchestration point for util-layer portability code and QA gates (`check`, `check-fuzzer`, `cppcheck`, `splint`, `pvs-studio`).
- **Risks:** Very large generated dependency tail is easy to desync if `depend` isn’t refreshed; cross-compile gating skips runtime tests; feature toggles can silently change linked digest/random backends.
- **Study notes:** Track which `@...@` substitutions select backend objects (`@DIGEST@`, `@COMMON_OBJS@`) to understand platform-specific runtime behavior.

## `sources/base-system/sudo/lib/util/aix.c`
- **Purpose:** AIX-specific prep helpers: user resource limits, auth registry switching/restoration, and `usrinfo` setup before running as target user.
- **Important symbols/config:** `aix_limits[]`, `aix_setlimits`, `aix_getauthregistry_v1`, `aix_setauthdb_v2`, `aix_restoreauthdb_v1`, `aix_prep_user_v1`; gated by `HAVE_GETUSERATTR` / `HAVE_SETAUTHDB`.
- **Dependencies:** AIX APIs (`getuserattr`, `setuserdb`, `setauthdb`, `usrinfo`, `setrlimit64`), sudo debug/warn wrappers.
- **Integration role:** Platform hook that normalizes account DB/auth source and RLIMIT state so sudo policy/session behavior matches AIX account configuration.
- **Risks:** Global `old_registry` process state; registry/limit calls intentionally preserve `errno`, so failures can be easy to miss by callers; relies on euid 0 for limit application.
- **Study notes:** Check call sites of `aix_prep_user_*` for expected failure handling since several helpers are “best effort” semantics.

## `sources/base-system/sudo/lib/util/arc4random.c`
- **Purpose:** Fallback ChaCha-based CSPRNG implementation when system `arc4random` is absent.
- **Important symbols/config:** `sudo_arc4random`, `sudo_arc4random_buf`, `_rs_stir/_rs_rekey/_rs_random_*`, reseed budget `rs_count=1600000`, keystream buffer `RSBUFSZ`.
- **Dependencies:** `getentropy`, `explicit_bzero`, local `chacha_private.h`; compiled only under `!HAVE_ARC4RANDOM`.
- **Integration role:** Supplies core randomness primitive used by util APIs needing secure random bytes/words.
- **Risks:** Marked non-thread-safe (`_ARC4_LOCK` no-op); fork-awareness via PID check is present but concurrent use assumptions are strict.
- **Study notes:** Rekey path enforces backtracking resistance by immediate state refresh and zeroing consumed keystream.

## `sources/base-system/sudo/lib/util/arc4random_buf.c`
- **Purpose:** Compatibility `sudo_arc4random_buf` built from repeated `arc4random()` calls if no native `arc4random_buf`.
- **Important symbols/config:** `sudo_arc4random_buf`, `minimum(n,4)`, `FALLTHROUGH` switch unpacking.
- **Dependencies:** libc `arc4random`, stdint; gated by `!HAVE_ARC4RANDOM_BUF`.
- **Integration role:** Uniform byte-buffer RNG API for callers regardless of libc feature set.
- **Risks:** Byte extraction order is explicit and stable but depends on `arc4random()` quality/availability.
- **Study notes:** This is a thin adapter, not its own entropy source.

## `sources/base-system/sudo/lib/util/arc4random_uniform.c`
- **Purpose:** Bias-free bounded random integer generation (`[0, upper_bound)`).
- **Important symbols/config:** `sudo_arc4random_uniform`, `min = -upper_bound % upper_bound`, rejection loop.
- **Dependencies:** `arc4random`, stdint; gated by `!HAVE_ARC4RANDOM_UNIFORM`.
- **Integration role:** Safe helper for random indexing/selection without modulo bias.
- **Risks:** Potential unbounded loop in theory (expected short in practice).
- **Study notes:** Uses standard rejection-sampling proof condition.

## `sources/base-system/sudo/lib/util/b64_decode.c`
- **Purpose:** Base64 decode into caller-provided output buffer.
- **Important symbols/config:** `base64dec_tab[256]`, `sudo_base64_decode_v1`.
- **Dependencies:** sudo debug/util headers; no external libs.
- **Integration role:** Utility codec for config/protocol parsing where binary payloads are represented as base64.
- **Risks:** Returns `(size_t)-1` for invalid input or insufficient output space; callers must treat that as failure sentinel.
- **Study notes:** Stops on `'\0'` or `'='`; strict character validation via lookup table.

## `sources/base-system/sudo/lib/util/b64_encode.c`
- **Purpose:** Base64 encode with padding and NUL-terminated output.
- **Important symbols/config:** `base64enc_tab`, `sudo_base64_encode_v1`.
- **Dependencies:** sudo debug/util headers.
- **Integration role:** Companion encoder for internal data serialization.
- **Risks:** Any truncation is hard-fail (`(size_t)-1`), including no room for trailing NUL.
- **Study notes:** Output length is encoded-bytes count (excluding NUL).

## `sources/base-system/sudo/lib/util/basename.c`
- **Purpose:** GNU-like basename helper that does not mutate input.
- **Important symbols/config:** `sudo_basename_v1`.
- **Dependencies:** `strrchr`; util headers.
- **Integration role:** Shared pathname parsing helper across util/policy code.
- **Risks:** Returns pointer into original string; caller must not free/modify assuming ownership.
- **Study notes:** For trailing slash, behavior follows stated comment (empty string after final `/`).

## `sources/base-system/sudo/lib/util/cfmakeraw.c`
- **Purpose:** Fallback/portable raw terminal mode setter.
- **Important symbols/config:** `sudo_cfmakeraw`, bitmask `CLR/SET`, compatibility defines for missing termios flags.
- **Dependencies:** `<termios.h>`, sudo compatibility macros.
- **Integration role:** Terminal handling support for PTY/session I/O paths.
- **Risks:** Depends on platform termios semantics; missing flags mapped to zero can produce slightly different behavior by OS.
- **Study notes:** Mirrors BSD `cfmakeraw` pattern with explicit `VMIN/VTIME`.

## `sources/base-system/sudo/lib/util/chacha_private.h`
- **Purpose:** Embedded ChaCha core implementation/header used by RNG fallback.
- **Important symbols/config:** `chacha_ctx`, `chacha_keysetup`, `chacha_ivsetup`, `chacha_encrypt_bytes`, quarter-round macros.
- **Dependencies:** None external; pure local crypto primitive.
- **Integration role:** Cryptographic engine behind `arc4random.c` fallback.
- **Risks:** Private header with static functions/macros; misuse outside intended build unit could duplicate code/state assumptions.
- **Study notes:** Built in keystream mode when `KEYSTREAM_ONLY` is defined by includer.

## `sources/base-system/sudo/lib/util/closefrom.c`
- **Purpose:** Portable `closefrom(lowfd)` implementation with multiple fast paths and fallback loop.
- **Important symbols/config:** `sudo_closefrom`, `closefrom_fallback`, macOS `closefrom_close` uses `FD_CLOEXEC` workaround.
- **Dependencies:** platform-specific APIs (`F_CLOSEM`, `close_range`, `proc_pidinfo`, `/proc/self/fd`, `pstat_getproc`), `sudo_strtonum`.
- **Integration role:** Critical descriptor hygiene during exec/session transitions.
- **Risks:** Fallback bounded by `_SC_OPEN_MAX` may miss descriptors beyond soft limit; platform behavior differences (close vs cloexec on macOS).
- **Study notes:** Strong portability layering; read in order of fast-path probes to understand runtime selection.

## `sources/base-system/sudo/lib/util/digest.c`
- **Purpose:** Built-in SHA-2 digest abstraction backend.
- **Important symbols/config:** `struct digest_function digest_functions[]`, `sudo_digest_*_v1/v2`, mapping by enum index.
- **Dependencies:** system `sha2.h` or compat `sha2.h`; sudo digest API headers.
- **Integration role:** Default digest provider when external crypto backends are not selected.
- **Risks:** Digest type mapping is index-based; mismatch with enum definitions would break behavior.
- **Study notes:** `getlen_v2` returns `size_t`/0 on invalid; `_v1` compatibility returns `int`/-1.

## `sources/base-system/sudo/lib/util/digest_gcrypt.c`
- **Purpose:** libgcrypt-backed implementation of same sudo digest API.
- **Important symbols/config:** `sudo_digest_type_to_gcry`, one-time `gcry_check_version`, `gcry_md_*` lifecycle.
- **Dependencies:** `libgcrypt` (`>=1.3.0`), stdbool, sudo digest/debug layers.
- **Integration role:** Alternative digest backend selected at build/config time.
- **Risks:** Global static `initialized` is not synchronized (assumes sudo process model); backend availability/version failure returns NULL early.
- **Study notes:** Keeps API parity with built-in/OpenSSL variants for interchangeable linking.

## `sources/base-system/sudo/lib/util/digest_openssl.c`
- **Purpose:** OpenSSL EVP-backed digest implementation for SHA-2 family.
- **Important symbols/config:** `sudo_digest_type_to_md`, `EVP_MD_CTX` lifecycle, `sudo_digest_*` API.
- **Dependencies:** OpenSSL EVP (or wolfSSL compatibility include path).
- **Integration role:** Another pluggable digest backend with same public util interface.
- **Risks:** Relies on EVP init/update/final success; many calls ignore boolean returns after init path.
- **Study notes:** Reset path recreates digest state with stored `EVP_MD *`.

## `sources/base-system/sudo/lib/util/dotdot.c`
- **Purpose:** Detect path traversal segment `..` as full path component.
- **Important symbols/config:** `sudo_contains_dot_dot_v1`.
- **Dependencies:** stdbool/string; sudo debug/util headers.
- **Integration role:** Lightweight validation helper for path safety checks.
- **Risks:** Only checks `/` separators and exact `..` components; does not canonicalize paths.
- **Study notes:** New 2025 utility; intended as fast prefilter, not full path normalization.

## `sources/base-system/sudo/lib/util/dup3.c`
- **Purpose:** Emulate `dup3` where absent.
- **Important symbols/config:** `sudo_dup3`, `dup2` + `fcntl` handling for `O_NONBLOCK`/`O_CLOEXEC`.
- **Dependencies:** fcntl/unistd; `ISSET/SET/CLR` macros.
- **Integration role:** FD duplication primitive for portable event/process code.
- **Risks:** On post-dup flag-setting failure it closes `newd`, which may differ from native edge semantics in some error interleavings.
- **Study notes:** Validates `oldd != newd` with `EINVAL`, matching expected `dup3` contract.

## `sources/base-system/sudo/lib/util/event.c`
- **Purpose:** Core event-loop framework (registration, dispatch, timeouts, signal integration, loop control).
- **Important symbols/config:** `sudo_event_base`, queues (`events/timeouts/active/signals`), `sudo_ev_add/del/loop`, signal pipe + `sudo_ev_handler`, default base globals.
- **Dependencies:** backend hooks (`sudo_ev_*_impl`), time helpers, queue macros, signal APIs.
- **Integration role:** Shared async substrate used by components needing IO/signal/time multiplexing.
- **Risks:** Global `signal_base` means one active signal-routing base expectation; callback can mutate/free events so ordering rules are delicate.
- **Study notes:** Signal handling is split: async handler only marks/writes pipe; actual activation runs in safe context.

## `sources/base-system/sudo/lib/util/event_poll.c`
- **Purpose:** `poll/ppoll` backend implementation for the generic event core.
- **Important symbols/config:** `pfds` dynamic array, `pfd_free/pfd_high`, `sudo_ev_scan_impl` mapping `POLL*` -> `SUDO_EV_*`.
- **Dependencies:** `poll`/`ppoll`, RLIMIT_NOFILE, reallocarray.
- **Integration role:** Selected backend on platforms preferring/using poll semantics.
- **Risks:** FD-cap growth bounded by soft RLIMIT; exhaustion returns errors that higher layers must handle.
- **Study notes:** Timeout is computed from earliest event in sorted timeout queue.

## `sources/base-system/sudo/lib/util/event_select.c`
- **Purpose:** `select/pselect` backend for event core.
- **Important symbols/config:** dynamic `fd_set` bitmask buffers, `highfd/maxfd`, copy-in/copy-out sets for destructive `select`.
- **Dependencies:** select APIs, `howmany`, reallocarray.
- **Integration role:** Fallback backend where poll-style APIs are unavailable or not selected.
- **Risks:** `select` scaling and fd-set resizing complexity; high-fd maintenance correctness is critical.
- **Study notes:** Handles timeout and nonblock semantics parallel to poll backend for backend interchangeability.

## `sources/base-system/sudo/lib/util/explicit_bzero.c`
- **Purpose:** Secure memory wipe abstraction with best available platform primitive.
- **Important symbols/config:** `sudo_explicit_bzero` variants (`explicit_memset`, `memset_explicit`, `memset_s`, volatile `bzero`, volatile byte loop).
- **Dependencies:** libc string functions and feature probes.
- **Integration role:** Used by crypto/random/sensitive-data cleanup paths.
- **Risks:** Security depends on compiler/platform honoring chosen anti-optimization strategy.
- **Study notes:** Priority order reflects modern secure APIs first, conservative fallbacks last.

## `sources/base-system/sudo/lib/util/fatal.c`
- **Purpose:** Warning/fatal reporting framework with callback cleanup, optional conversation API, and locale switching hooks.
- **Important symbols/config:** `sudo_fatal*`, `sudo_warn*`, `sudo_gai_*`, callback SLIST, `sudo_warn_set_conversation_v1`, `sudo_warn_set_locale_func_v1`.
- **Dependencies:** stdio/errno/gettext/plugin conversation interface, terminal raw-mode check.
- **Integration role:** Centralized user-visible error path and fatal cleanup mechanism across sudo components/plugins.
- **Risks:** Fatal callbacks run at process-termination path; callback side effects/order matter; uses global function pointers.
- **Study notes:** Preserves `errno` through warning emission; supports both stderr and plugin conversation channel.

## `sources/base-system/sudo/lib/util/fchmodat.c`
- **Purpose:** Fallback `fchmodat` implementation.
- **Important symbols/config:** `sudo_fchmodat`, `AT_SYMLINK_NOFOLLOW` rejection (`ENOTSUP`), cwd save/restore with `open(".")` + `fchdir`.
- **Dependencies:** chmod/fchdir/open.
- **Integration role:** Portable file-mode operations relative to directory fds.
- **Risks:** CWD-changing strategy is process-global and fragile under concurrent threads/signals.
- **Study notes:** Explicit comment notes no `O_PATH` reliance for older kernels.

## `sources/base-system/sudo/lib/util/fchownat.c`
- **Purpose:** Fallback `fchownat` implementation.
- **Important symbols/config:** `sudo_fchownat`, `AT_FDCWD` fast path, `AT_SYMLINK_NOFOLLOW` chooses `lchown`.
- **Dependencies:** chown/lchown/open/fchdir.
- **Integration role:** Directory-fd-relative ownership changes on older systems.
- **Risks:** Same cwd-switch concurrency caveat as other `*at` fallbacks.
- **Study notes:** Restores cwd and returns failure if restore fails.

## `sources/base-system/sudo/lib/util/fnmatch.c`
- **Purpose:** Portable `fnmatch` implementation (when missing) with POSIX-like semantics plus BSD extensions.
- **Important symbols/config:** `sudo_fnmatch`, `fnmatch_ch`, `classmatch`, flags (`FNM_PATHNAME`, `FNM_PERIOD`, `FNM_CASEFOLD`, `FNM_LEADING_DIR`, escapes).
- **Dependencies:** `compat/charclass.h`, `compat/fnmatch.h`, ctype/string.
- **Integration role:** Pattern matching utility likely used in policy/path matching logic.
- **Risks:** File comments explicitly note limited multibyte/locale correctness; complex wildcard backtracking logic is bug-prone.
- **Study notes:** Character classes and bracket/range parsing behavior is richly documented in-header; read comments before modifying.

## `sources/base-system/sudo/lib/util/freezero.c`
- **Purpose:** Fallback `freezero`: wipe then free.
- **Important symbols/config:** `sudo_freezero`, calls `explicit_bzero`.
- **Dependencies:** explicit_bzero + libc free.
- **Integration role:** Sensitive memory lifecycle helper.
- **Risks:** Caller must pass correct size `n`; wrong size weakens clearing guarantees.
- **Study notes:** Very small wrapper; security properties inherit from `explicit_bzero` backend.

## `sources/base-system/sudo/lib/util/fstatat.c`
- **Purpose:** Fallback `fstatat` implementation.
- **Important symbols/config:** `sudo_fstatat`, chooses `stat`/`lstat` by `AT_SYMLINK_NOFOLLOW`, cwd save/restore.
- **Dependencies:** stat/lstat/open/fchdir.
- **Integration role:** Portable metadata queries relative to directory fds.
- **Risks:** Process cwd mutation approach has same thread-safety caveat.
- **Study notes:** Mirrors structure of other `*at` fallbacks for consistency.

## `sources/base-system/sudo/lib/util/getaddrinfo.c`
- **Purpose:** Full replacement for missing `getaddrinfo` with IPv4-only support and matching helper APIs (`gai_strerror`, `freeaddrinfo`).
- **Important symbols/config:** `sudo_getaddrinfo`, `gai_service`, `gai_lookup`, `gai_addrinfo_new`, `AI_INTERNAL_ALL`, `gai_errors[]`.
- **Dependencies:** legacy resolver APIs (`gethostbyname`, `getservbyname`), inet helpers, compat header.
- **Integration role:** Gives callers a unified address-resolution API on older platforms.
- **Risks:** Explicit limitations: no IPv6, not thread-safe, simplified protocol/socket handling; behavior divergence vs modern system `getaddrinfo`.
- **Study notes:** Comments candidly document constraints; useful to treat as compatibility shim, not feature-complete resolver.

## `sources/base-system/sudo/lib/util/getdelim.c`
- **Purpose:** Fallback `getdelim` implementation with dynamic buffer growth.
- **Important symbols/config:** `sudo_getdelim`, initial `LINE_MAX` allocation, doubling via `reallocarray`, pushback on error with `ungetc`.
- **Dependencies:** stdio/memory functions; guarded by `!HAVE_GETDELIM`.
- **Integration role:** Standardized line/field reading helper for parsers across platforms.
- **Risks:** Error path attempts to restore stream state but may not fully recover if `ungetc` fails repeatedly.
- **Study notes:** Returns `-1` on failure and never returns length 0, matching stated contract expectations.

