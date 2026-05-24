# Research: sources/base-system/curl/include/curl/typecheck-gcc.h

Source group: `group-001331-b25d5d0537fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/include/curl/Makefile.am`
- **Purpose:** Automake install/check rules for public curl headers under `$(includedir)/curl`.
- **Important symbols/config:** `pkginclude_HEADERS` defines shipped headers; `pkgincludedir` sets install path; `checksrc` runs `scripts/checksrc.pl` on this header set; `DEBUGBUILD` + `NOT_CURL_CI` conditionally hooks `checksrc` into `all-local`.
- **Dependencies:** Automake variables, Perl, `checksrc.pl`, top-level build vars like `top_srcdir`, `V`.
- **Integration role:** Build-system gate that enforces header style/quality, especially in debug local builds.
- **Risks:** `checksrc` behavior differs by CI/debug flags, so style regressions can slip if checks are skipped.
- **Study notes:** Trace `NOT_CURL_CI`/`DEBUGBUILD` definitions in configure files to understand when header linting is active.

## `sources/base-system/curl/include/curl/curl.h`
- **Purpose:** Primary public libcurl API header; defines core types, enums, option IDs, info IDs, callbacks, constants, and high-level API declarations.
- **Important symbols/config:** `CURL_EXTERN` linkage/export logic; `curl_socket_t`, `curl_off_t` usage; `CURLcode`, `CURLoption`, `CURLINFO`; deprecation macros (`CURL_DEPRECATED`, `CURL_NO_OLDIES`), protocol/auth/SSL option bitmasks, callback typedefs.
- **Dependencies:** Includes `curlver.h`, `system.h`, and later `easy.h`, `multi.h`, `urlapi.h`, `options.h`, `header.h`, `websockets.h`, `mprintf.h`; platform headers (`winsock2.h`, `sys/socket.h`, etc.).
- **Integration role:** Contract boundary between user code and libcurl ABI/API; keeps numeric IDs stable and supports old aliases for compatibility.
- **Risks:** Very high compatibility sensitivity; changing enum values/order/macros can break ABI or existing apps; heavy macro logic is compiler/platform fragile.
- **Study notes:** Focus on numeric ID allocation patterns (`CURLOPTTYPE_*` ranges), deprecation strategy, and how `CURL_NO_OLDIES` trims legacy surface.

## `sources/base-system/curl/include/curl/curlver.h`
- **Purpose:** Isolated libcurl version metadata header.
- **Important symbols/config:** `LIBCURL_VERSION`, `LIBCURL_VERSION_NUM`, major/minor/patch macros, `CURL_VERSION_BITS`, `CURL_AT_LEAST_VERSION`.
- **Dependencies:** None beyond preprocessor use; generated/release-managed values.
- **Integration role:** Compile-time version gating for consumers and internal conditional API usage.
- **Risks:** Mismatch between string and numeric version breaks feature checks and downstream guards.
- **Study notes:** Prefer `LIBCURL_VERSION_NUM`/`CURL_AT_LEAST_VERSION` for code conditions over string parsing.

## `sources/base-system/curl/include/curl/easy.h`
- **Purpose:** Public “easy” transfer interface declarations.
- **Important symbols/config:** `struct curl_blob` and `CURL_BLOB_COPY/NOCOPY`; lifecycle and I/O APIs (`curl_easy_init`, `setopt`, `perform`, `cleanup`, `getinfo`, `send/recv`, `upkeep`).
- **Dependencies:** Relies on core types (`CURL`, `CURLcode`, `CURLoption`, `CURLINFO`) defined via `curl.h`.
- **Integration role:** Minimal operational API layer most applications call directly.
- **Risks:** Varargs `curl_easy_setopt/getinfo` are type-unsafe without helper macros/typecheck layer.
- **Study notes:** Pair with `typecheck-gcc.h` and `options.h` to understand safer option usage.

## `sources/base-system/curl/include/curl/header.h`
- **Purpose:** Public API for structured header retrieval from completed/in-flight transfers.
- **Important symbols/config:** `struct curl_header`; origin flags (`CURLH_HEADER`, `CURLH_TRAILER`, etc.); `CURLHcode`; `curl_easy_header`, `curl_easy_nextheader`.
- **Dependencies:** Uses `CURL`, `CURL_EXTERN`, and size types from core headers.
- **Integration role:** Higher-level alternative to raw header callbacks for querying normalized header data.
- **Risks:** Caller must handle missing indices/origins and request scoping correctly (`request` parameter semantics matter).
- **Study notes:** Compare with classic `CURLOPT_HEADERFUNCTION` flow to understand when each model is preferable.

## `sources/base-system/curl/include/curl/mprintf.h`
- **Purpose:** Declares curl-prefixed printf-family functions.
- **Important symbols/config:** `curl_mprintf`/`curl_maprintf` family; compiler format-check attribute macro `CURL_TEMP_PRINTF`.
- **Dependencies:** `stdarg.h`, `stdio.h`, `curl.h` (`CURL_EXTERN`), compiler attribute support.
- **Integration role:** Internal/external utility formatting API with optional compile-time format checking.
- **Risks:** Behavior depends on compiler feature macros; format checking can be silently unavailable on unsupported toolchains.
- **Study notes:** Inspect where libcurl expects callers to free returned buffers (e.g., `curl_maprintf`).

## `sources/base-system/curl/include/curl/multi.h`
- **Purpose:** Public multi interface for concurrent/event-driven transfers.
- **Important symbols/config:** `CURLMcode`, `CURLMoption`, `CURLMsg`, poll/select constants, socket/timer/push/notify callback typedefs, APIs like `curl_multi_perform`, `wait/poll`, `socket_action`, `get_offt`.
- **Dependencies:** Includes `curl.h`; relies on `curl_socket_t`, `curl_off_t`, option/type macros.
- **Integration role:** Event-loop integration layer (select/poll/socket-callback driven) for high-concurrency clients.
- **Risks:** Mis-handling callback reentrancy, wakeups, or lifecycle of easy handles can cause subtle stalls/leaks.
- **Study notes:** Track deprecated `curl_multi_socket` compatibility macro and newer notify/introspection APIs (`curl_multi_get_offt`, notify enable/disable).

## `sources/base-system/curl/include/curl/options.h`
- **Purpose:** Runtime option metadata/introspection API for `CURLOPT_*`.
- **Important symbols/config:** `curl_easytype`, `CURLOT_FLAG_ALIAS`, `struct curl_easyoption`, query functions (`by_name`, `by_id`, `next`).
- **Dependencies:** Uses `CURLoption`, `CURL_EXTERN` from core headers.
- **Integration role:** Lets tools/wrappers discover option signatures and aliases programmatically.
- **Risks:** Consumers may still need special handling despite coarse type categories (varargs + callback signatures).
- **Study notes:** Useful foundation for generating bindings and validators.

## `sources/base-system/curl/include/curl/stdcheaders.h`
- **Purpose:** Declares standard C function prototypes expected by type-check machinery.
- **Important symbols/config:** Prototypes for `fread`, `fwrite`, `strcasecmp`, `strncasecmp`.
- **Dependencies:** `sys/types.h`, plus implicit expectation of `FILE` visibility from other includes.
- **Integration role:** Supports callback type compatibility checks in GCC typecheck header without assuming full libc headers in all contexts.
- **Risks:** Fragile if included in unusual order or environments where these declarations conflict with system headers/macros.
- **Study notes:** Mostly a portability shim; verify include ordering in build targets with strict warnings.

## `sources/base-system/curl/include/curl/system.h`
- **Purpose:** Platform/compiler portability matrix for fundamental curl typedefs and formatting macros.
- **Important symbols/config:** `CURL_TYPEOF_CURL_OFF_T`, `CURL_FORMAT_CURL_OFF_T`, suffix macros, `CURL_TYPEOF_CURL_SOCKLEN_T`, optional builtin helpers (`CURL_POPCOUNT64`, `CURL_CTZ64`), final `typedef` for `curl_off_t`/`curl_socklen_t`.
- **Dependencies:** Extensive predefined-compiler/OS macros; conditional inclusion of `sys/types.h`, `sys/socket.h`, `sys/poll.h`, `inttypes.h`.
- **Integration role:** Critical ABI portability layer ensuring consistent 64-bit `curl_off_t` and socket length types across toolchains.
- **Risks:** Wrong branch selection can break ABI, format specifiers, or large-file behavior; this file is highly regression-prone when adding new platforms.
- **Study notes:** Validate new-platform edits against both type width and printf-format correctness.

## `sources/base-system/curl/include/curl/typecheck-gcc.h`
- **Purpose:** GCC/Clang extension macros that wrap `curl_easy_setopt/getinfo` and `curl_multi_setopt` for compile-time type diagnostics.
- **Important symbols/config:** Macro overrides of public APIs; option-classification macros (`curlcheck_*_option`); callback compatibility checks; warning emitters via `__attribute__((__warning__))`.
- **Dependencies:** Requires GNU C extensions (`__typeof__`, `__builtin_types_compatible_p`, statement expressions); depends on many types/options from `curl.h`.
- **Integration role:** Safety layer reducing common varargs misuse at compile time when enabled by compiler conditions.
- **Risks:** Macro-heavy behavior can interact poorly with unusual code patterns or non-GNU compilers; stale option lists can produce false negatives.
- **Study notes:** Keep classification macros synchronized with newly added `CURLOPT_*`/`CURLINFO_*` entries.

## `sources/base-system/curl/include/curl/urlapi.h`
- **Purpose:** Public URL-handle API (parse/build/mutate URLs without manual string manipulation).
- **Important symbols/config:** `CURLU`, `CURLUcode`, `CURLUPart`, `CURLU_*` flag bits; APIs `curl_url`, `curl_url_set/get/dup/cleanup`, `curl_url_strerror`.
- **Dependencies:** Includes `curl.h` for shared symbols/types.
- **Integration role:** Structured URL processing used by applications and potentially internal wrappers to avoid ad-hoc URL parsing bugs.
- **Risks:** Flag combinations can materially change normalization/encoding behavior; caller must free extracted parts with `curl_free`.
- **Study notes:** Pay attention to scheme-guessing and auth-disallow flags for security-sensitive URL input handling.

## `sources/base-system/curl/include/curl/websockets.h`
- **Purpose:** Public WebSocket API surface on top of libcurl transfers.
- **Important symbols/config:** `struct curl_ws_frame`; frame/data flags (`CURLWS_TEXT`, `CURLWS_BINARY`, `CURLWS_PING`, etc.); APIs `curl_ws_recv`, `curl_ws_send`, `curl_ws_start_frame`, `curl_ws_meta`; option bits (`CURLWS_RAW_MODE`, `CURLWS_NOAUTOPONG`).
- **Dependencies:** Relies on `CURL`, `CURLcode`, `curl_off_t` from core headers.
- **Integration role:** Adds framed bidirectional messaging semantics after `CURLOPT_CONNECT_ONLY` flows.
- **Risks:** Frame state/fragmentation handling is easy to misuse; autopong/raw-mode options impact protocol correctness.
- **Study notes:** Read together with `CURLOPT_WS_OPTIONS` and connect-only lifecycle expectations in `easy.h`/`curl.h`.

