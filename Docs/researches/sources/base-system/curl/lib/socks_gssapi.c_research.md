# Research: sources/base-system/curl/lib/socks_gssapi.c

Source group: `group-001344-c6ab4d0f617f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/lib/smb.c`
- **Purpose**: Implements libcurl’s SMB protocol handler (connect/auth, tree connect, open/read/write/close) using NTLM core auth.
- **Key symbols/config**:
  - Compile gates: `CURL_ENABLE_SMB && USE_CURL_NTLM_CORE`.
  - State machines: `enum smb_conn_state`, `enum smb_req_state`.
  - Per-conn/per-request metadata keys: `CURL_META_SMB_CONN`, `CURL_META_SMB_EASY`.
  - Packet structs (`smb_header`, `smb_setup`, `smb_nt_create`, etc.) are packed and endian-adjusted with `smb_swap16/32/64`.
  - Protocol entrypoint: `Curl_protocol_smb`.
- **Dependencies**: transfer I/O (`Curl_xfer_send/recv`, `Curl_client_read/write`), NTLM (`curl_ntlm_core.h`), connection/meta framework, progress reporting.
- **Integration role**: Provides non-blocking SMB connect + request phases wired into libcurl’s generic `Curl_protocol` lifecycle.
- **Risks**:
  - Fixed-size buffers and manual packet assembly demand careful length checks; many checks exist but this is fragile code.
  - Legacy SMB/NTLM design; auth/security posture depends on old protocol behavior.
  - Upload requires known size up front (`infilesize >= 0`), otherwise hard error.
- **Study notes**: Follow transitions in `smb_connection_state()` then `smb_request_state()`; that is the main control flow.

### `sources/base-system/curl/lib/smb.h`
- **Purpose**: Public internal declaration for SMB protocol handler symbol.
- **Key symbols/config**: `extern const struct Curl_protocol Curl_protocol_smb;` under SMB+NTLM compile guards.
- **Dependencies**: `Curl_protocol` type from core headers.
- **Integration role**: Lets URL/protocol dispatch reference SMB implementation.
- **Risks**: None significant; thin declaration header.
- **Study notes**: Match compile guards with `smb.c` to avoid unresolved symbol/build mismatch.

### `sources/base-system/curl/lib/smtp.c`
- **Purpose**: Full SMTP client implementation (EHLO/HELO, STARTTLS, SASL auth, commands, mail transaction, DATA upload).
- **Key symbols/config**:
  - Compile gate: `#ifndef CURL_DISABLE_SMTP`.
  - State machine `smtpstate` and per-conn/per-easy structs (`smtp_conn`, `SMTP`).
  - Metadata keys: `CURL_META_SMTP_CONN`, `CURL_META_SMTP_EASY`.
  - SASL integration via `saslsmtp` callbacks.
  - `cr_eob` content-reader layer performs SMTP dot-stuffing and terminal `\r\n.\r\n`.
  - Protocol entrypoint: `Curl_protocol_smtp`.
- **Dependencies**: pingpong command/response engine, SASL, TLS/cfilters, IDN handling, MIME streaming, progress and transfer layers.
- **Integration role**: Implements both command mode (VRFY/EXPN/HELP/etc.) and mail upload path inside libcurl’s connect/do/doing/done/disconnect phases.
- **Risks**:
  - Complex state interactions (EHLO capability parsing, STARTTLS fallback, AUTH progression).
  - Recipient partial-failure behavior depends on `mail_rcpt_allowfails`; easy to misinterpret API outcomes.
  - EOB escaping mutates effective upload length at stream time.
- **Study notes**: Read in order: `smtp_connect()` → `smtp_pp_statemachine()` state handlers → `smtp_perform_mail()` / `smtp_state_*_resp()`.

### `sources/base-system/curl/lib/smtp.h`
- **Purpose**: Declares SMTP protocol handler symbol.
- **Key symbols/config**: `Curl_protocol_smtp` behind `#ifndef CURL_DISABLE_SMTP`.
- **Dependencies**: core protocol dispatch types.
- **Integration role**: Connects SMTP implementation to central protocol registry.
- **Risks**: Minimal.
- **Study notes**: Straightforward companion to `smtp.c`.

### `sources/base-system/curl/lib/sockaddr.h`
- **Purpose**: Provides portable socket-address storage wrapper.
- **Key symbols/config**: `struct Curl_sockaddr_storage` union over `sockaddr`, `sockaddr_in`, optional `sockaddr_in6`, optional `sockaddr_storage` fallback buffer.
- **Dependencies**: platform socket structs from `curl_setup.h`.
- **Integration role**: Normalizes address storage across platform feature differences.
- **Risks**: Fallback `char cbuf[256]` assumes sufficient size on non-`sockaddr_storage` platforms.
- **Study notes**: Used as compatibility shim rather than protocol logic.

### `sources/base-system/curl/lib/socketpair.c`
- **Purpose**: Implements portable wakeup signaling pair for multi/event loops.
- **Key symbols/config**:
  - Compile gate: `#ifndef CURL_DISABLE_SOCKETPAIR`.
  - Backend selection priority: `eventfd` → `pipe/pipe2` → `socketpair(AF_UNIX)` → loopback TCP fallback.
  - API: `Curl_wakeup_init/signal/consume/destroy`.
- **Dependencies**: platform syscalls, nonblock helpers, random and poll/select utilities.
- **Integration role**: Provides cross-thread/event wakeups for libcurl multi internals.
- **Risks**:
  - Fallback loopback TCP path is more complex and platform-sensitive.
  - Error handling must avoid descriptor leaks; code explicitly closes on failures.
- **Study notes**: Focus on backend selection and semantics of `signal` coalescing (`EWOULDBLOCK` treated as already signaled).

### `sources/base-system/curl/lib/socketpair.h`
- **Purpose**: Declares wakeup-pair API.
- **Key symbols/config**: `Curl_wakeup_init`, `Curl_wakeup_signal`, `Curl_wakeup_consume`, `Curl_wakeup_destroy`; disabled macro when feature off.
- **Dependencies**: curl socket/types.
- **Integration role**: Header contract for multi/wakeup users.
- **Risks**: None beyond feature-guard awareness.
- **Study notes**: Return conventions differ (`int errno` vs `CURLcode`), so callers must handle per-function.

### `sources/base-system/curl/lib/socks.c`
- **Purpose**: Implements SOCKS4/4A/5 proxy handshake as a cfilter state machine.
- **Key symbols/config**:
  - Compile gate: `#ifndef CURL_DISABLE_PROXY`.
  - `enum socks_state_t` with explicit staged send/recv/resolving states.
  - `struct socks_ctx` stores target peer, creds, resolver mode, protocol variant.
  - Core routines: `socks4_connect()`, `socks5_connect()`, `socks_proxy_cf_connect()`.
  - Exported filter type: `Curl_cft_socks_proxy`.
- **Dependencies**: cfilters framework, async DNS filter insertion (`cf-dns`), buffered queue (`bufq`), proxy error enums.
- **Integration role**: Inserts into connection filter chain to establish proxied TCP tunnel before upper protocols run.
- **Risks**:
  - Handshake correctness depends on fine-grained state transitions and partial I/O handling.
  - Different local-vs-remote resolve paths (SOCKS4A/SOCKS5_HOSTNAME) can surprise callers.
  - GSSAPI path currently rejects per-message protection in this layer.
- **Study notes**: Start at `Curl_cf_socks_proxy_insert_after()` then trace `socks_proxy_cf_connect()` dispatch.

### `sources/base-system/curl/lib/socks.h`
- **Purpose**: SOCKS interface declarations for proxy cfilter and optional GSSAPI helper.
- **Key symbols/config**: `Curl_blockread_all`, `Curl_SOCKS5_gssapi_negotiate` (conditional), `Curl_cf_socks_proxy_insert_after`, `Curl_cft_socks_proxy`.
- **Dependencies**: cfilter, peer, creds types.
- **Integration role**: Boundary between SOCKS core and protocol/connection setup code.
- **Risks**: `Curl_blockread_all` is intentionally blocking; misuse outside negotiated contexts can stall.
- **Study notes**: Comments explicitly warn about blocking semantics.

### `sources/base-system/curl/lib/socks_gssapi.c`
- **Purpose**: SOCKS5 GSS-API authentication and protection-level negotiation for non-Windows GSSAPI builds.
- **Key symbols/config**:
  - Compile gate: `HAVE_GSSAPI && !CURL_DISABLE_PROXY`.
  - Main export: `Curl_SOCKS5_gssapi_negotiate`.
  - Steps: service name import → context token loop → identity verify → protection negotiation (`gss_wrap/unwrap` unless NEC mode).
- **Dependencies**: GSSAPI APIs, SOCKS helper `Curl_blockread_all`, connection send path.
- **Integration role**: Called from SOCKS5 state machine when server selects GSSAPI auth.
- **Risks**:
  - Mixes blocking reads with temporarily forced blocking socket mode.
  - Security behavior differs with `socks5_gssapi_nec` compatibility mode.
- **Study notes**: Error reporting is robust (`check_gss_err`) and worth reusing when debugging auth failures.

### `sources/base-system/curl/lib/socks_sspi.c`
- **Purpose**: Windows SSPI implementation of SOCKS5 GSSAPI/Kerberos flow.
- **Key symbols/config**:
  - Compile gate: `USE_WINDOWS_SSPI && !CURL_DISABLE_PROXY`.
  - Main export: `Curl_SOCKS5_gssapi_negotiate`.
  - Uses `AcquireCredentialsHandle`, `InitializeSecurityContext`, `EncryptMessage/DecryptMessage`.
- **Dependencies**: SSPI wrappers (`curl_sspi.h`), nonblock toggling, SOCKS blocking read helper.
- **Integration role**: Windows counterpart to `socks_gssapi.c`.
- **Risks**:
  - Complex token buffer ownership/lifetime; many cleanup paths.
  - Blocking-mode toggling is critical; failure paths must restore nonblocking.
- **Study notes**: Compare with GSSAPI variant to understand shared protocol vs platform-specific security APIs.

### `sources/base-system/curl/lib/splay.c`
- **Purpose**: Splay tree implementation used for fast time-keyed scheduling structures.
- **Key symbols/config**:
  - `Curl_splay`, `Curl_splayinsert`, `Curl_splaygetbest`, `Curl_splayremove`.
  - Duplicate-key handling via circular sibling list (`samen/samep`) and sentinel key `SPLAY_SUBNODE`.
- **Dependencies**: `curlx_ptimediff_us` for key ordering (`struct curltime`).
- **Integration role**: Core utility likely used by timeout/event schedulers.
- **Risks**:
  - Duplicate-key subnode logic is subtle; incorrect remove/double-remove handling can corrupt structure.
- **Study notes**: Understand invariants around root replacement when identical-key nodes exist.

### `sources/base-system/curl/lib/splay.h`
- **Purpose**: Defines `Curl_tree` structure and splay API.
- **Key symbols/config**: node links (`smaller/larger/samen/samep`), `key`, `ptr`, public operations.
- **Dependencies**: `curlx/timeval.h`.
- **Integration role**: Shared internal container contract.
- **Risks**: Direct struct mutation outside helpers can break invariants.
- **Study notes**: Header comment (“only use function calls”) is important for correctness.

### `sources/base-system/curl/lib/strcase.c`
- **Purpose**: Locale-independent ASCII case conversion/comparison helpers.
- **Key symbols/config**:
  - Static lookup tables `touppermap` / `tolowermap`.
  - APIs: `Curl_raw_toupper`, `Curl_raw_tolower`, `Curl_strntoupper`, `Curl_strntolower`, `Curl_safecmp`, `Curl_timestrcmp`.
- **Dependencies**: standard string ops via `curl_setup`.
- **Integration role**: Foundation for protocol/token comparisons that must ignore locale side effects.
- **Risks**:
  - ASCII-only behavior is intentional; unsuitable for Unicode case folding.
  - `Curl_timestrcmp` is only length-based constant-time-ish, not full fixed-time for max-length buffers.
- **Study notes**: This file underpins security-sensitive textual comparisons elsewhere.

### `sources/base-system/curl/lib/strcase.h`
- **Purpose**: Declarations/macros for locale-stable ASCII case helpers.
- **Key symbols/config**: function declarations; `checkprefix(a,b)` macro wraps `curl_strnequal`.
- **Dependencies**: `curl_setup.h`.
- **Integration role**: Widely included string utility header.
- **Risks**: `checkprefix` assumes first arg is literal-like prefix length known via `STRCONST`.
- **Study notes**: Useful to trace case-insensitive logic across protocols.

### `sources/base-system/curl/lib/strequal.c`
- **Purpose**: Implements raw case-insensitive string equality (`curl_strequal`, `curl_strnequal`).
- **Key symbols/config**: internal `casecompare`/`ncasecompare` using `Curl_raw_toupper`.
- **Dependencies**: `strcase.h`.
- **Integration role**: Common comparator for protocol names/options/headers where locale-independent behavior is required.
- **Risks**: ASCII semantics only; not for locale/Unicode-aware matching.
- **Study notes**: Complements `strcase.c`; avoids libc `strcasecmp` pitfalls.

### `sources/base-system/curl/lib/strerror.c`
- **Purpose**: Maps libcurl error enums to human-readable strings; includes SSPI-specific strerror helper.
- **Key symbols/config**:
  - Public APIs: `curl_easy_strerror`, `curl_multi_strerror`, `curl_share_strerror`, `curl_url_strerror`.
  - Behavior changes with `CURLVERBOSE` (full messages vs generic).
  - `Curl_sspi_strerror` under `USE_WINDOWS_SSPI`.
- **Dependencies**: error enums, Windows API helpers, optional SSPI.
- **Integration role**: User-facing diagnostics and internal debug messaging.
- **Risks**:
  - Needs ongoing maintenance as enums evolve (switch-based approach intentionally catches omissions at compile time).
- **Study notes**: SSPI path preserves/restores `errno` and Windows last-error, which is a subtle correctness detail.

### `sources/base-system/curl/lib/strerror.h`
- **Purpose**: Declares internal SSPI-specific error-string function.
- **Key symbols/config**: `Curl_sspi_strerror(...)` under `USE_WINDOWS_SSPI`.
- **Dependencies**: `curl_setup.h`, SSPI types.
- **Integration role**: Internal bridge for Windows auth error reporting.
- **Risks**: None notable.
- **Study notes**: Minimal companion header.

### `sources/base-system/curl/lib/system_win32.c`
- **Purpose**: Windows global init/cleanup for libcurl runtime dependencies.
- **Key symbols/config**:
  - `Curl_win32_init(long flags)`: optional Winsock/lwIP init (`CURL_GLOBAL_WIN32`), SSPI global init, time/version init.
  - `Curl_win32_cleanup(long init_flags)`: inverse cleanup.
- **Dependencies**: Winsock/lwIP, SSPI subsystem, Windows verification/time helpers.
- **Integration role**: Platform bootstrap called from global library initialization path.
- **Risks**:
  - Partial init failure handling must remain balanced (e.g., WSAStartup validation).
- **Study notes**: Distinguishes required init from optional `CURL_GLOBAL_WIN32`-controlled init.

### `sources/base-system/curl/lib/system_win32.h`
- **Purpose**: Windows init/cleanup declarations and non-Windows fallback macro.
- **Key symbols/config**: `Curl_win32_init`, `Curl_win32_cleanup`, `extern LARGE_INTEGER Curl_freq`.
- **Dependencies**: platform guards in `curl_setup.h`.
- **Integration role**: Cross-platform caller compatibility (`Curl_win32_init(x)` becomes `CURLE_OK` off-Windows).
- **Risks**: Ensure callers do not assume cleanup symbol exists on non-Windows without guards.
- **Study notes**: Simple abstraction boundary for platform-specific runtime setup.

