# Research: sources/base-system/curl/lib/setup-os400.h

Source group: `group-001343-ad31a2c7fda0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/lib/rtsp.c`
- **Purpose:** Implements libcurl’s RTSP protocol handler, including request construction, RTSP header validation, and interleaved RTP-over-RTSP parsing/dispatch.
- **Key symbols/config:** `struct RTSP` (CSeq tracking), `struct rtsp_conn` (RTP parser state + dynbuf), parser states `RTP_PARSE_*`, meta keys `CURL_META_RTSP_EASY` / `CURL_META_RTSP_CONN`, `MAX_RTP_BUFFERSIZE`.
- **Dependencies:** Heavily reuses HTTP machinery (`Curl_http_*`, auth/header helpers), transfer I/O (`Curl_req_send`, `Curl_client_write`, `Curl_creader_set_*`), pollset helpers, dynbuf/string parse utils.
- **Integration role:** Registered via `Curl_protocol_rtsp` vtable; wired into connect/do/done/write paths; reads RTSP options set via `data->set` (`rtspreq`, session/stream/transport strings, RTP callbacks).
- **Risks/edge cases:** Strict CSeq/session checks can fail interop with non-compliant servers; RTP parser must safely handle fragmented/garbage data and channel-mask validation; RECEIVE mode has special completion semantics that can surprise callers.
- **Study notes:** Track flow `rtsp_do()` → `Curl_req_send()` → response path `rtsp_rtp_write_resp()`; understand when body bytes are treated as RTP vs normal body.

## `sources/base-system/curl/lib/rtsp.h`
- **Purpose:** Internal RTSP interface declaration.
- **Key symbols/config:** `Curl_rtsp_parseheader()`, `Curl_protocol_rtsp`; compile-time fallback to `CURLE_NOT_BUILT_IN` under `CURL_DISABLE_RTSP`.
- **Dependencies:** `struct Curl_easy`, `struct Curl_protocol`, core CURL error codes.
- **Integration role:** Shared contract between generic HTTP/transfer parsing and RTSP implementation.
- **Risks/edge cases:** Build-flag gating can change behavior from runtime protocol errors to compile-time unavailability.
- **Study notes:** Small header; most behavior is in `rtsp.c`.

## `sources/base-system/curl/lib/select.c`
- **Purpose:** Cross-platform wait/poll abstraction plus dynamic pollset helpers used by easy/multi state machines.
- **Key symbols/config:** `Curl_socket_check`, `Curl_poll`, `easy_pollset` mutators (`Curl_pollset_change/set/poll/...`), `curl_pollfds` and `Curl_waitfds` aggregators.
- **Dependencies:** `poll`/`select` syscalls, socket macros from `select.h`, timeout helper `curlx_wait_ms`.
- **Integration role:** Central event-wait layer for protocols and connection filters; normalizes readiness/error bits for curl internals.
- **Risks/edge cases:** `select()` fallback has `FD_SETSIZE` limits; Winsock zero-fd behavior requires special handling; memory growth for dynamic pollsets must be checked.
- **Study notes:** Distinguish three levels: raw syscall wrapper (`Curl_poll`), legacy 3-fd check (`Curl_socket_check`), and high-level pollset containers for per-transfer interest sets.

## `sources/base-system/curl/lib/select.h`
- **Purpose:** Public-internal declarations/macros for poll/select compatibility and pollset data structures.
- **Key symbols/config:** fallback `struct pollfd`/`POLL*` defines, `VALID_SOCK`/`VERIFY_SOCK` platform macros, `easy_pollset` API, `CURL_CSELECT_IN2`.
- **Dependencies:** platform headers (`poll.h`, `sys/poll.h`) and curl core types.
- **Integration role:** Shared contract consumed by protocol handlers and transfer engine to express socket interest transitions.
- **Risks/edge cases:** Platform macro differences (Winsock vs POSIX) can alter validation/error behavior.
- **Study notes:** Good anchor for understanding curl’s internal readiness flags and socket validity policy.

## `sources/base-system/curl/lib/sendf.c`
- **Purpose:** Implements client read/write pipelines (stacked readers/writers), including progress accounting, pause/rewind, and data transformations.
- **Key symbols/config:** writer chain (`Curl_cwriter_*`, phases `CURL_CW_*`), reader chain (`Curl_creader_*`, phases `CURL_CR_*`), built-ins `cw_download`, `cw_raw`, `cr_in`, `cr_lc`, `cr_null`, `cr_buf`.
- **Dependencies:** transfer/progress modules, pause/output writers (`cw-out`, `cw-pause`), callbacks from `data->set`.
- **Integration role:** Core I/O middleware between protocol engines and user callbacks; almost every transfer path uses `Curl_client_write`/`Curl_client_read`.
- **Risks/edge cases:** Incorrect callback return handling (pause/abort/oversized read) causes hard failures; rewind/resume logic is subtle for retries and ranged uploads; body-length enforcement can trigger partial/excess errors.
- **Study notes:** Start with stack init (`do_init_writer_stack`, `do_init_reader_stack`) then follow one download (`cw_download_write`) and one upload (`cr_in_read`) end-to-end.

## `sources/base-system/curl/lib/sendf.h`
- **Purpose:** Declares send/receive pipeline interfaces, callback data-type flags, and reader/writer extension APIs.
- **Key symbols/config:** `CLIENTWRITE_*` bitmask contract, `Curl_cwtype`/`Curl_crtype`, phase enums, creation/add/get helpers.
- **Dependencies:** core curl types (`Curl_easy`, callbacks, `curl_off_t`).
- **Integration role:** Extensibility point for protocol/content encoders/decoders and telemetry layers.
- **Risks/edge cases:** Misusing `CLIENTWRITE_*` flag combinations can violate invariants expected by `sendf.c`.
- **Study notes:** Treat as the ABI for internal data-flow plugins.

## `sources/base-system/curl/lib/setopt.c`
- **Purpose:** Main implementation of `curl_easy_setopt` dispatch and option validation/storage.
- **Key symbols/config:** layered handlers (`setopt_long_*`, `setopt_cptr`, `setopt_func`, `setopt_offt`, `setopt_blob`), helpers (`Curl_setstropt`, `Curl_setblobopt`, protocol/auth parsers), top-level `Curl_vsetopt` and `curl_easy_setopt`.
- **Dependencies:** Nearly all subsystems (HTTP/RTSP/proxy/SSL/cookies/HSTS/altsvc/SSH/etc.) through feature-gated blocks.
- **Integration role:** Canonical option-to-state mapping into `data->set` / `data->state`, including immediate side effects (auth reset, SSL conn config refresh, cookie engine init).
- **Risks/edge cases:** Dense feature-flag matrix can cause surprising `CURLE_NOT_BUILT_IN`; pointer-lifetime semantics differ by option (`COPYPOSTFIELDS` vs `POSTFIELDS`); some option combinations implicitly alter method/body behavior.
- **Study notes:** For any option bug, trace: option type class in `Curl_vsetopt` → specific subgroup handler → side effects on `UserDefined` and runtime state.

## `sources/base-system/curl/lib/setopt.h`
- **Purpose:** Internal declarations for setopt helpers and dispatcher.
- **Key symbols/config:** `Curl_setopt_SSLVERSION`, `Curl_setstropt`, `Curl_setblobopt`, `Curl_vsetopt`.
- **Dependencies:** SSL build flags and core curl types.
- **Integration role:** Header bridge for modules invoking internal setopt logic (not only public API entrypoint).
- **Risks/edge cases:** Compile-time SSL gating changes `Curl_setopt_SSLVERSION` behavior to macro fallback.
- **Study notes:** Minimal; behavior details are in `setopt.c`.

## `sources/base-system/curl/lib/setup-os400.h`
- **Purpose:** OS/400 platform adaptation layer (missing constants, libc quirks, API wrappers, symbol remapping).
- **Key symbols/config:** hardcoded `NI_MAXHOST/NI_MAXSERV`, `isatty` override, `puts` workaround, wrapper remaps for `getaddrinfo/getnameinfo`, GSSAPI, LDAP, socket functions.
- **Dependencies:** OS/400-specific headers (`gskssl.h`, `qsoasync.h`, etc.) and wrapper implementations elsewhere.
- **Integration role:** Makes generic curl code compile/run with ASCII-oriented wrappers and platform-specific ABI expectations.
- **Risks/edge cases:** Macro remapping is invasive; wrapper mismatch can break networking/auth subtly.
- **Study notes:** Validate corresponding wrapper function definitions when debugging OS/400-only failures.

## `sources/base-system/curl/lib/setup-vms.h`
- **Purpose:** VMS compatibility shim for environment/user APIs, path translation, and uppercase symbol remapping (OpenSSL/Kerberos/system services).
- **Key symbols/config:** `vms_getenv`, `vms_getpwuid`, `vms_translate_path`, large macro map from lowercase crypto/GSS names to uppercase VMS symbols.
- **Dependencies:** DEC C runtime behavior, VMS-specific toolchain macros, OpenSSL/Kerberos ports.
- **Integration role:** Normalizes runtime behavior and linker symbol resolution on VMS/VAX targets.
- **Risks/edge cases:** Heavy macro rewriting can hide source-level intent; path translation/pointer-size branches are fragile across compiler modes.
- **Study notes:** If VMS build/link issues appear, inspect this header first for symbol-case and pointer-size conditionals.

## `sources/base-system/curl/lib/setup-win32.h`
- **Purpose:** Windows-family socket stack and include setup (Winsock/Watt-32/lwIP) plus baseline Win32 version constants.
- **Key symbols/config:** `USE_WINSOCK`, stack-selection branches (`USE_WATT32`, `USE_LWIPSOCK`, `_WIN32`), Windows include guards, `_WIN32_WINNT_*` defines.
- **Dependencies:** platform SDK headers and chosen TCP/IP backend.
- **Integration role:** Establishes foundational network/types environment before wider curl compilation.
- **Risks/edge cases:** Wrong stack branch or inconsistent UNICODE macros can hard-fail build; header include ordering is strict.
- **Study notes:** Important for diagnosing Windows compile configuration problems, less for runtime protocol logic.

## `sources/base-system/curl/lib/sha256.c`
- **Purpose:** Provides SHA-256 and HMAC-SHA256 backend abstraction with multiple crypto implementations and a built-in fallback.
- **Key symbols/config:** backend-specific `my_sha256_*`, `my_sha256_ctx`, exported `Curl_sha256it`, `Curl_HMAC_SHA256`; backend priority order documented in-file.
- **Dependencies:** conditional on SSL/crypto backends (`OpenSSL`, `wolfSSL`, `GnuTLS/nettle`, `mbedTLS/PSA`, `CommonCrypto`, `WinCrypt`) or internal fallback.
- **Integration role:** Used by features requiring SHA-256 (AWS signing, digest auth, SSH/SSL related paths per build flags).
- **Risks/edge cases:** Backend selection with multiple enabled providers depends on preprocessor order; fallback implementation correctness/performance matters when no crypto lib exists.
- **Study notes:** The explicit backend ordering comment is important for reproducibility across multi-backend builds.

## `sources/base-system/curl/lib/sigpipe.h`
- **Purpose:** Encapsulates temporary SIGPIPE ignore/restore behavior around libcurl internals.
- **Key symbols/config:** `struct Curl_sigpipe_ctx`, `sigpipe_init/ignore/restore/apply`; no-op macro fallbacks when unavailable or unnecessary (`USE_SO_NOSIGPIPE`).
- **Dependencies:** `sigaction` and `Curl_easy` option `no_signal`.
- **Integration role:** Prevents process-killing SIGPIPE during socket writes while respecting caller signal preferences.
- **Risks/edge cases:** Must pair ignore/restore correctly; signal-state manipulation can be sensitive in multi-threaded/process-wide contexts.
- **Study notes:** Understand this when investigating unexpected signal behavior or `CURLOPT_NOSIGNAL` effects.

## `sources/base-system/curl/lib/slist.c`
- **Purpose:** Implements singly linked list utilities for `curl_slist` (append, duplicate, free).
- **Key symbols/config:** `Curl_slist_append_nodup`, `curl_slist_append`, `Curl_slist_duplicate`, `curl_slist_free_all`.
- **Dependencies:** curl memory helpers (`curlx_malloc/strdup/free`).
- **Integration role:** Core container used widely for headers, resolve entries, command lists, etc.
- **Risks/edge cases:** Ownership rules differ (`_nodup` takes ownership); append is O(n) per insertion due to tail scan.
- **Study notes:** Callers must preserve returned head pointer and handle NULL on allocation failure.

## `sources/base-system/curl/lib/slist.h`
- **Purpose:** Internal declarations for non-public `slist` helpers.
- **Key symbols/config:** `Curl_slist_duplicate`, `Curl_slist_append_nodup`.
- **Dependencies:** `struct curl_slist` from public curl headers.
- **Integration role:** Lets internal modules use duplication and ownership-taking append patterns.
- **Risks/edge cases:** Misunderstanding `_nodup` ownership can cause leaks/double-frees.
- **Study notes:** Small helper header; behavior specifics are in `slist.c`.

