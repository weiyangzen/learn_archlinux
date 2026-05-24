# Research: sources/base-system/curl/lib/urlapi-int.h

Source group: `group-001346-59e47f9d8830`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/lib/url.c`
- **Purpose:** Core easy-handle and connection orchestration layer: initializes/cleans `Curl_easy`, parses transfer URL into connection intent, chooses reuse vs new connection, applies proxy/auth/login/HSTS/Alt-Svc rules, and kicks off protocol setup.
- **Important symbols/configuration:** `Curl_open`, `Curl_close`, `Curl_connect`, `Curl_init_userdefined`, `Curl_conn_free`, `Curl_conn_seems_dead`, `Curl_conn_upkeep`, `Curl_parse_login_details`, `Curl_uc_to_curlcode`, `url_find_or_create_conn`. Reuse matching pipeline is split into many `url_match_*` helpers. Compile-time gates heavily alter behavior (`CURL_DISABLE_*`, `USE_NTLM`, `USE_SPNEGO`, `USE_HTTP2/3`, `USE_UNIX_SOCKETS`, `USE_SSL`, proxy flags).
- **Dependencies:** Depends on URL API (`urlapi-int.h`/`curl_url_*`), peer/creds abstractions, connection pool/cache, TLS config matching, protocol handlers (`conn->scheme->run->...`), auth modules, cookies/HSTS/Alt-Svc, and multi interface.
- **Integration role:** This is the bridge between per-transfer options (`data->set`) and reusable transport objects (`connectdata`). It normalizes policy (auth scope, proxy/env precedence, TLS constraints) before protocol `DO` execution.
- **Risks:** High branch complexity in reuse matching can cause subtle regressions (auth state, proxy tunnel rules, ALPN/multiplex eligibility). Security-sensitive env proxy behavior (`HTTP_PROXY` special case) and credential-source precedence are easy to break. Lifetime ownership is delicate (`needle` conversion, attach/detach, hash/meta destructors).
- **Study notes:** Trace primary path in order: `Curl_connect` -> `url_find_or_create_conn` -> `url_create_needle` -> `parseurlandfillconn` + proxy/login setup -> reuse match (`Curl_cpool_find`) -> `Curl_init_do`. For debugging reuse bugs, instrument `url_match_conn` stages and `infof` branches.

### `sources/base-system/curl/lib/url.h`
- **Purpose:** Internal interface contract for URL/connection lifecycle services implemented in `url.c`.
- **Important symbols/configuration:** Declares lifecycle APIs (`Curl_open/close/connect/init_do`), login parse helper, connection health/upkeep helpers, easy/conn metadata KV APIs with destructors, and HTTP2/3 priority helpers behind feature guards.
- **Dependencies:** Tied to `Curl_easy`, `connectdata`, `CURLUcode`, and hash metadata destructor semantics.
- **Integration role:** Central include point for other lib modules that need connection creation/teardown, URL error mapping, or metadata hooks.
- **Risks:** Header-level feature macros (`USE_HTTP2/3`, `USE_NGHTTP2`) change available API surface; callers must compile with matching feature set.
- **Study notes:** Keep this file in sync with `url.c` exported internals; metadata APIs are ownership-transferring and destructor-driven.

### `sources/base-system/curl/lib/urlapi-int.h`
- **Purpose:** Internal URL API model and helpers shared by URL parser/formatter code.
- **Important symbols/configuration:** `struct Curl_URL` (encoded component store + flags like `guessed_scheme`, `query_present`), host classification constants (`HOST_*`), query-state constants, `Curl_is_absolute_url`, `Curl_url_set_authority`, `Curl_junkscan`, `Curl_url_same_origin`.
- **Dependencies:** Builds on public `<curl/urlapi.h>` but adds private representation details not exposed to external API users.
- **Integration role:** Provides the internal contract used by `urlapi.c` and consumers needing low-level URL semantics beyond public `CURLU`.
- **Risks:** Internal/public semantic drift can cause subtle API mismatches, especially around encoding and “empty but present” query/fragment flags.
- **Study notes:** Treat `struct Curl_URL` fields as URL-encoded storage by default; many call paths rely on that invariant.

### `sources/base-system/curl/lib/urlapi.c`
- **Purpose:** Full `CURLU` implementation: parse, validate, normalize, mutate, serialize, and resolve relative URLs.
- **Important symbols/configuration:** `curl_url`, `curl_url_cleanup`, `curl_url_dup`, `curl_url_get`, `curl_url_set`; parser pipeline (`parseurl`, `parse_scheme`, `parse_authority`, `parse_port`, `parse_file`, `handle_path/query/fragment`); normalization helpers (`ipv4_normalize`, `ipv6_parse`, `dedotdotify`, `urlencode_str`); relative resolution (`redirect_url`); origin check (`Curl_url_same_origin`).
- **Dependencies:** Uses scheme registry (`Curl_get_scheme`), IDN encode/decode, inet pton/ntop, escaping/urldecode utilities, dynamic buffers, and public CURLU flags (`CURLU_*`).
- **Integration role:** Canonical URL normalization layer feeding connection setup and user-facing URL APIs; errors map into fine-grained `CURLUcode`.
- **Risks:** Legacy-compatible behaviors (IPv4 non-decimal forms, scheme guessing, file URL special cases) are intentional but security-sensitive. Encoding flags (`CURLU_URLENCODE`, `CURLU_PATH_AS_IS`, append query) materially change output and can surprise callers.
- **Study notes:** `UNITTEST`-tagged functions mark key logic seams. When investigating parse bugs, inspect `parseurl` stage transitions and whether parts are stored encoded vs decoded.

### `sources/base-system/curl/lib/urldata.h`
- **Purpose:** Core internal data model for libcurl runtime state: easy handle, connection object, user options, protocol/auth/progress state, and shared constants.
- **Important symbols/configuration:** `struct Curl_easy`, `struct connectdata`, `struct UserDefined`, `struct UrlState`, `struct PureInfo`, `struct ConnectBits`, `struct proxy_info`; protocol/transport constants (`TRNSPRT_*`, `FIRSTSOCKET`); limits (`CURL_MAX_INPUT_LENGTH`, buffer defaults); option string enums (`enum dupstring`, `enum dupblob`).
- **Dependencies:** Includes most subsystem headers (auth, cookies, request, protocol modules, TLS, resolver, connection filters), making it a central internal type hub.
- **Integration role:** Defines ownership/lifetime boundaries used by nearly every lib module. `url.c`, transfer logic, TLS, auth, and connection pool all mutate these structures.
- **Risks:** Very high coupling and conditional compilation density (`#ifdef` matrix). Ownership errors are easy (many pointers, shared/link semantics, per-connection vs per-transfer creds). Bitfield/state interactions can be hard to reason about under feature variance.
- **Study notes:** Read by strata: constants/macros -> `connectdata` lifecycle fields -> `UrlState` transient fields -> `UserDefined` persisted options. Tracking where a value lives (`set` vs `state` vs `conn`) is key to debugging.

### `sources/base-system/curl/lib/version.c`
- **Purpose:** Builds user-visible version/capability reporting (`curl_version`, `curl_version_info`) from compile-time features plus runtime library probes.
- **Important symbols/configuration:** `curl_version`, `curl_version_info`, `supported_protocols[]`, `features_table[]`, feature presence probes (`idn_present`, `https_proxy_present`, `ech_present`), per-lib version formatters (brotli/zstd/psl/idn).
- **Dependencies:** Optional third-party libs and curl subsystems (`vtls`, `http2`, QUIC, SSH, LDAP, zlib/brotli/zstd/idn/psl/gsasl/ares, etc.) behind `#ifdef` gates.
- **Integration role:** Exposes canonical capability metadata to applications (feature bitmask, feature name list, protocol list, backend versions).
- **Risks:** Mutable static buffers/arrays are reused each call; correctness depends on stable initialization and expected libcurl threading model. Feature tables must stay alphabetically/documentation aligned.
- **Study notes:** `features_table` is the authoritative map from build/runtime checks to exported feature flags/names; protocol list is compile-time only, feature bitmask is built at runtime.

