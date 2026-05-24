# Research: sources/security/openssl/apps/lib/vms_decc_argv.c

Source group: `group-026802-613b2afff8b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/apps/lib/s_cb.c`
- **Purpose:** Shared SSL/TLS app support for `s_client`, `s_server`, `s_time`: cert/key setup, verify callbacks, handshake/message tracing, extension logging, cookie generation, summary output, CRL/store wiring, security callback debug, keylog support, and extended multi-cert selection.
- **Important symbols/config:**
  - Global state: `verify_args`, `bio_keylog`, `cookie_secret`/`cookie_initialized` (`#ifndef OPENSSL_NO_SOCK`).
  - Core callbacks: `verify_callback`, `msg_cb`, `tlsext_cb`, `apps_ssl_info_callback`, `keylog_callback`, `security_callback_debug`, DTLS cookie callbacks.
  - Extended cert path: `SSL_EXCERT`, `args_excert`, `load_excert`, `set_cert_cb`.
  - Compile gates: `OPENSSL_NO_EC`, `OPENSSL_NO_SOCK`, `OPENSSL_NO_DH`, `OPENSSL_NO_ECH`.
- **Dependencies:** OpenSSL SSL/X509/EVP/BIO APIs, app-layer helpers from `apps.h`/`s_apps.h`, and `ourpeer` from socket layer.
- **Integration role:** Central observability and policy glue for command-line TLS tools; consumes runtime options and emits diagnostic output.
- **Risks:** Heavy global mutable state (thread-unsuitable), secret leakage via `msg_cb`/`set_keylog_file`, non-obvious return convention in `set_keylog_file` (`0` success, `1` failure), possible verbosity/perf overhead in debug paths.
- **Study notes:** Track who sets `verify_args`; follow CLI options that enable `msg_cb`, `tlsext_cb`, `ssl_ctx_security_debug`, and keylog output.

### `sources/security/openssl/apps/lib/s_socket.c`
- **Purpose:** Shared socket lifecycle helpers for TLS apps: outbound connect (`init_client`), server listen/accept loop (`do_server`), accept reporting, peer-address extraction, and SSL shutdown handling.
- **Important symbols/config:**
  - Global `BIO_ADDR *ourpeer` (used by DTLS cookie logic in `s_cb.c`).
  - `init_client(...)`: address resolution, optional bind, TFO/SCTP setup, optional deferred connect.
  - `do_server(...)`: bind/listen, accept loop with callback dispatch, graceful close behavior and alert-drain workaround.
  - `do_ssl_shutdown(...)`: unidirectional shutdown with busy retry.
  - Compile gates: `OPENSSL_NO_SOCK`, `OPENSSL_NO_SCTP`, `AF_INET6`, `AF_UNIX`.
- **Dependencies:** OpenSSL BIO socket abstraction (`BIO_lookup_ex`, `BIO_connect`, `BIO_listen`, etc.), OS sockets/select APIs.
- **Integration role:** Network transport backbone for `s_client`/`s_server`; exports peer info consumed elsewhere.
- **Risks:** Global `ourpeer` is process-wide, busy-wait behavior in shutdown, fixed half-second drain heuristic may be environment-sensitive, complex multi-family fallback paths.
- **Study notes:** Validate callback contracts (`do_server_cb`) and how `naccept`/TFO modes are used by each app command.

### `sources/security/openssl/apps/lib/tlssrp_depr.c`
- **Purpose:** Backward-compatibility wrapper for deprecated TLS-SRP features in app tools and ciphers.
- **Important symbols/config:**
  - Client setup: `set_up_srp_arg`, `ssl_give_srp_client_pwd_cb`, optional deep param verification via `ssl_srp_verify_param_cb`.
  - Server setup: `set_up_srp_verifier_file`, `ssl_srp_server_param_cb`, async-like user lookup flow (`lookup_srp_user`).
  - Cleanup: `cleanup_srp`, `set_up_dummy_srp`.
  - `OPENSSL_SUPPRESS_DEPRECATED` explicitly enables deprecated API use.
- **Dependencies:** Deprecated SRP APIs (`openssl/srp.h`), app password callback/UI plumbing, shared `verify_callback`.
- **Integration role:** Isolates SRP legacy handling so main app code can keep compiling while SRP deprecation proceeds.
- **Risks:** Deprecated surface area, custom/optional prime checks are CPU-expensive, verifier-file flow has async statefulness (`login`/`user`) that can be misused.
- **Study notes:** Confirm where SRP CLI options still map into this module and whether build profiles disable SRP entirely.

### `sources/security/openssl/apps/lib/vms_decc_argv.c`
- **Purpose:** VMS-specific safe duplication/normalization of `argv` for portability and termination correctness.
- **Important symbols/config:**
  - Global `char **newargv`.
  - `copy_argv(...)` allocates `count+1`, copies pointers, enforces trailing `NULL`, updates `argc`.
  - `cleanup_argv()` registered once via `OPENSSL_atexit`.
- **Dependencies:** `OPENSSL_malloc_array`, `OPENSSL_free`, `platform.h` contract for `copy_argv`.
- **Integration role:** Platform shim used during app startup argument handling on VMS.
- **Risks:** Global singleton state (not reentrant/thread-friendly), shallow copy of argument strings (pointer lifetime tied to original storage).
- **Study notes:** Check call sites to ensure no expectation of deep-copy semantics for argument strings.

### `sources/security/openssl/apps/lib/vms_term_sock.c`
- **Purpose:** VMS-only bridge that turns asynchronous terminal input into socket-readable data using a local socket pair.
- **Important symbols/config:**
  - `TerminalSocket(TERM_SOCK_CREATE/DELETE, ...)` public control API.
  - Internals: `CreateSocketPair`, AST callbacks `TerminalDeviceAst` and `SocketPairTimeoutAst`.
  - Uses VMS system services (`sys$qio`, `sys$assign`, `sys$setimr`, `sys$synch`, etc.).
  - Timeout constant: `SOCKET_PAIR_TIMEOUT_VALUE` (20s).
- **Dependencies:** VMS runtime/syscall ecosystem, TCPIP device channels, low-level socket APIs.
- **Integration role:** Compatibility plumbing for event loops expecting socket FDs rather than raw terminal device I/O.
- **Risks:** Heavy global state, AST concurrency complexity, manual buffer handling (`strcat` after async read), timeout/cancel error paths are intricate.
- **Study notes:** Verify `vms_term_sock.h` API expectations and any consumers that depend on specific newline behavior.

### `sources/security/openssl/apps/lib/win32_init.c`
- **Purpose:** Windows UTF-8 argv normalization and wildcard expansion from `GetCommandLineW`, gated by env var.
- **Important symbols/config:**
  - Active only when `CP_UTF8` is defined.
  - Entry: `win32_utf8argv(int *argc, char **argv[])`.
  - Behavior gate: requires `OPENSSL_WIN32_UTF8` env var.
  - Helpers: `validate_argv` (chunked realloc), `process_glob` (non-recursive filename-part globbing), `cleanup` (restore console code page + free memory).
- **Dependencies:** Win32 APIs (`GetCommandLineW`, `WideCharToMultiByte`, `FindFirstFileW`, console CP APIs), C runtime allocation/atexit.
- **Integration role:** Startup platform shim improving Unicode CLI handling consistency and optional glob expansion.
- **Risks:** Custom command-line parser complexity (quoting/backslash edge cases), global mutable argv buffer, behavior differs from CRT unless env var enabled.
- **Study notes:** Compare resulting argv semantics against CRT parsing for tricky quoting patterns to avoid regressions in command handling.

