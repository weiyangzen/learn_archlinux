# Research: sources/base-system/curl/lib/ftplistparser.c

Source group: `group-001337-503f22c90fac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/lib/ftp.c`
- **Purpose:** Full FTP/FTPS protocol engine for libcurl: connect/login, command state machine, data-channel setup, transfer orchestration, wildcard flows, and teardown.
- **Important symbols/config:** `ftp_state_low()` (single state-transition gate), `ftp_state_names[]`, `STATUSCODE`/`LASTLINE`, `ftp_parse_url_path()` with `FTPFILE_{MULTICWD,NOCWD,SINGLECWD}`, active mode (`PORT`/`EPRT`) vs passive mode (`PASV`/`EPSV`), `DEFAULT_ACCEPT_TIMEOUT`, `Curl_protocol_ftp`.
- **Dependencies:** Heavy coupling to ping-pong command layer (`Curl_pp_*`), connection filters/sockets (`Curl_conn_*`, `Curl_conn_tcp_listen_set`), DNS/addr helpers, progress/xfer APIs, SSL cfilters, wildcard/list parser (`ftplistparser`), and URL decode/range parsing.
- **Integration role:** Implements FTP entries in `struct Curl_protocol` (`do`, `doing`, `do_more`, `connect`, `done`, `disconnect`, pollset hooks). Updates `data->info`/progress and persists FTP entry-path/current-path for reuse.
- **Risks:** Very stateful logic (`count1/2/3`, `wait_data_conn`, `pending_resp`) is regression-prone; mixed blocking/non-blocking paths (`getftpresponse`) can deadlock/time out if mishandled; server-quirk compatibility paths (nonstandard reply codes, malformed LIST/PASV responses) are fragile.
- **Study notes:** Follow lifecycle in order: `ftp_setup_connection` -> `ftp_connect`/`ftp_pp_statemachine` -> `ftp_do`/`ftp_perform` -> `ftp_do_more` -> `ftp_done`; then inspect response handlers (`*_resp`) by state.

## `sources/base-system/curl/lib/ftp.h`
- **Purpose:** Public internal header for FTP module wiring and constants.
- **Important symbols/config:** `Curl_protocol_ftp`, `ftp_conns_match()`, `curl_ftpfile` enum, `DEFAULT_ACCEPT_TIMEOUT`.
- **Dependencies:** Uses `connectdata`, `Curl_protocol`, and shared curl setup headers.
- **Integration role:** Exposes protocol handler and connection-match policy to connection reuse logic.
- **Risks:** Enum/timeout values are behavior-critical; mismatches with `ftp.c` assumptions can break path handling or accept timing.
- **Study notes:** Keep this header aligned with `ftp_parse_url_path()` semantics and protocol registration in `ftp.c`.

## `sources/base-system/curl/lib/ftplistparser.c`
- **Purpose:** Stateful parser for FTP `LIST` output, primarily to support wildcard downloads (`CURLOPT_WILDCARDMATCH`).
- **Important symbols/config:** `ftp_parselist_data`, UNIX/WinNT parser FSM enums, `Curl_ftp_parselist()` callback, `Curl_wildcard_init/dtor`, `MAX_FTPLIST_BUFFER`, permission parser `ftp_pl_get_permission()`.
- **Dependencies:** `fileinfo`, linked-list container, wildcard data (`ftplistparser.h`), fnmatch callback (`Curl_fnmatch` or user callback), dynamic buffer helpers.
- **Integration role:** Called as temporary write callback during wildcard listing; emits filtered `curl_fileinfo` nodes into `WildcardData.filelist`.
- **Risks:** LIST format heuristics are strict and not universal; OS type inferred from first byte (`isdigit` => WinNT) can mis-detect edge formats; parser errors are latched and deferred, so failures surface later in wildcard state machine.
- **Study notes:** Key control path is `Curl_ftp_parselist` -> `parse_unix/parse_winnt` -> `ftp_pl_insert_finfo`; inspect symlink handling (`" -> "`) and fnmatch filtering behavior.

## `sources/base-system/curl/lib/ftplistparser.h`
- **Purpose:** API/types for wildcard FTP listing parser and wildcard transfer state.
- **Important symbols/config:** `Curl_ftp_parselist()`, parser alloc/free/geterror, `wildcard_states`, `struct WildcardData`.
- **Dependencies:** Linked-list type and FTP wildcard private struct (`ftp_wc` forward decl).
- **Integration role:** Shared contract between FTP transfer engine (`ftp.c`) and LIST parser implementation.
- **Risks:** Wildcard state transitions are externalized; misuse can leak parser state or leave callback hooks restored incorrectly.
- **Study notes:** Map `CURLWC_*` states against `wc_statemach()` in `ftp.c`.

## `sources/base-system/curl/lib/functypes.h`
- **Purpose:** Central compile-time abstraction for `send`/`recv` function signatures across platforms.
- **Important symbols/config:** `RECV_TYPE_*`, `SEND_TYPE_*`, with special branches for Winsock and Amiga; defaults for POSIX-like systems.
- **Dependencies:** Platform macros (`USE_WINSOCK`, `_WIN32`, `__AMIGA__`).
- **Integration role:** Normalizes function pointer/types across networking code without per-callsite `#ifdef`s.
- **Risks:** Wrong macro selection causes ABI/type mismatch bugs at compile/runtime.
- **Study notes:** Relevant when porting curl or diagnosing socket callback signature issues.

## `sources/base-system/curl/lib/getenv.c`
- **Purpose:** Portable `curl_getenv()` that returns heap-owned environment variable values.
- **Important symbols/config:** Platform branches: UWP/PS4/PS5 always return `NULL`; Windows uses `GetEnvironmentVariableA`; others use `getenv` + `curlx_strdup`.
- **Dependencies:** Windows API on `_WIN32`, curl alloc helpers.
- **Integration role:** Safe environment fetch utility for internal consumers expecting allocated memory.
- **Risks:** Empty variables intentionally treated as not found; Windows path has bounded max size and retry loop behavior.
- **Study notes:** Caller must free returned string; behavior differs from raw `getenv()` pointer lifetime.

## `sources/base-system/curl/lib/getinfo.c`
- **Purpose:** Implements `Curl_getinfo()` backend and `Curl_initinfo()` reset for transfer metrics/metadata.
- **Important symbols/config:** Type-specific getters (`getinfo_char/long/offt/double/slist/socket`), `CURLINFO_TYPEMASK` dispatch, debug env overrides (`CURL_TIME`, `CURL_DEBUG_SIZE`), FTP-specific `CURLINFO_FTP_ENTRY_PATH`.
- **Dependencies:** `urldata` progress/info structs, SSL info queries, connection info (`Curl_getconnectinfo`), cookie/engine helpers.
- **Integration role:** Single internal source for all `curl_easy_getinfo` observable values and post-transfer stats.
- **Risks:** Many returned pointers reference internal storage with limited lifetime; protocol-specific fields can be unset depending on build/options.
- **Study notes:** Validate each `CURLINFO_*` in the correct type bucket; wrong type request returns `CURLE_UNKNOWN_OPTION`/bad argument behavior.

## `sources/base-system/curl/lib/getinfo.h`
- **Purpose:** Declarations for info reset and retrieval internals.
- **Important symbols/config:** `Curl_getinfo()`, `Curl_initinfo()`.
- **Dependencies:** `Curl_easy`, `CURLINFO`, `CURLcode` types.
- **Integration role:** Minimal interface used by easy-handle lifecycle and public getinfo entrypoints.
- **Risks:** Signature drift would break varargs callsites.
- **Study notes:** Keep synchronized with `getinfo.c` dispatch behavior.

## `sources/base-system/curl/lib/gopher.c`
- **Purpose:** Gopher protocol implementation (and Gophers with TLS when enabled).
- **Important symbols/config:** `gopher_do()` builds selector from URL path/query, URL-decodes selector, sends selector + CRLF, then sets receive transfer; optional TLS hooks `gopher_connect`/`gopher_connecting`.
- **Dependencies:** transfer/send APIs, socket select checks, URL escaping/decoding, connection filter connect path.
- **Integration role:** Registers `Curl_protocol_gopher` and `Curl_protocol_gophers` with mostly simple one-shot request semantics.
- **Risks:** Contains explicitly blocking send loop workaround (commented as non-ideal), so event-loop behavior is less clean than other protocols.
- **Study notes:** Selector rules: `/` and `/1` collapse to empty selector; otherwise strip leading `/` plus item-type byte before decode.

## `sources/base-system/curl/lib/gopher.h`
- **Purpose:** Protocol extern declarations for gopher handlers.
- **Important symbols/config:** `Curl_protocol_gopher`, `Curl_protocol_gophers` guarded by `CURL_DISABLE_GOPHER`.
- **Dependencies:** `Curl_protocol` type.
- **Integration role:** Header bridge to protocol registry.
- **Risks:** Build-flag mismatch can cause missing symbol expectations.
- **Study notes:** `gophers` exists only when `USE_SSL` path in `gopher.c` is compiled.

## `sources/base-system/curl/lib/hash.c`
- **Purpose:** Generic chained-hash container used across libcurl internals.
- **Important symbols/config:** `Curl_hash_init/add/add2/delete/pick/clean/destroy`, iterator (`Curl_hash_start_iterate`, `Curl_hash_next_element`), hash default `Curl_hash_str`, comparator `curlx_str_key_compare`.
- **Dependencies:** curl alloc helpers; caller-provided hash/comparator/destructor callbacks.
- **Integration role:** Reusable in-memory map with per-entry or global destructors, lazy table allocation.
- **Risks:** No resizing strategy (fixed slot count), so performance depends on caller slot choice; not thread-safe by itself; destructor misuse can double-free/leak.
- **Study notes:** `add2` supports element-specific destructor; debug builds enforce init/iterator sentinels (`HASHINIT`, `ITERINIT`).

## `sources/base-system/curl/lib/hash.h`
- **Purpose:** Hash API/struct definitions.
- **Important symbols/config:** `struct Curl_hash`, `Curl_hash_element`, callback typedefs (`hash_function`, `comp_function`, destructors), iterator struct.
- **Dependencies:** `curl_setup.h` and size types.
- **Integration role:** Shared contract for all modules using curl’s internal hash table.
- **Risks:** ABI depends on struct layout; incorrect key length usage breaks comparisons.
- **Study notes:** `key` stored inline after element struct; keys are binary-safe via explicit `key_len`.

## `sources/base-system/curl/lib/headers.c`
- **Purpose:** Internal implementation of headers API (`curl_easy_header`, `curl_easy_nextheader`) and header collection pipeline for HTTP-family protocols.
- **Important symbols/config:** `Curl_header_store`, `copy_header_external`, `Curl_headers_push`, `Curl_headers_init/cleanup`, collector writer `hds-cw_collect`, `MAX_HTTP_RESP_HEADER_COUNT` enforcement.
- **Dependencies:** HTTP write pipeline (`Curl_cwriter`), linked-list storage, case-insensitive compare helpers.
- **Integration role:** Captures response headers/trailers/connect/1xx/pseudo-origin metadata and exposes indexed lookup/iteration to applications.
- **Risks:** Returned `curl_header` data points into internal buffers with limited lifetime; parsing rejects malformed/no-CRLF headers; API compiled out when HTTP or headers API is disabled.
- **Study notes:** Origin mapping derives from `CLIENTWRITE_*` flags; request scoping uses `data->state.requests` for redirect/retry chains.

## `sources/base-system/curl/lib/headers.h`
- **Purpose:** Header-collection API declarations and storage struct.
- **Important symbols/config:** `struct Curl_header_store`, `Curl_headers_init/push/cleanup`; no-op macros in HTTP-disabled builds.
- **Dependencies:** `Curl_llist_node`, `Curl_easy`.
- **Integration role:** Interface used by transfer pipeline and protocol handlers that emit headers.
- **Risks:** `buffer[1]` flexible-tail pattern depends on correct allocation size.
- **Study notes:** `type` stores `CURLH_*` origin bits; `request` indexes per-request header sets.

## `sources/base-system/curl/lib/hmac.c`
- **Purpose:** Generic HMAC implementation (RFC2104-style) over pluggable hash backends.
- **Important symbols/config:** `Curl_HMAC_init/update/final`, one-shot `Curl_hmacit`, ipad/opad constants, key-shortening via hashing when key exceeds `maxkeylen`.
- **Dependencies:** `curl_hmac.h` hash parameter vtable (`hinit/hupdate/hfinal`, sizes), curl memory helpers.
- **Integration role:** Shared crypto utility for NTLM-core, AWS signing, Digest auth, and SSL-related paths (guarded by feature macros).
- **Risks:** Context memory layout is manual/packed; misuse of hash parameter sizes would corrupt memory; output pointer `NULL` in final triggers internal temp output semantics.
- **Study notes:** `Curl_hmacit` chunks `datalen` by `UINT_MAX`, so it supports very large inputs safely.

