# Research: sources/security/openssl/ssl/rio/poll_immediate.c

Source group: `group-027076-fa284343fcef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/ssl/rio/build.info`
- **Purpose**: Build manifest for RIO polling pieces in `libssl`.
- **Important symbols/configuration**:
  - `$LIBSSL=../../libssl`
  - Always compiles `poll_immediate.c`.
  - Conditionally compiles `rio_notifier.c` and `poll_builder.c` only when `quic` is enabled (`IF[{- !$disabled{quic} -}]`).
- **Dependencies**: OpenSSL build-system conditionals and QUIC feature flag.
- **Integration role**: Ensures generic `SSL_poll` entrypoint is present, while QUIC-specific blocking/notifier backend is excluded in `no-quic` builds.
- **Risks**: Feature skew between QUIC and non-QUIC builds; code paths may be less tested when QUIC is disabled.
- **Study notes**: Confirm whether `SSL_poll` behavior degrades gracefully without QUIC helper objects (it compiles, but with limited functionality).

---

### FILE: `sources/security/openssl/ssl/rio/poll_builder.c`
- **Purpose**: Implements a small abstraction for OS polling (`select` or `poll`) used by RIO immediate-mode blocking.
- **Important symbols/configuration**:
  - `ossl_rio_poll_builder_init/cleanup/add_fd/poll`.
  - Compile-time split by `RIO_POLL_METHOD` (`NONE`, `SELECT`, `POLL`).
  - `rpb_ensure_alloc()` grows pollfd storage safely using `safe_mul_size_t`.
- **Dependencies**:
  - `poll_builder.h`, `poll_method.h`, `internal/time.h`, `internal/safe_math.h`.
  - OS socket APIs (`select`, `poll`, fd sets, `POLLIN/POLLOUT`), OpenSSL allocators.
- **Integration role**: Receives translated readiness interests from QUIC/SSL layer and performs the actual blocking wait with EINTR retry.
- **Risks**:
  - No readiness readback API yet (by design); callers must re-read state elsewhere.
  - `select` path constrained by `FD_SETSIZE` on non-Windows.
  - Potential large-fd scaling/heap growth pressure in `poll` mode.
- **Study notes**: Check whether timeout conversion (`deadline` -> ms/timeval) handles edge precision consistently across platforms.

---

### FILE: `sources/security/openssl/ssl/rio/poll_builder.h`
- **Purpose**: Declares `RIO_POLL_BUILDER` and API for immediate-mode polling.
- **Important symbols/configuration**:
  - `RIO_POLL_BUILDER` layout changes by `RIO_POLL_METHOD`.
  - Stack optimization in poll mode: `RIO_NUM_STACK_PFDS = 32`.
  - Public functions: init, cleanup, add fd, poll.
  - Explicit TODO: no reverse readout of per-fd readiness yet.
- **Dependencies**: `poll_method.h`, `internal/time.h`, platform socket types (`fd_set`, `pollfd`).
- **Integration role**: Contract between higher-level `SSL_poll` translation logic and low-level OS wait primitives.
- **Risks**: API shape may force extra readout passes until reverse-translation is added.
- **Study notes**: Track future API changes around the TODO; that is likely where performance improvements will land.

---

### FILE: `sources/security/openssl/ssl/rio/poll_immediate.c`
- **Purpose**: Implements `SSL_poll` immediate-mode behavior, currently centered on QUIC SSL objects.
- **Important symbols/configuration**:
  - Macros: `ITEM_N`, `FAIL_FROM`, `FAIL_ITEM` for stride-based item handling and error marking.
  - Core flow:
    - `poll_readout()` checks current readiness (`ossl_quic_conn_poll_events`).
    - `poll_block()` translates objects to OS fds, enters QUIC blocking bookkeeping, blocks via `RIO_POLL_BUILDER`, then re-readout loop.
  - QUIC-specific helpers:
    - `poll_translate_ssl_quic()`
    - `postpoll_translation_cleanup_*()`
  - Flags: `SSL_POLL_FLAG_NO_HANDLE_EVENTS` affects initial readout tick behavior.
- **Dependencies**:
  - Internal QUIC APIs (`internal/quic_ssl.h`, `quic_reactor_wait_ctx`).
  - OpenSSL error subsystem.
  - `poll_builder` abstraction and notifier fd from QUIC domain.
- **Integration role**: Bridge from abstract `SSL_POLL_ITEM` descriptors to actual thread-safe blocking semantics for QUIC readiness.
- **Risks**:
  - Non-QUIC descriptors (`SOCK_FD`, unknown types) explicitly unsupported and error out.
  - Correctness depends on enter/leave blocking-section pairing; cleanup paths are careful but subtle.
  - Race-sensitive design around notifier registration and second readiness check; regressions here would cause missed wakeups.
- **Study notes**: Validate lifecycle around `abort_blocking` and notifier cleanup on all failure paths; this is the highest-concurrency-risk area.

---

### FILE: `sources/security/openssl/ssl/rio/poll_method.h`
- **Purpose**: Chooses compile-time polling backend.
- **Important symbols/configuration**:
  - `RIO_POLL_METHOD_SELECT`, `RIO_POLL_METHOD_POLL`, `RIO_POLL_METHOD_NONE`.
  - Default selection:
    - UEFI -> `NONE`
    - non-Windows + `POLLIN` defined -> `POLL`
    - otherwise -> `SELECT`
- **Dependencies**: `internal/common.h`, `internal/sockets.h`, platform feature macros.
- **Integration role**: Central switch controlling `poll_builder` struct layout and implementation path.
- **Risks**: Macro-based auto-detection can produce platform-specific behavior differences not obvious to callers.
- **Study notes**: For portability debugging, inspect the effective `RIO_POLL_METHOD` early in build logs/preprocessed output.

---

### FILE: `sources/security/openssl/ssl/rio/rio_notifier.c`
- **Purpose**: Implements a wakeup notifier (read/write fd pair) for cross-thread wake signaling during blocking waits.
- **Important symbols/configuration**:
  - `ossl_rio_notifier_init/cleanup/signal/unsignal`.
  - Two notifier strategies:
    - `RIO_NOTIFIER_METHOD_SOCKET`: manual loopback TCP pair (needed esp. on Windows).
    - `RIO_NOTIFIER_METHOD_SOCKETPAIR`: uses `socketpair`.
  - Windows-specific WSA lifecycle with refcounted `WSAStartup/WSACleanup`.
  - Safety knobs: CLOEXEC, nonblocking sockets, TCP_NODELAY on writer side.
- **Dependencies**:
  - `internal/sockets.h`, BIO socket helpers, error reporting, thread once/locks.
  - OS networking APIs (`bind/listen/connect/accept` or `socketpair`).
- **Integration role**: Provides fd that becomes readable when signaled, allowing `select/poll` waits to wake even if network fd readiness does not change.
- **Risks**:
  - Complex Windows startup/refcount path can leak/misorder cleanup if misused externally.
  - Loopback accept/connect sanity checks are critical; any bypass could signal wrong peer.
  - `signal()` intentionally ignores full-buffer condition; relies on level-trigger wake semantics.
- **Study notes**: Audit notifier method selection (`RIO_NOTIFIER_METHOD`) and confirm it matches platform poll backend expectations in production builds.

