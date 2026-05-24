# Research: sources/base-system/curl/docs/libcurl/curl_ws_start_frame.md

Source group: `group-001323-a64cfb1675c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/docs/libcurl/curl_url_get.md`
- **Purpose:** Getter API for extracting full URL or individual parts from a `CURLU` handle.
- **Important symbols/config:** `curl_url_get`, `CURLUPart` (`CURLUPART_URL`, `HOST`, `QUERY`, etc.), flags like `CURLU_URLDECODE`, `CURLU_PUNYCODE`, `CURLU_PUNY2IDN`, `CURLU_GET_EMPTY`, `CURLU_NO_GUESS_SCHEME`.
- **Dependencies:** Requires a populated `CURLU` from `curl_url_set`; returned strings require `curl_free`.
- **Integration role:** Read-side of URL API; paired with `curl_url_set` for parse/normalize/serialize workflows.
- **Risks:** Decode is byte-based and rejects decoded control bytes `< 32`; IDN behavior depends on build features; empty query/fragment semantics change with flags.
- **Study notes:** Good reference for normalization and IDN/punycode conversion behavior across versions (7.62.0+ with later flag additions).

## FILE: `sources/base-system/curl/docs/libcurl/curl_url_set.md`
- **Purpose:** Setter/parser API for full URLs or specific URL components in `CURLU`.
- **Important symbols/config:** `curl_url_set`, parts (`CURLUPART_*`), flags `CURLU_URLENCODE`, `CURLU_APPENDQUERY`, `CURLU_GUESS_SCHEME`, `CURLU_DEFAULT_SCHEME`, `CURLU_NON_SUPPORT_SCHEME`, `CURLU_NO_AUTHORITY`, `CURLU_PATH_AS_IS`, `CURLU_DISALLOW_USER`.
- **Dependencies:** Works on handles from `curl_url`/`curl_url_dup`; output checked via `CURLUcode`.
- **Integration role:** Write/parse half of URL API; prepares data consumed by `curl_url_get` or passed to transfers via `CURLOPT_CURLU`.
- **Risks:** Allows constructing combinations that may serialize into invalid full URLs; 8 MB input limit; IPv6 + `CURLU_URLENCODE` caveat.
- **Study notes:** Central for relative URL resolution, query appending semantics, and scheme inference rules.

## FILE: `sources/base-system/curl/docs/libcurl/curl_url_strerror.md`
- **Purpose:** Converts `CURLUcode` to human-readable strings.
- **Important symbols/config:** `curl_url_strerror(CURLUcode)`.
- **Dependencies:** Used alongside URL API return codes.
- **Integration role:** Error-reporting utility for URL parsing/manipulation paths.
- **Risks:** None significant; static message mapping only.
- **Study notes:** Complements `libcurl-errors` URL section for diagnostics.

## FILE: `sources/base-system/curl/docs/libcurl/curl_version.md`
- **Purpose:** Returns human-readable libcurl version/build string.
- **Important symbols/config:** `curl_version()`, MultiSSL display format.
- **Dependencies:** Runtime library build metadata.
- **Integration role:** Quick, coarse version reporting.
- **Risks:** Less structured than `curl_version_info`; parsing this string is brittle.
- **Study notes:** Doc explicitly recommends `curl_version_info` for program logic.

## FILE: `sources/base-system/curl/docs/libcurl/curl_version_info.md`
- **Purpose:** Structured runtime capability/version introspection.
- **Important symbols/config:** `curl_version_info(CURLVERSION_NOW)`, `curl_version_info_data`, `feature_names`, `protocols`, `age`-gated struct fields.
- **Dependencies:** Depends on actual linked libcurl build and optional libs (TLS, nghttp2, brotli, zstd, etc.).
- **Integration role:** Feature gating and compatibility checks at runtime.
- **Risks:** Accessing fields newer than returned `age` can crash/UB; deprecated `features` bitmask may lag newer named features.
- **Study notes:** Key for defensive coding in mixed-version deployments.

## FILE: `sources/base-system/curl/docs/libcurl/curl_ws_meta.md`
- **Purpose:** Exposes per-chunk WebSocket frame metadata during write callback processing.
- **Important symbols/config:** `curl_ws_meta`, `struct curl_ws_frame` (`flags`, `offset`, `bytesleft`, `len`), message/control flags (`CURLWS_TEXT/BINARY/CLOSE/PING/PONG/CONT`).
- **Dependencies:** Valid only inside `CURLOPT_WRITEFUNCTION` on WS traffic.
- **Integration role:** Metadata channel for callback-based WS receive model.
- **Risks:** Context-limited lifetime; application must reassemble fragmented frames and tolerate interleaved control frames.
- **Study notes:** Critical when using callback model instead of connect-only recv API.

## FILE: `sources/base-system/curl/docs/libcurl/curl_ws_recv.md`
- **Purpose:** Pull WebSocket payload data from an established WS connection.
- **Important symbols/config:** `curl_ws_recv`, out params `recv` and `meta`, `meta->bytesleft`, `CURLE_AGAIN`, `CURLE_GOT_NOTHING`.
- **Dependencies:** Requires connect-only WS setup (`CURLOPT_CONNECT_ONLY=2` + `curl_easy_perform`).
- **Integration role:** Receive primitive for explicit, application-driven WS loops.
- **Risks:** Must handle partial frame delivery and message fragmentation; zero-length reads consume empty frames; easy to mishandle control frame interleaving.
- **Study notes:** Treat as nonblocking-style API even in synchronous programs.

## FILE: `sources/base-system/curl/docs/libcurl/curl_ws_send.md`
- **Purpose:** Send WS payload chunks/frames over established WS connection.
- **Important symbols/config:** `curl_ws_send`, `sent`, `fragsize`, `flags`, `CURLWS_OFFSET`, frame type flags.
- **Dependencies:** Established WS session; optional raw mode affects flag usage.
- **Integration role:** Send primitive for connect-only WS model and custom framing.
- **Risks:** Partial sends require loop/retry; offset/fragsize contract must be exact for split-frame sends; callback-context calls can block.
- **Study notes:** Distinguish “fragmented message” (`CURLWS_CONT`) from “partial payload delivery in one API call”.

## FILE: `sources/base-system/curl/docs/libcurl/curl_ws_start_frame.md`
- **Purpose:** Start explicit WS frame headers when sending via read-callback upload model.
- **Important symbols/config:** `curl_ws_start_frame(curl, flags, frame_len)`; used with `CURLOPT_READFUNCTION`.
- **Dependencies:** WS transfer with upload callback; not allowed in raw mode.
- **Integration role:** Enables non-default frame type/length in callback-driven send path.
- **Risks:** Fails if prior frame payload not fully consumed by libcurl; `readcb` return `0` semantics change when this API is used.
- **Study notes:** Bridges generic upload callback semantics to WS-aware framing.

## FILE: `sources/base-system/curl/docs/libcurl/libcurl-easy.md`
- **Purpose:** Overview of easy interface lifecycle.
- **Important symbols/config:** `curl_easy_init`, `curl_easy_setopt`, `curl_easy_perform`, `curl_easy_cleanup`, `CURLOPT_URL`, `CURLOPT_VERBOSE`.
- **Dependencies:** Global init expectations from core libcurl docs.
- **Integration role:** Baseline single-transfer blocking model used everywhere else.
- **Risks:** Misunderstanding sticky options and handle reuse can cause state leaks/bugs.
- **Study notes:** Concise onboarding map before tutorial-level detail.

## FILE: `sources/base-system/curl/docs/libcurl/libcurl-env-dbg.md`
- **Purpose:** Debug-build-only environment variables affecting libcurl behavior.
- **Important symbols/config:** fault injection/timing/network knobs like `CURL_DBG_SOCK_*`, resolver knobs, WS chunk simulation vars, trace toggles.
- **Dependencies:** Only effective on debug-enabled libcurl builds.
- **Integration role:** Test harness and chaos/failure simulation support.
- **Risks:** Not for production; behavior unstable and internal-only by design.
- **Study notes:** Valuable for reproducing edge cases in CI and protocol robustness testing.

## FILE: `sources/base-system/curl/docs/libcurl/libcurl-env.md`
- **Purpose:** Runtime environment variables recognized by libcurl in normal builds.
- **Important symbols/config:** `[scheme]_proxy`, `ALL_PROXY`, `NO_PROXY`, `CURL_SSL_BACKEND`, `HOME`, `USERPROFILE`, `NETRC`, `SSLKEYLOGFILE`.
- **Dependencies:** Proxy selection and netrc behavior are transfer-option sensitive.
- **Integration role:** External configuration channel that can override/default runtime behavior.
- **Risks:** Environment-driven proxy/credential leakage and unexpected routing if unsanitized.
- **Study notes:** Essential for secure sandboxing and reproducible runtime configuration.

## FILE: `sources/base-system/curl/docs/libcurl/libcurl-errors.md`
- **Purpose:** Master catalog of libcurl error enums and meanings (`CURLcode`, `CURLMcode`, `CURLSHcode`, `CURLUcode`, `CURLHcode`).
- **Important symbols/config:** Numerous `CURLE_*`/`CURLM_*`/etc; recommends `CURLOPT_ERRORBUFFER` and strerror helpers.
- **Dependencies:** Applies across easy/multi/share/url/header APIs.
- **Integration role:** Canonical reference for error handling and diagnostics.
- **Risks:** Obsolete codes still listed; callers must not rely on historical behavior.
- **Study notes:** Pair with API-specific docs for context-specific retry/abort policies.

## FILE: `sources/base-system/curl/docs/libcurl/libcurl-multi.md`
- **Purpose:** Overview of multi interface (select-style and multi_socket event style).
- **Important symbols/config:** `curl_multi_*`, `curl_multi_poll`, `curl_multi_fdset`, `curl_multi_socket_action`, socket/timer callbacks, `curl_multi_info_read`.
- **Dependencies:** Uses easy handles as transfer units.
- **Integration role:** Concurrency/scalability core for many simultaneous transfers.
- **Risks:** Must manage handle lifetimes explicitly; some operations still block (resolver/file/telnet caveats).
- **Study notes:** Defines architecture for event-loop integrations (epoll/kqueue/libevent).

## FILE: `sources/base-system/curl/docs/libcurl/libcurl-security.md`
- **Purpose:** Threat model and hardening guidance for libcurl consumers.
- **Important symbols/config:** Security-sensitive options and patterns (`CURLOPT_FOLLOWLOCATION`, protocol allowlists, TLS verify, redirect/proxy controls, callbacks for socket prereq).
- **Dependencies:** Cross-cuts URL parsing, auth, proxies, cookies, file protocol, FTP model.
- **Integration role:** Security baseline for application policy decisions around libcurl.
- **Risks:** Explicitly documents SSRF, credential leakage, header injection, local resource access, redirect abuse, unsafe auth modes, long-lived cert issues.
- **Study notes:** One of the most important docs for production threat mitigation and secure defaults.

## FILE: `sources/base-system/curl/docs/libcurl/libcurl-share.md`
- **Purpose:** Overview of share interface for cross-handle state sharing.
- **Important symbols/config:** `curl_share_init`, `curl_share_setopt`, `CURLOPT_SHARE`, lock/unlock callbacks.
- **Dependencies:** Easy handles attach/detach share objects.
- **Integration role:** Shared DNS/cookies/TLS sessions/connection cache across transfers.
- **Risks:** Caller-provided synchronization required in multithreaded use; unsafe shared items called out elsewhere.
- **Study notes:** Performance and consistency feature, but thread correctness is application responsibility.

## FILE: `sources/base-system/curl/docs/libcurl/libcurl-thread.md`
- **Purpose:** Thread-safety rules and exceptions.
- **Important symbols/config:** “no handle sharing concurrently”, share-lock callbacks, `CURLOPT_NOSIGNAL`, resolver/TLS caveats, global init safety notes.
- **Dependencies:** OS resolver/thread behavior and TLS backend behavior.
- **Integration role:** Concurrency contract for all libcurl API usage.
- **Risks:** Misusing handles across threads, signal races, pre-init `curl_version_info` unsafety, non-thread-safe options.
- **Study notes:** Mandatory reading before multi-threaded architecture decisions.

## FILE: `sources/base-system/curl/docs/libcurl/libcurl-tutorial.md`
- **Purpose:** End-to-end programming tutorial covering build, init, easy/multi usage, callbacks, auth, cookies, proxies, uploads, MIME, customization.
- **Important symbols/config:** Broad API coverage (`curl_easy_setopt` options, MIME APIs, proxy/auth settings, progress/debug callbacks).
- **Dependencies:** References most major libcurl subsystems.
- **Integration role:** Practical “how to” companion to terse manpages.
- **Risks:** Large scope; examples must be adapted for secure defaults (TLS verify, credential handling, redirect control).
- **Study notes:** Best single narrative source for onboarding and migration from legacy form API to MIME API.

## FILE: `sources/base-system/curl/docs/libcurl/libcurl-url.md`
- **Purpose:** URL API overview for parse/set/get/dup/cleanup flows.
- **Important symbols/config:** `curl_url`, `curl_url_set`, `curl_url_get`, `curl_url_dup`, `CURLU_APPENDQUERY`, encode/decode flags.
- **Dependencies:** URL API family and `curl_free`.
- **Integration role:** Unified URL manipulation layer aligned with libcurl parser semantics.
- **Risks:** Part-wise setting can create combinations that fail when serialized as a full URL.
- **Study notes:** Recommended mitigation for RFC3986-vs-browser parsing mismatches inside apps.

## FILE: `sources/base-system/curl/docs/libcurl/libcurl-ws.md`
- **Purpose:** WebSocket subsystem overview and usage models.
- **Important symbols/config:** `ws://`/`wss://`, callback model vs `CURLOPT_CONNECT_ONLY=2` model, `curl_ws_recv/send/meta`, `CURLOPT_WS_OPTIONS`, raw mode.
- **Dependencies:** HTTP upgrade path and easy-handle transfer lifecycle.
- **Integration role:** High-level entry point tying together WS-specific manpages.
- **Risks:** No extension support; application must handle fragmentation/control-frame ordering correctly.
- **Study notes:** Clarifies model selection tradeoffs and auto-PONG behavior.

## FILE: `sources/base-system/curl/docs/libcurl/libcurl.m4`
- **Purpose:** Autoconf macro (`LIBCURL_CHECK_CONFIG`) to detect usable libcurl, version/features/protocols, and export build flags.
- **Important symbols/config:** `LIBCURL`, `LIBCURL_CPPFLAGS`, `HAVE_LIBCURL`, `LIBCURL_FEATURE_*`, `LIBCURL_PROTOCOL_*`, `curl-config` probing logic.
- **Dependencies:** Autoconf/Automake environment, `curl-config`, compile/link checks.
- **Integration role:** Build-system integration for portable C projects.
- **Risks:** Fallback assumptions when `curl-config` missing can over-assume protocol availability; feature detection tied to script correctness.
- **Study notes:** Useful template for legacy autotools projects needing libcurl capability macros.

## FILE: `sources/base-system/curl/docs/libcurl/mksymbolsmanpage.pl`
- **Purpose:** Generates `libcurl-symbols` manpage from symbol/version input.
- **Important symbols/config:** `nameref()` maps symbol prefixes (`CURLOPT_`, `CURLE_`, `CURLWS_`, etc.) to relevant manpages; honors `SOURCE_DATE_EPOCH`.
- **Dependencies:** Perl runtime, POSIX `strftime`, input symbol list format.
- **Integration role:** Documentation tooling for API symbol lifecycle reporting.
- **Risks:** Mapping table must be maintained as new symbol families appear; stale mappings degrade doc cross-references.
- **Study notes:** Good example of deterministic doc generation and symbol taxonomy logic.

## FILE: `sources/base-system/curl/docs/libcurl/libcurl.md`
- **Purpose:** Top-level libcurl overview linking easy/multi/share/url/ws and global init behavior.
- **Important symbols/config:** `curl_easy_*`, `curl_multi_*`, `curl_global_init/cleanup`, `curl_global_sslset`, `curl_version_info`.
- **Dependencies:** Serves as umbrella over all major interface families.
- **Integration role:** Primary conceptual map of how transfer and support interfaces fit together.
- **Risks:** Incorrect global init/cleanup sequencing in multi-threaded modular programs can cause subtle failures.
- **Study notes:** Strong foundation doc for architecture-level understanding before diving into subsystem manpages.

