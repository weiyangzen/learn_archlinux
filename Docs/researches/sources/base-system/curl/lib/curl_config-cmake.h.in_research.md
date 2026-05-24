# Research: sources/base-system/curl/lib/curl_config-cmake.h.in

Source group: `group-001334-7d945e9f5a36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/lib/conncache.h`
- **Purpose:** Declares connection-pool (`cpool`) lifecycle and lookup/reuse APIs for libcurl connections.
- **Important symbols/config:** `struct cpool`, `Curl_conn_terminate()`, `Curl_cpool_add()`, `Curl_cpool_find()`, limit results `CPOOL_LIMIT_{OK,DEST,TOTAL}`, lock-sensitive callbacks.
- **Dependencies:** Uses `Curl_easy`, `connectdata`, `Curl_hash`, `Curl_share`, and multi/share ownership concepts.
- **Integration role:** Central API boundary used by connection management, reuse, pruning, and shutdown paths.
- **Risks/study notes:** Several APIs require no active `data->conn` and run under pool lock; callback code must avoid re-entrancy/deadlock-prone behavior.

### `sources/base-system/curl/lib/connect.c`
- **Purpose:** Implements connection-time utilities (timeouts, shutdown timers, address formatting, connect-info) and connection filter setup pipeline.
- **Important symbols/config:** `timeleft_now_ms()`, `Curl_shutdown_*`, `Curl_conncontrol()`, `cf_setup_*` state machine (`CF_SETUP_*`), `Curl_conn_setup()`, peer selectors.
- **Dependencies:** `cfilters` stack (`cf-dns`, SOCKS, HTTP proxy, HAProxy, SSL, Happy Eyeballs), multi timers, proxy/SSL feature macros.
- **Integration role:** Builds per-socket filter chains and enforces protocol/proxy/transport wiring before I/O.
- **Risks/study notes:** Stateful `goto connect_sub_chain` logic and conditional filter insertion are order-sensitive; regressions here can break proxy tunneling, TLS layering, or dual-stack behavior.

### `sources/base-system/curl/lib/connect.h`
- **Purpose:** Public internal header for connect/shutdown helpers and connection-filter setup entry points.
- **Important symbols/config:** timeout defaults, `CONNCTRL_*`, `streamclose/connclose/connkeep` debug macros, `Curl_conn_setup()`, peer-selection APIs.
- **Dependencies:** `hostip.h`, timeval types, cfilter type declarations.
- **Integration role:** Contract used across protocol handlers and multi/easy code for connection lifecycle decisions.
- **Risks/study notes:** `Curl_conncontrol()` semantics differ for multiplex vs non-multiplex; callers must choose stream vs connection closure correctly.

### `sources/base-system/curl/lib/content_encoding.c`
- **Purpose:** Implements HTTP content/transfer decoding stack construction and decoder writers (`identity`, `deflate`, `gzip`, `br`, `zstd`, `chunked` transfer decoder integration).
- **Important symbols/config:** `MAX_ENCODE_STACK`, `Curl_get_content_encodings()`, `Curl_build_unencoding_stack()`, deferred `error_writer`, per-library compile guards (`HAVE_LIBZ/BROTLI/ZSTD`).
- **Dependencies:** cwriter framework, zlib/brotli/zstd libs, HTTP settings (`http_transfer_encoding`, `http_te_skip`, `http_ce_skip`).
- **Integration role:** Converts `Content-Encoding`/`Transfer-Encoding` headers into runtime decode chain before body delivery.
- **Risks/study notes:** Strict TE ordering and duplicate `chunked` handling are RFC-sensitive; malformed/unknown encoding paths intentionally defer failure until body processing.

### `sources/base-system/curl/lib/content_encoding.h`
- **Purpose:** Declares content-encoding capability query and decoder-stack builder APIs.
- **Important symbols/config:** `Curl_get_content_encodings()`, `Curl_build_unencoding_stack()`.
- **Dependencies:** `Curl_easy` and cwriter internals.
- **Integration role:** Thin interface consumed by HTTP response handling.
- **Risks/study notes:** Behavior differs in `CURL_DISABLE_HTTP` builds (stubs / not built in).

### `sources/base-system/curl/lib/cookie.c`
- **Purpose:** Full cookie engine: parse `Set-Cookie` and Netscape jar formats, enforce policy, store/hash/expire cookies, select outgoing cookies, persist jar.
- **Important symbols/config:** limits (`MAX_COOKIE_LINE`, `MAX_NAME`, send/set caps), expiry capping (`COOKIES_MAXAGE`), domain/path matching, PSL check, replacement rules, prefix rules (`__Secure-`, `__Host-`).
- **Dependencies:** shared locks, PSL API, linked-list utils, file I/O helpers, date parser.
- **Integration role:** Maintains per-handle/shared cookie state used by HTTP request assembly and cookie-jar load/save.
- **Risks/study notes:** Security-critical logic (domain tailmatch, public suffix rejection, secure overlay prevention); subtle differences between live vs file-loaded cookies and session cleanup paths.

### `sources/base-system/curl/lib/cookie.h`
- **Purpose:** Cookie data structures, limits, and API declarations.
- **Important symbols/config:** `struct Cookie`, `struct CookieInfo`, hash size `63`, incoming/outgoing caps, compile-time stubs when cookies/HTTP disabled.
- **Dependencies:** linked-list infra, `connectdata` for secure-context checks.
- **Integration role:** Shared contract between HTTP, cookie parser, and persistence logic.
- **Risks/study notes:** Build-time disable macros radically change behavior via no-op macros; callers must account for that.

### `sources/base-system/curl/lib/creds.c`
- **Purpose:** Credential object creation/merge/comparison with refcounted ownership.
- **Important symbols/config:** `Curl_creds_create/merge/link/unlink`, flat-buffer packing via `offsetof`, source tagging (`CREDS_*`), constant-time-ish compare helper usage (`Curl_timestrcmp`).
- **Dependencies:** `urldata`, tracing, memory helpers.
- **Integration role:** Normalizes auth material transport across protocols/auth mechanisms.
- **Risks/study notes:** Refcount discipline is essential; merge precedence (`explicit arg` over existing field) affects auth resolution outcomes.

### `sources/base-system/curl/lib/creds.h`
- **Purpose:** Defines credential model and helper macros.
- **Important symbols/config:** `struct Curl_creds`, `CREDS_NONE/URL/OPTION/NETRC`, `Curl_creds_has_*` and access macros returning empty string for NULL creds.
- **Dependencies:** basic curl types.
- **Integration role:** Lightweight auth abstraction used by protocol/auth code.
- **Risks/study notes:** `buf[1]` flexible-tail allocation pattern requires paired creator/destructor only.

### `sources/base-system/curl/lib/cshutdn.c`
- **Purpose:** Manages asynchronous/graceful connection shutdown queue owned by multi handle.
- **Important symbols/config:** `Curl_cshutdn_add/perfom/destroy`, `Curl_cshutdn_run_once()`, termination path, oldest-connection eviction, shutdown polling/waitfd/fdset helpers.
- **Dependencies:** connection attach/detach, filter shutdown, multi event engine, SIGPIPE suppression, poll/select helpers.
- **Integration role:** Decouples connection close from immediate teardown, enabling protocol disconnect handlers and non-blocking filter shutdown.
- **Risks/study notes:** Event/timer correctness is critical; forced termination path must avoid leaks and stale multi state.

### `sources/base-system/curl/lib/cshutdn.h`
- **Purpose:** Declares shutdown-queue structure and maintenance APIs.
- **Important symbols/config:** `struct cshutdn` (`list`, `multi`, `initialized`), count/close-oldest/poll integration APIs.
- **Dependencies:** llist, multi, sigpipe, waitfd/pollfd abstractions.
- **Integration role:** Interface between connection pool teardown and multi event loop.
- **Risks/study notes:** Ownership is multi-centric; callers should not bypass queue invariants.

### `sources/base-system/curl/lib/curl_addrinfo.c`
- **Purpose:** Provides libcurl-internal address-info abstraction and conversion helpers around system resolver APIs.
- **Important symbols/config:** `Curl_getaddrinfo_ex()`, `Curl_he2ai()`, `Curl_str2addr()`, IP detection helpers, IPv6 zone parser, Unix-socket address builder.
- **Dependencies:** system networking headers/APIs, optional fake/lwIP resolver paths, memdebug wrappers.
- **Integration role:** Normalizes resolver outputs into `Curl_addrinfo` for platform-independent connection setup.
- **Risks/study notes:** Family/size validation and conditional code paths are portability-critical; malformed addresses and AF filtering are explicit rejection points.

### `sources/base-system/curl/lib/curl_addrinfo.h`
- **Purpose:** Defines `Curl_addrinfo` and resolver/address utility declarations.
- **Important symbols/config:** `struct Curl_addrinfo`, conversion/free helpers, optional APIs gated by `HAVE_GETADDRINFO`/`USE_UNIX_SOCKETS`.
- **Dependencies:** socket/address headers, `Curl_str`.
- **Integration role:** Core networking abstraction used by host resolution and connect code.
- **Risks/study notes:** Compile-time feature matrix changes available functions/macros (`Curl_addrinfo_set_port` stub vs function).

### `sources/base-system/curl/lib/curl_config-cmake.h.in`
- **Purpose:** CMake template for generated compile-time feature/config header.
- **Important symbols/config:** protocol/auth disable switches, TLS backend toggles, dependency feature macros (`HAVE_*`, `USE_*`), sizes/types snippets, CA paths/backends.
- **Dependencies:** CMake configure-time probes and options.
- **Integration role:** Controls conditional compilation across virtually all libcurl modules.
- **Risks/study notes:** Misconfigured flags can silently alter security/protocol behavior; this file is a template, not final generated config.

### `sources/base-system/curl/lib/curl_ctype.h`
- **Purpose:** Internal ASCII-centric character classification macros.
- **Important symbols/config:** `IS*` macros (`ISALNUM`, `ISXDIGIT`, `ISBLANK`, `ISUNRESERVED`, etc.).
- **Dependencies:** none beyond C integer semantics.
- **Integration role:** Avoids locale-dependent libc ctype behavior in parser/security-sensitive code.
- **Risks/study notes:** Assumes ASCII ranges; not Unicode-aware by design.

### `sources/base-system/curl/lib/curl_endian.c`
- **Purpose:** Small endian-conversion helpers for protocol/parser code.
- **Important symbols/config:** `Curl_read16_le`, `Curl_read32_le`, `Curl_read16_be`.
- **Dependencies:** none besides standard integer ops.
- **Integration role:** Shared utility in binary protocol handling.
- **Risks/study notes:** Only covers specific widths/directions implemented here; callers must ensure buffer length validity.

### `sources/base-system/curl/lib/curl_endian.h`
- **Purpose:** Declarations for endian read helpers.
- **Important symbols/config:** three conversion prototypes.
- **Dependencies:** none notable.
- **Integration role:** Utility header for modules parsing wire-format integers.
- **Risks/study notes:** No bounds checking at API level.

### `sources/base-system/curl/lib/curl_fnmatch.c`
- **Purpose:** Pattern matching for FTP wildcard support; uses system `fnmatch()` when available, fallback custom matcher otherwise.
- **Important symbols/config:** `Curl_fnmatch()`, custom charset parser (`[...]/[[:class:]]`), recursive backtracking loop with star limit.
- **Dependencies:** compile guards `!CURL_DISABLE_FTP`, optional `HAVE_FNMATCH`, internal ctype macros.
- **Integration role:** Filename matching in FTP wildcard workflows.
- **Risks/study notes:** Fallback matcher is ASCII-oriented and recursive; malformed character-set patterns intentionally fail as non-match.

### `sources/base-system/curl/lib/curl_fnmatch.h`
- **Purpose:** Defines fnmatch result codes and fallback matcher contract.
- **Important symbols/config:** `CURL_FNMATCH_MATCH/NOMATCH/FAIL`, `Curl_fnmatch()` API notes.
- **Dependencies:** none major.
- **Integration role:** Shared interface for wildcard-capable transfer modules.
- **Risks/study notes:** Explicitly no UTF/Unicode guarantee.

### `sources/base-system/curl/lib/curl_fopen.c`
- **Purpose:** Safe file-open helper for writing via temporary file + rename, preserving mode semantics.
- **Important symbols/config:** `Curl_fopen()`, random temp suffix generation, `dirslash()` path split helper, OS-specific open flags.
- **Dependencies:** random generator, dynbuf, fs/stat wrappers.
- **Integration role:** Used by cookie/HSTS/alt-svc persistence to avoid partial-file corruption.
- **Risks/study notes:** Temp-file create/open failures propagate as write error; platform-specific permission behavior (notably ownership checks on non-Windows).

### `sources/base-system/curl/lib/curl_fopen.h`
- **Purpose:** Declaration for `Curl_fopen`.
- **Important symbols/config:** function prototype returning temp filename for caller rename flow.
- **Dependencies:** `curlx/fopen.h`.
- **Integration role:** Small persistence utility interface.
- **Risks/study notes:** Caller must handle returned `tempname` lifecycle and rename.

### `sources/base-system/curl/lib/curl_get_line.c`
- **Purpose:** Reads complete logical lines into dynbuf, guaranteeing newline-terminated output (adds one at EOF if needed).
- **Important symbols/config:** `Curl_get_line()`.
- **Dependencies:** dynbuf API, stdio.
- **Integration role:** Shared line reader for cookie/netrc/hsts/altsvc loaders.
- **Risks/study notes:** Enforces whole-line behavior; long lines are bounded by dynbuf limits and can return errors.

### `sources/base-system/curl/lib/curl_get_line.h`
- **Purpose:** Declaration for line-reading utility.
- **Important symbols/config:** `Curl_get_line(struct dynbuf*, FILE*, bool *eof)`.
- **Dependencies:** `curlx/dynbuf.h`.
- **Integration role:** Parser helper contract.
- **Risks/study notes:** Caller must inspect both return code and `eof`.

### `sources/base-system/curl/lib/curl_gethostname.c`
- **Purpose:** Wrapper around `gethostname()` with debug override support and unqualified-host truncation.
- **Important symbols/config:** `Curl_gethostname()`, debug env override `CURL_GETHOSTNAME`, `HOSTNAME_MAX` usage from header.
- **Dependencies:** platform `gethostname`, string helpers.
- **Integration role:** Used by auth/protocol flows needing local hostname.
- **Risks/study notes:** Always strips domain suffix at first dot; behavior may differ from full FQDN expectations.

### `sources/base-system/curl/lib/curl_gethostname.h`
- **Purpose:** Hostname helper declaration + max buffer constant.
- **Important symbols/config:** `HOSTNAME_MAX`, `Curl_gethostname()`.
- **Dependencies:** `GETHOSTNAME_TYPE_ARG2` type macro from platform config.
- **Integration role:** Simple portability wrapper contract.
- **Risks/study notes:** Caller must provide writable buffer of sufficient size.

### `sources/base-system/curl/lib/curl_gssapi.c`
- **Purpose:** GSS-API integration helpers for auth context init/delete plus verbose error logging; includes debug stub path.
- **Important symbols/config:** SPNEGO/KRB5 OIDs, `Curl_gss_init_sec_context`, `Curl_gss_delete_sec_context`, `Curl_gss_log_error`, debug env `CURL_STUB_GSS_CREDS`.
- **Dependencies:** GSSAPI library, tracing/logging, optional MIT allocator integration.
- **Integration role:** Shared auth primitive for negotiate/kerberos-capable protocols.
- **Risks/study notes:** Highly platform/version-conditional; debug stub logic is test-only and environment-driven.

### `sources/base-system/curl/lib/curl_gssapi.h`
- **Purpose:** GSS-API helper declarations and constants.
- **Important symbols/config:** external OIDs, context init/delete wrappers, protection flags `GSSAUTH_P_*`.
- **Dependencies:** `HAVE_GSSAPI`, `urldata.h` types.
- **Integration role:** Header boundary for auth modules using GSS.
- **Risks/study notes:** In non-verbose builds, error logger is macro no-op.

### `sources/base-system/curl/lib/curl_hmac.h`
- **Purpose:** Generic HMAC abstraction declarations (context + per-hash vtable-style params).
- **Important symbols/config:** `HMAC_params`, `HMAC_context`, `Curl_HMAC_*`, `Curl_hmacit`, compile guards tied to auth/TLS features.
- **Dependencies:** hash backends plugged via function pointers.
- **Integration role:** Reused by digest/auth/signing code paths.
- **Risks/study notes:** Only declarations here; correctness depends on backend implementations honoring size/ctx contracts.

### `sources/base-system/curl/lib/curl_ldap.h`
- **Purpose:** Declares LDAP protocol descriptor and version-string helper.
- **Important symbols/config:** `Curl_protocol_ldap`, `Curl_ldap_version()`.
- **Dependencies:** protocol registration framework.
- **Integration role:** Hook point for LDAP support integration.
- **Risks/study notes:** Minimal header; behavior depends on LDAP implementation modules.

### `sources/base-system/curl/lib/curl_md4.h`
- **Purpose:** MD4 helper declaration for NTLM core paths.
- **Important symbols/config:** `MD4_DIGEST_LENGTH`, `Curl_md4it()`, gated by `USE_CURL_NTLM_CORE`.
- **Dependencies:** crypto backend implementation elsewhere.
- **Integration role:** NTLM authentication support.
- **Risks/study notes:** Legacy hash only for protocol compatibility.

### `sources/base-system/curl/lib/curl_md5.h`
- **Purpose:** MD5 and HMAC-MD5 abstraction declarations used by NTLM core and HTTP digest auth.
- **Important symbols/config:** `MD5_params`, `MD5_context`, `Curl_DIGEST_MD5`, `Curl_HMAC_MD5`, `Curl_MD5_*`, `Curl_md5it`.
- **Dependencies:** hash backend + `curl_hmac.h`.
- **Integration role:** Shared digest primitive for multiple auth mechanisms.
- **Risks/study notes:** Build guards can remove this path entirely when related auth features disabled.

### `sources/base-system/curl/lib/curl_memrchr.c`
- **Purpose:** Fallback `memrchr()` implementation for platforms lacking it.
- **Important symbols/config:** `Curl_memrchr()`, only compiled when `!HAVE_MEMRCHR`.
- **Dependencies:** none major.
- **Integration role:** Supports reverse-byte search utility use sites (e.g., cookie domain parsing helper path via macro remap).
- **Risks/study notes:** Straight O(n) reverse scan; relies on valid input buffer range.

### `sources/base-system/curl/lib/curl_memrchr.h`
- **Purpose:** Exposes system `memrchr` or maps calls to fallback implementation.
- **Important symbols/config:** conditional include of `<strings.h>`, macro `#define memrchr ...`.
- **Dependencies:** `curl_setup.h`.
- **Integration role:** Portability shim so call sites can use `memrchr` uniformly.
- **Risks/study notes:** Macro replacement may affect debugging/symbol expectations on non-supporting platforms.

