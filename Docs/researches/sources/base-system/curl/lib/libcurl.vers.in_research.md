# Research: sources/base-system/curl/lib/libcurl.vers.in

Source group: `group-001340-63ad3bdb5856`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/lib/imap.c`
- **Purpose**: Full IMAP protocol engine for libcurl (connect/auth, mailbox ops, fetch/search/list, append upload, logout), including URL parsing and request/response state machine.
- **Important symbols/config**: `imapstate` enum (`IMAP_SERVERGREET`..`IMAP_APPEND_FINAL`), `struct imap_conn` (connection-scoped state), `struct IMAP` (easy-handle request state), `CURL_META_IMAP_CONN`/`CURL_META_IMAP_EASY` metadata keys, `saslimap` callbacks, `Curl_protocol_imap` vtable.
- **Dependencies**: Pingpong framework (`Curl_pp_*`), SASL (`Curl_sasl_*`), TLS (`Curl_ssl_cfilter_add`, `Curl_conn_connect`), MIME upload plumbing (`Curl_creader_set_mime`, `Curl_mime_prepare_headers`), URL decode/parsing helpers, progress/xfer setup.
- **Integration role**: Bridges libcurl generic transfer lifecycle (`connect`, `do`, `doing`, `done`, `disconnect`) to IMAP semantics; supports both blocking and multi/nonblocking progress.
- **Risks/edge cases**: Complex response parsing (tagged/untagged/continuation and literals), mailbox/UIDVALIDITY consistency handling, STARTTLS/PREAUTH interaction, custom command filtering logic, custom FETCH listing detection heuristics, many state transitions sensitive to malformed server replies.
- **Study notes**: Trace execution via `imap_perform*` + `imap_state_*_resp`; pay attention to how `imap_done()` handles post-transfer final responses (`FETCH_FINAL`/`APPEND_FINAL`).

## `sources/base-system/curl/lib/imap.h`
- **Purpose**: Minimal IMAP protocol public-internal header.
- **Important symbols/config**: Auth type flags `IMAP_TYPE_CLEARTEXT`, `IMAP_TYPE_SASL`, values `IMAP_TYPE_NONE`, `IMAP_TYPE_ANY`; `extern Curl_protocol_imap` behind `!CURL_DISABLE_IMAP`.
- **Dependencies**: Included by IMAP implementation and protocol registration points.
- **Integration role**: Centralizes auth preference bitmask contract used by URL option parsing and auth fallback logic.
- **Risks**: Small surface, but bitmask semantics must stay aligned with `imap.c`.
- **Study notes**: Read together with `imap_parse_url_options()` and auth path in `imap_perform_authentication()`.

## `sources/base-system/curl/lib/ldap.c`
- **Purpose**: LDAP protocol handler implementation for non-OpenLDAP build path (`!USE_OPENLDAP`), including URL parse, bind, search, and response emission to client body.
- **Important symbols/config**: `ldap_do()` main flow; conditional backends (`USE_WIN32_LDAP`, `USE_WINDOWS_SSPI`); fallback URL parser (`ldap_url_parse_low`) when `HAVE_LDAP_URL_PARSE` missing; protocol export `Curl_protocol_ldap`; version reporting `Curl_ldap_version`.
- **Dependencies**: Platform LDAP SDKs (`ldap.h`/WinLDAP), optional TLS LDAP options, libcurl connection/creds/progress/write APIs, base64 helper for `;binary` attrs.
- **Integration role**: Single-shot protocol path (no reusable connection state machine) that performs connect/bind/search/output and then forces `connclose`.
- **Risks/edge cases**: Heavy compile-time branching across LDAP stacks, TLS option compatibility differences, UTF-8/TCHAR conversions on Windows, LDAPv3→v2 fallback behavior, manual URL parsing correctness for no-`ldap_url_parse` builds.
- **Study notes**: Validate behavior per platform macro set; focus on bind/auth path and TLS option error handling branches.

## `sources/base-system/curl/lib/libcurl.def`
- **Purpose**: Windows export definition list for libcurl DLL symbols.
- **Important symbols/config**: Explicit exported API set (`curl_easy_*`, `curl_multi_*`, `curl_url_*`, mime/ws/share/global APIs, etc.).
- **Dependencies**: Windows linker build pipeline.
- **Integration role**: Defines ABI-visible symbol surface on Windows regardless of object symbol visibility defaults.
- **Risks**: Missing/new API mismatch can break runtime linking or unintentionally hide APIs.
- **Study notes**: Compare against public headers when auditing ABI changes.

## `sources/base-system/curl/lib/libcurl.rc`
- **Purpose**: Windows resource metadata for `libcurl.dll` version/product information.
- **Important symbols/config**: `RC_VERSION` from `curlver.h`, debug flag branching (`DEBUGBUILD`/`UNITTESTS`), string fields (`CompanyName`, `FileVersion`, `License`, etc.).
- **Dependencies**: Windows resource compiler and version macros from public curl headers.
- **Integration role**: Embeds OS-visible file/product metadata in DLL.
- **Risks**: Version string drift if macros/build metadata inconsistent.
- **Study notes**: Mostly packaging metadata, not runtime logic.

## `sources/base-system/curl/lib/libcurl.vers.in`
- **Purpose**: ELF symbol version script template.
- **Important symbols/config**: Version node `CURL_@...@`, `global: curl_*; local: *;`.
- **Dependencies**: Build-time substitution of versioned-symbol variables; linker version-script support.
- **Integration role**: Controls exported symbols and symbol versioning on Unix-like shared builds.
- **Risks**: Over-broad/under-broad export patterns impact ABI stability and symbol collisions.
- **Study notes**: Correlate with distro/toolchain symbol-version policies.

## `sources/base-system/curl/lib/llist.c`
- **Purpose**: Internal doubly-linked list implementation with optional element destructor and debug integrity patterns.
- **Important symbols/config**: `Curl_llist_*`, `Curl_node_*`, debug sentinels (`LLISTINIT`, `NODEINIT`, `NODEREM`), `Curl_node_take_elem` (remove without destructor).
- **Dependencies**: `llist.h`, core debug/assert macros.
- **Integration role**: Generic container used by other internal subsystems for intrusive node storage.
- **Risks/edge cases**: API misuse if nodes reused across lists or removed twice; destructor callback side effects; behavior differs in debug due to init guards.
- **Study notes**: Distinguish `Curl_node_remove()` (calls dtor) vs `Curl_node_take_elem()` (does not).

## `sources/base-system/curl/lib/llist.h`
- **Purpose**: Internal list type definitions and API declarations.
- **Important symbols/config**: `struct Curl_llist`, `struct Curl_llist_node`, `Curl_llist_dtor`, accessor/mutation APIs.
- **Dependencies**: `curl_setup.h`; used by many internals.
- **Integration role**: Encapsulates list internals behind functions; debug fields only in `DEBUGBUILD`.
- **Risks**: Direct member access bypasses invariants (header explicitly warns against it).
- **Study notes**: Treat node as embedded member in owning objects.

## `sources/base-system/curl/lib/macos.c`
- **Purpose**: macOS-specific init workaround for IPv4-literal to IPv6-literal conversion behavior.
- **Important symbols/config**: `Curl_macos_init()` compiled only under `CURL_MACOS_CALL_COPYPROXIES`; calls `SCDynamicStoreCopyProxies`.
- **Dependencies**: SystemConfiguration framework.
- **Integration role**: Early platform init side-effect hook; intentionally ignores proxy values.
- **Risks**: Platform-specific behavior dependency not obvious without comment context.
- **Study notes**: No-op on non-matching build targets.

## `sources/base-system/curl/lib/macos.h`
- **Purpose**: Declaration/inline-stub wrapper for macOS init hook.
- **Important symbols/config**: `Curl_macos_init()` real declaration vs macro returning `CURLE_OK`.
- **Dependencies**: `curl_setup.h` feature macro.
- **Integration role**: Keeps callers platform-agnostic.
- **Risks**: Low; macro/function duality can affect debugging/symbol lookup.
- **Study notes**: Check where global init path invokes this.

## `sources/base-system/curl/lib/md4.c`
- **Purpose**: MD4 digest backend abstraction for NTLM core usage.
- **Important symbols/config**: `Curl_md4it()`, backend selection via `USE_OPENSSL`/`USE_WOLFSSL`/Apple CommonCrypto/WinCrypto/GnuTLS or built-in fallback implementation.
- **Dependencies**: Crypto provider headers/APIs; `USE_CURL_NTLM_CORE`.
- **Integration role**: Supplies MD4 primitive needed by NTLM flows when enabled.
- **Risks**: Legacy algorithm; backend availability/deprecation differences (notably OpenSSL 3 MD4 deprecation), platform-specific API failure handling.
- **Study notes**: Built-in implementation mirrors classic public-domain code; confirm compile-time path in target build.

## `sources/base-system/curl/lib/md5.c`
- **Purpose**: MD5 and HMAC-MD5 implementations/abstraction for Digest auth and NTLM (non-SSPI path).
- **Important symbols/config**: `Curl_HMAC_MD5`, `Curl_DIGEST_MD5`, `Curl_md5it`, streaming context API (`Curl_MD5_init/update/final`), multiple backend selections (GnuTLS/OpenSSL/wolfSSL/mbedTLS/CommonCrypto/WinCrypto/fallback).
- **Dependencies**: `curl_md5.h`, `curl_hmac.h`, selected crypto library.
- **Integration role**: Central MD5 provider for auth code paths needing digest primitives.
- **Risks**: Backend-specific init/final error semantics, deprecated MD5 APIs in some providers, strict compile guards can change behavior across builds.
- **Study notes**: Compare with call sites in Digest/NTLM modules to understand one-shot vs streaming usage.

## `sources/base-system/curl/lib/memdebug.c`
- **Purpose**: Debug allocator/socket/file wrapper layer for memory/resource tracking and fault injection when `CURL_MEMDEBUG` is enabled.
- **Important symbols/config**: `curl_dbg_malloc/calloc/realloc/free`, `curl_dbg_memdebug`, `curl_dbg_memlimit`, `curl_dbg_log`, socket/file wrappers, optional mutex (`USE_MUTEX`) and backtrace (`USE_BACKTRACE`) support.
- **Dependencies**: Core allocator wrappers, threading primitives, optional `libbacktrace`, stdio/socket APIs.
- **Integration role**: Replaces normal low-level ops in debug builds to log lifecycle and simulate OOM at controlled allocation counts.
- **Risks/edge cases**: Not intended for multithreaded test programs (explicit comment), global state/log buffering, reliance on atexit for flush, wrapper correctness must match system semantics.
- **Study notes**: Useful for reproducing leak/OOM paths; inspect `countcheck()` and logging format when analyzing failures.

## `sources/base-system/curl/lib/mime.c`
- **Purpose**: Full MIME tree construction, header generation, transfer encoding, streaming readback, rewind/pause handling, and client-reader integration for HTTP/SMTP/IMAP uploads.
- **Important symbols/config**: `curl_mime_*` public APIs, internal `mimestate` and `mimekind`, encoders (`7bit`, `8bit`, `binary`, `base64`, `quoted-printable`), recursive read functions with `MAX_MIME_LEVELS`, `Curl_creader_set_mime` + `cr_mime` reader type.
- **Dependencies**: `mime.h`, slist, dynbuf, base64, random boundary generation, transfer/reader framework, filesystem/stat/fopen helpers.
- **Integration role**: Converts MIME graph to streamed bytes with protocol-specific header strategy (`MIMESTRATEGY_FORM` vs `MIMESTRATEGY_MAIL`), used by upload-capable protocols.
- **Risks/edge cases**: Deep nesting recursion limits, partial-buffer encoder behavior (`STOP_FILLING`), unknown sizes (`-1`) impacting content length, rewind requirements for retries, header override interactions between user and generated headers, platform-specific file size/open behavior (notably VMS path).
- **Study notes**: Follow `Curl_mime_prepare_headers()` and `Curl_mime_read()` state transitions; `cr_mime_read()` has small-buffer workaround to avoid base64 stalling loops.

## `sources/base-system/curl/lib/mime.h`
- **Purpose**: MIME internal data model and function contracts.
- **Important symbols/config**: constants (`MIME_BOUNDARY_*`, `MAX_ENCODED_LINE_LENGTH`), flags (`MIME_USERHEADERS_OWNER`, `MIME_BODY_ONLY`, `MIME_FAST_READ`), enums (`mimekind`, `mimestate`, `mimestrategy`), structs (`curl_mime`, `curl_mimepart`, encoder state), compile-time stubs when MIME disabled.
- **Dependencies**: Shared across MIME implementation and protocol integrations.
- **Integration role**: Defines how multipart trees and readback state are represented across libcurl internals.
- **Risks**: ABI/behavior coupling with `mime.c`; wrong flag/state use can corrupt stream generation.
- **Study notes**: Understand ownership fields (`*_OWNER`, callback/freefunc/arg) before modifying lifecycle logic.

## `sources/base-system/curl/lib/mprintf.c`
- **Purpose**: libcurl’s custom printf-family implementation (`curl_mprintf`, `curl_msnprintf`, `curl_maprintf`, dynbuf-backed variants).
- **Important symbols/config**: parser (`parsefmt`, positional `$` support, width/precision argument handling), output segments (`outsegment`), value typing (`va_input`/`FormatType`), format emitters (`out_number`, `out_double`, `out_string`, `out_pointer`).
- **Dependencies**: dynbuf, string parse helpers, platform snprintf compatibility (`curlx_win32_snprintf`).
- **Integration role**: Provides portable, controlled formatting behavior used across library code, including allocation-backed formatting.
- **Risks/edge cases**: Complexity in format parsing rules (especially positional args and width/precision indirection), finite parameter/segment caps (`128`), floating formatting delegated to platform `snprintf`.
- **Study notes**: Error codes from parse stage are internal; parser enforces no argument gaps and no mixed invalid positional usage.

