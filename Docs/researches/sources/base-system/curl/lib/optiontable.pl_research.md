# Research: sources/base-system/curl/lib/optiontable.pl

Source group: `group-001342-17e0ef8e2091`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/lib/openldap.c`
- **Purpose:** OpenLDAP-backed LDAP/LDAPS protocol handler implementation (`Curl_protocol_ldap`) with connect/auth/search/read state machines.
- **Important symbols/config:** `ldapstate` enum (`OLDAP_*`), `struct ldapconninfo`, `struct ldapreqinfo`, meta keys `CURL_META_LDAP_CONN` / `CURL_META_LDAP_EASY`, optional `CURL_OPENLDAP_DEBUG`.
- **Dependencies:** OpenLDAP C API (`ldap_*`, `ber_*`), libcurl SASL (`Curl_sasl_*`), connection/meta APIs, SSL filter stack (`Curl_ssl_cfilter_add`, `Curl_conn_connect`).
- **Integration role:** Parses LDAP URL/options, negotiates TLS/STARTTLS and SASL/simple bind, issues `ldap_search_ext`, streams entries back through libcurl client writer, and maps LDAP errors to `CURLcode`.
- **Risks:** Complex async state transitions (SSL/TLS/SASL/bind fallback), subtle ownership/lifetime of LDAP messages/bervals, fallback to LDAPv2 path can mask server capability issues, binary attribute handling relies on heuristics.

## `sources/base-system/curl/lib/optiontable.pl`
- **Purpose:** Codegen script that emits `easyoptions.c` table (`Curl_easyopts[]`) from `curl/curl.h` option macros.
- **Important symbols/config:** `add()` parser, `%opt/%type/%alias`, `$lastnum` monotonic option number check, `CURLOT_FLAG_ALIAS`.
- **Dependencies:** Perl runtime; input header format (`CURLOPT(...)`, `CURLOPTDEPRECATED(...)`, alias `#define` lines).
- **Integration role:** Keeps runtime easy-option introspection table aligned with public headers; debug check function validates sync with `CURLOPT_LASTENTRY`.
- **Risks:** Fragile to macro format changes in headers; parser assumes specific whitespace/layout and continuation patterns.

## `sources/base-system/curl/lib/parsedate.c`
- **Purpose:** Flexible date parser used by `curl_getdate()` and internal capped parsing.
- **Important symbols/config:** `struct when`, timezone table `tz[]`, parsers `datestring()/datenum()`, validators `datecheck()`, converters `time2epoch()/mktimet()`, return codes `PARSEDATE_*`.
- **Dependencies:** `curlx/strparse.h`, `curlx/strcopy.h`, compile-time guards (`CURL_DISABLE_PARSEDATE`, `SIZEOF_TIME_T`, `HAVE_TIME_T_UNSIGNED`).
- **Integration role:** Converts many HTTP/FTP-like date syntaxes to `time_t`, including named/numeric TZ offsets and compact dates.
- **Risks:** Ambiguous numeric-token interpretation (2-digit years, token order), fixed TZ abbreviation table (non-exhaustive/legacy names), leap-second and overflow edge cases rely on internal bounds logic.

## `sources/base-system/curl/lib/parsedate.h`
- **Purpose:** Public internal declarations for parsedate helpers and shared weekday/month arrays.
- **Important symbols/config:** `Curl_wkday`, `Curl_month`, `Curl_getdate_capped()`.
- **Dependencies:** `time_t` context from including translation units.
- **Integration role:** Allows other protocol code to reuse month/weekday strings and capped parser behavior.
- **Risks:** If parser semantics change, callers depending on overflow-capping behavior must stay consistent.

## `sources/base-system/curl/lib/peer.c`
- **Purpose:** Normalizes endpoint identity into `Curl_peer` (host/port/scheme/zone/scope/UDS) for URL/connect/proxy paths.
- **Important symbols/config:** `struct peer_parse`, `peer_parse_host()`, `peer_create()`, refcount APIs `Curl_peer_link/unlink`, comparators `Curl_peer_equal` / `Curl_peer_same_destination`.
- **Dependencies:** URL API (`curl_url_get/set`), scheme registry (`Curl_get_scheme`), IDN (`Curl_idn_decode`), IPv6 parsing (`Curl_looks_like_ipv6`), optional `if_nametoindex`.
- **Integration role:** Central host normalization path feeding connection setup/reuse decisions, connect-to overrides, and proxy endpoint construction.
- **Risks:** Case-sensitivity differences (UDS vs network hosts), zoneid/scopeid interpretation inconsistencies across platforms, fallback behavior for invalid interface names is permissive.

## `sources/base-system/curl/lib/peer.h`
- **Purpose:** Declares `Curl_peer` data model and peer-construction/comparison API.
- **Important symbols/config:** `struct Curl_peer` fields (`hostname`, `user_hostname`, `zoneid`, flags), `CURL_PEER_UDS_PREFIX`.
- **Dependencies:** scheme/urlpiece types and build flags (UNIX sockets/proxy).
- **Integration role:** Shared contract for connection routing and reuse logic across transfer/proxy layers.
- **Risks:** Header comment says “Will scam for IPv6 addresses” (typo) and API expectations around normalization must match `peer.c` implementation exactly.

## `sources/base-system/curl/lib/pingpong.c`
- **Purpose:** Generic nonblocking command/response engine for line-oriented protocols (FTP/IMAP/POP3/SMTP).
- **Important symbols/config:** `Curl_pp_statemach()`, `Curl_pp_sendf/vsendf()`, `Curl_pp_readresp()`, timeout helper `Curl_pp_state_timeleft_ms()`, overflow handling (`nfinal`, `overflow`).
- **Dependencies:** connection send/recv APIs, socket polling, progress/timer checks, dynbuf.
- **Integration role:** Shared transport-state utility that protocol-specific state machines plug into via callbacks.
- **Risks:** Correctness depends on protocol `endofresp` callback; partial-line/overflow bookkeeping is subtle and easy to break under pipelined or fragmented responses.

## `sources/base-system/curl/lib/pingpong.h`
- **Purpose:** Interface and state structure for pingpong engine.
- **Important symbols/config:** `struct pingpong`, callback signatures (`statemachine`, `endofresp`), `PINGPONG_TIMEOUT_MS`, setup macro `PINGPONG_SETUP`.
- **Dependencies:** enabled when any of IMAP/FTP/POP3/SMTP is built.
- **Integration role:** Protocols embed this struct per connection and reuse common I/O mechanics.
- **Risks:** Misconfigured callbacks or state flags (`pending_resp`, `sendleft`) can deadlock protocol states.

## `sources/base-system/curl/lib/pop3.c`
- **Purpose:** Full POP3/POP3S protocol handler with CAPA/STLS/auth/command/QUIT flows.
- **Important symbols/config:** `pop3state` enum, `struct pop3_conn` + `struct POP3`, auth modes (`POP3_TYPE_*`), SASL descriptor `saslpop3`, EOB marker logic (`POP3_EOB`).
- **Dependencies:** pingpong engine, SASL framework, TLS filters/connect stack, MD5 for APOP, URL decode helpers.
- **Integration role:** Implements `Curl_protocol_pop3` callbacks for connect/do/doing/disconnect and response body decoding (dot-stuffing + end marker detection).
- **Risks:** Multi-step auth fallback matrix (SASL/APOP/USER-PASS) is complex; EOB scanner and overflow interactions are error-prone; plaintext auth possible depending on TLS policy and server capabilities.

## `sources/base-system/curl/lib/pop3.h`
- **Purpose:** Minimal POP3 protocol handler declaration.
- **Important symbols/config:** `extern const struct Curl_protocol Curl_protocol_pop3`.
- **Dependencies:** gated by `CURL_DISABLE_POP3`.
- **Integration role:** Allows scheme registry (`protocol.c`) to bind POP3/POP3S schemes to implementation.
- **Risks:** None in this header itself; behavior risk sits in `pop3.c`.

## `sources/base-system/curl/lib/progress.c`
- **Purpose:** Transfer timing, speed accounting, progress meter output, and low-speed timeout enforcement.
- **Important symbols/config:** `Curl_pgrs_now`, `Curl_pgrsTime/TimeWas`, `Curl_pgrsUpdate/Check`, `pgrs_speedcheck`, meter helpers `time2str`/`max6out`.
- **Dependencies:** `urldata` progress struct, multi clock, rate limiter drains, callbacks (`fxferinfo`/legacy `fprogress`).
- **Integration role:** Central telemetry/timing service used by transfer and protocol layers for deadlines, user callbacks, and CLI-style meter output.
- **Risks:** Timing fields are cumulative across retries/redirects and easy to mis-handle; callback abort semantics affect control flow; low-speed logic intentionally ignores paused transfers.

## `sources/base-system/curl/lib/progress.h`
- **Purpose:** Progress/timer API contract for internal users.
- **Important symbols/config:** `timerid` enum, progress update/reset/increment APIs, pause hooks, early-data accounting.
- **Dependencies:** `curlx/timeval.h`, `Curl_easy`.
- **Integration role:** Shared interface consumed by protocols, transfer pipeline, and timeout logic.
- **Risks:** Timer semantics (`STARTSINGLE`, `POSTQUEUE`, `REDIRECT`) require disciplined call ordering to keep metrics meaningful.

## `sources/base-system/curl/lib/protocol.c`
- **Purpose:** Defines all known URL schemes and their mapping to protocol handlers/flags/default ports; provides fast scheme lookup.
- **Important symbols/config:** `Curl_scheme_*` globals, per-scheme `PROTOPT_*` flags, `Curl_getn_scheme()` hash table (size 59), `Curl_get_scheme()`.
- **Dependencies:** protocol headers (`http.h`, `pop3.h`, etc.), build feature macros controlling handler availability.
- **Integration role:** Registry used throughout URL parsing, peer creation, proxy handling, and transfer dispatch.
- **Risks:** Hand-maintained hash table must stay consistent with hash function and scheme set; compile-time feature gating can yield known-but-unimplemented schemes (`run == NULL`).

## `sources/base-system/curl/lib/protocol.h`
- **Purpose:** Core protocol abstraction definitions (ports, flags, handler vtable, scheme metadata).
- **Important symbols/config:** `struct Curl_protocol`, `struct Curl_scheme`, `PROTOPT_*`, internal `CURLPROTO_*` extensions (`WS/WSS/MQTTS/SOCKS`), `followtype`.
- **Dependencies:** global curl type definitions and feature macros.
- **Integration role:** Foundational interface every protocol module implements and scheme registry consumes.
- **Risks:** Bit-width and mask semantics (`CURLPROTO_MASK` vs 64-bit internal bits) must remain compatible with public API expectations.

## `sources/base-system/curl/lib/psl.c`
- **Purpose:** Thread-safe Public Suffix List cache management when built with libpsl.
- **Important symbols/config:** `Curl_psl_use/release/destroy`, TTL refresh (`PSL_TTL`), dynamic vs builtin PSL selection.
- **Dependencies:** libpsl APIs (`psl_latest`, `psl_builtin`, `psl_free`), share-lock APIs, progress clock.
- **Integration role:** Supplies cached PSL context for cookie/domain policy checks while minimizing repeated reloads.
- **Risks:** Lock choreography is careful (shared→exclusive→shared); misuse by callers (missing `Curl_psl_release`) would deadlock or leak lock ownership.

## `sources/base-system/curl/lib/psl.h`
- **Purpose:** PSL cache struct and API declarations, or no-op macros when libpsl disabled.
- **Important symbols/config:** `struct PslCache`, `PSL_TTL`, conditional macro fallbacks.
- **Dependencies:** `USE_LIBPSL`, `<libpsl.h>`.
- **Integration role:** Compile-time abstraction so callers can use PSL API uniformly.
- **Risks:** In disabled builds, behavior silently degrades to “no PSL” (important for cookie domain hardening expectations).

## `sources/base-system/curl/lib/rand.c`
- **Purpose:** Random byte/hex/alnum generation for internal needs, preferring strong RNG when available.
- **Important symbols/config:** `Curl_rand_bytes`, `Curl_rand_hex`, `Curl_rand_alnum`, `randit()`, Windows backend `Curl_win32_random`, debug entropy override `CURL_ENTROPY`.
- **Dependencies:** TLS RNG (`Curl_ssl_random`) when `USE_SSL`; weak fallback path when not; optional `arc4random`; hex encoding helper.
- **Integration role:** Shared randomness primitive used by auth/session/token-generation paths.
- **Risks:** Non-SSL builds may use weak PRNG (`weak_random`) with warning; callers needing cryptographic strength must account for build configuration.

## `sources/base-system/curl/lib/rand.h`
- **Purpose:** Random API declarations and `Curl_rand` macro wrapper.
- **Important symbols/config:** debug/non-debug macro signature difference for `Curl_rand_bytes` env override parameter.
- **Dependencies:** `_WIN32` optional shared RNG declaration.
- **Integration role:** Stable include point for random helpers across libcurl internals.
- **Risks:** Macro indirection + debug signature differences can surprise if function pointers/explicit prototypes are mixed incorrectly.

## `sources/base-system/curl/lib/ratelimit.c`
- **Purpose:** Token-bucket rate limiter used for upload/download pacing.
- **Important symbols/config:** `Curl_rlimit_*` API implementations, per-step token update (`rlimit_update`), startup tuning (`rlimit_tune_steps`), block/unblock behavior.
- **Dependencies:** time diff helpers, integer overflow guards.
- **Integration role:** Enforces throughput caps and computes wait times for event-loop scheduling.
- **Risks:** Integer arithmetic is defensive but complex; tuning heuristics for short transfers can affect perceived fairness/smoothness; negative token/debt behavior must be understood by callers.

## `sources/base-system/curl/lib/ratelimit.h`
- **Purpose:** Token bucket API and model definition.
- **Important symbols/config:** `struct Curl_rlimit` fields (`rate_per_sec`, `tokens`, `step_us`, `blocked`), wait/avail/drain/start/block interfaces.
- **Dependencies:** `curlx/timeval.h`.
- **Integration role:** Contract used by progress and transfer/request code to gate I/O.
- **Risks:** Misinterpreting `rate=0` as “disabled/unlimited unless blocked” can lead to unexpected behavior if callers expect strict throttling.

## `sources/base-system/curl/lib/request.c`
- **Purpose:** Per-request send/receive lifecycle manager (`SingleRequest`) with buffering, flushing, upload EOS/shutdown handling, and reset paths.
- **Important symbols/config:** `Curl_req_start/soft_reset/hard_reset/done/free`, send buffer pipeline (`req_send_buffer_add/flush`), `Curl_req_send_more`, abort/stop helpers, internal `req_set_upload_done`.
- **Dependencies:** client reader/writer stack, transfer send APIs, rate limiter block state, progress timers, bufq.
- **Integration role:** Core glue between protocol-layer request creation and transport-layer nonblocking I/O; ensures consistent upload completion semantics.
- **Risks:** State-flag interactions (`eos_read/eos_sent/upload_done/shutdown`) are delicate; partial send and buffered-header length tracking must stay in sync to avoid protocol corruption.

## `sources/base-system/curl/lib/request.h`
- **Purpose:** `SingleRequest` struct definition, I/O flag macros, and request lifecycle/send-control API.
- **Important symbols/config:** `REQ_IO_*`/`CURL_REQ_*` macros, `enum expect100`, `enum upgrade101`, large state surface in `struct SingleRequest`.
- **Dependencies:** `bufq.h`, `Curl_easy` internals.
- **Integration role:** Shared request-state contract for HTTP and other transfer-capable protocol code.
- **Risks:** High state density increases regression risk when adding protocol features; macro-based bit manipulation requires strict invariants across modules.

