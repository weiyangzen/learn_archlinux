# Research: sources/base-system/curl/lib/fake_addrinfo.c

Source group: `group-001336-81b1dde0d5da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/lib/dnscache.c`
- **Purpose:** Implements curl’s DNS cache lifecycle: create IDs, lookup, insert, prune, clear, and load static host mappings.
- **Important symbols/config:** `MAX_HOSTCACHE_LEN`, `MAX_DNS_CACHE_SIZE`, `create_dnscache_id()`, `Curl_dnscache_get/add/add_negative/prune/clear`, `Curl_loadhostpairs()`, refcounted `Curl_dns_entry`.
- **Dependencies:** `hash` table APIs, `Curl_share_lock/unlock`, time/progress (`Curl_pgrs_now`), resolver query flags (`CURL_DNSQ_*`), optional `USE_HTTPSRR`, optional DNS shuffling with `Curl_rand`.
- **Integration role:** Sits between resolver outputs and transfer reuse; supports shared/multi/easy caches and `CURLOPT_RESOLVE` overrides (including wildcard and delete entries).
- **Risks:** Refcount discipline is critical; stale-entry deletion must happen under lock; negative-cache semantics can mask transient DNS failures; wildcard entries can unintentionally override host-specific behavior.
- **Study notes:** Trace ownership path: `mk_entry` -> `add` -> `get/link` -> `unlink`/hash dtor; permanent entries use zero timestamp; prune loop tightens timeout when cache exceeds size cap.

## FILE: `sources/base-system/curl/lib/dnscache.h`
- **Purpose:** Public-internal API and data model for DNS cache entries and cache container.
- **Important symbols/config:** `struct Curl_dns_entry` fields (`addr`, `timestamp`, `refcount`, `dns_queries`, `dns_responses`, `hostname`), `struct Curl_dnscache`, `Curl_dnscache_*` APIs.
- **Dependencies:** `hash.h`, `curlx/timeval.h`, resolver-related forward declarations.
- **Integration role:** Contract used by resolver, DoH path, and connection logic to share cached address results safely.
- **Risks:** Flexible-array-like `hostname[1]` requires correct allocation sizing; caller must always `Curl_dns_entry_unlink()` after `get`.
- **Study notes:** Distinguish query intent (`dns_queries`) from actual filled result types (`dns_responses`).

## FILE: `sources/base-system/curl/lib/doh.c`
- **Purpose:** Full DNS-over-HTTPS pipeline: build DNS wire requests, run DoH sub-transfers, decode responses, and store results in DNS cache.
- **Important symbols/config:** `doh_req_encode()`, `doh_resp_decode()`, `doh_probe_run()`, `Curl_doh()`, `Curl_doh_take_result()`, slot-based probes (`DOH_SLOT_*`), `CURL_EZM_DOH_PROBE` metadata.
- **Dependencies:** Multi interface (`curl_multi_*`), easy metadata (`Curl_meta_*`), async resolver state, dynamic buffers, URL/SSL options, optional `USE_HTTPSRR`.
- **Integration role:** Resolver backend path that launches internal easy handles and later converts decoded answers to `Curl_addrinfo` then `Curl_dns_entry`.
- **Risks:** Parser is strict and can reject malformed but partially usable replies; subtle ownership of `doh_request`/dynbuf/meta cleanup; SSL option inheritance is selective (not proxy SSL settings).
- **Study notes:** Understand two-phase flow: `Curl_doh()` schedules probes, `Curl_doh_take_result()` polls/decodes/caches; `doh_close()` and `Curl_doh_cleanup()` are the leak/handle-safety guardrails.

## FILE: `sources/base-system/curl/lib/doh.h`
- **Purpose:** DoH type definitions, limits, and function declarations with build-time stubs when DoH is disabled.
- **Important symbols/config:** `DOHcode`, `DNStype`, `enum doh_slot_num`, `DOH_MAX_DNSREQ_SIZE`, `DOH_MAX_ADDR/CNAME/HTTPS`, `Curl_doh_wanted`.
- **Dependencies:** `urldata.h`, optional `USE_HTTPSRR`.
- **Integration role:** Shared schema between DoH implementation and resolver call sites.
- **Risks:** Slot count changes are compile-conditional; callers must honor disabled-build macro behavior.
- **Study notes:** Separate “transport status” (`CURLcode`) from “DNS parse status” (`DOHcode`).

## FILE: `sources/base-system/curl/lib/dynhds.c`
- **Purpose:** Implements a lightweight dynamic header list container with add/get/reset/format helpers.
- **Important symbols/config:** `struct dynhds_entry`, `Curl_dynhds_add/get/getn/reset/free`, `Curl_dynhds_h1_add_line()`, `Curl_dynhds_h1_dprint()`, optional `Curl_dynhds_to_nva()` for nghttp2.
- **Dependencies:** `strcase` helpers, `curlx` allocators, `dynbuf`, optional `nghttp2`.
- **Integration role:** Common header storage used for HTTP/1 parsing/printing and HTTP/2 name/value conversion.
- **Risks:** Limits (`max_entries`, `max_strs_size`) return `CURLE_OUT_OF_MEMORY` (can hide “limit reached” vs real OOM); duplicate names are allowed by default.
- **Study notes:** Header-name matching is case-insensitive; `DYNHDS_OPT_LOWERCASE` affects newly added names only.

## FILE: `sources/base-system/curl/lib/dynhds.h`
- **Purpose:** Declares dynamic-header structures and API.
- **Important symbols/config:** `struct dynhds`, `DYNHDS_OPT_LOWERCASE`, add/get/count/parse/print APIs.
- **Dependencies:** `curlx/dynbuf.h`, optional `nghttp2` include.
- **Integration role:** Interface consumed by protocol layers that need mutable header collections.
- **Risks:** Caller must initialize before use and free/reset correctly to avoid leaks/stale pointers.
- **Study notes:** `Curl_dynhds_cset` is declared here but implemented elsewhere in build scope.

## FILE: `sources/base-system/curl/lib/easy.c`
- **Purpose:** Core easy API implementation: global init/cleanup, easy handle lifecycle, blocking perform, dup/reset/pause, send/recv/upkeep, and easy metadata map.
- **Important symbols/config:** `global_init()/curl_global_init*`, `curl_easy_init/perform/cleanup/duphandle/reset/pause`, `easy_perform()`, `Curl_meta_set/get/remove/reset`, debug event engine (`curl_easy_perform_ev`).
- **Dependencies:** SSL/VQUIC init layers, multi interface, connection pool, signal handling, option duplication helpers, cookies/altsvc/hsts/mime modules.
- **Integration role:** Main bridge from public libcurl API to internal multi-driven transfer engine and per-handle state management.
- **Risks:** Global init refcount misuse can leak/unbalance cleanup; recursive API call protections can fail caller assumptions; dup/reset complexity can miss edge state if extended incorrectly.
- **Study notes:** `curl_easy_perform` runs via an internal reusable multi handle; metadata hash is a general attachment point used by subsystems like DoH and protocol handlers.

## FILE: `sources/base-system/curl/lib/easy_lock.h`
- **Purpose:** Defines simple lock abstraction used for global-init thread safety.
- **Important symbols/config:** `GLOBAL_INIT_IS_THREADSAFE`, `curl_simple_lock` typedef/macros, atomic spinlock path, Win32 SRWLOCK path, pthread mutex fallback.
- **Dependencies:** Platform feature macros (`_WIN32`, atomics, pthreads, sched/yield intrinsics).
- **Integration role:** Used by `easy.c` to serialize global init/cleanup paths.
- **Risks:** Spinlock path can cause CPU burn under contention; thread-safety disabled entirely if no backend lock primitive available.
- **Study notes:** Atomic implementation uses acquire/release semantics and architecture-specific pause/yield hints.

## FILE: `sources/base-system/curl/lib/easygetopt.c`
- **Purpose:** Runtime introspection for easy options by name/id and iteration.
- **Important symbols/config:** `lookup()`, `curl_easy_option_by_name`, `curl_easy_option_by_id`, `curl_easy_option_next`.
- **Dependencies:** Generated option table (`Curl_easyopts`), `curl_strequal`, debug consistency check.
- **Integration role:** Supports tooling/introspection APIs without hardcoding option metadata externally.
- **Risks:** Linear scan over option table; alias filtering only on id-based lookup.
- **Study notes:** Compiles to no-op stubs when `CURL_DISABLE_GETOPTIONS` is set.

## FILE: `sources/base-system/curl/lib/easyif.h`
- **Purpose:** Internal prototypes exported from `easy.c`.
- **Important symbols/config:** `Curl_senddata`, optional `Curl_connect_only_attach`, debug-only `curl_easy_perform_ev`.
- **Dependencies:** Internal `Curl_easy` type and feature guards.
- **Integration role:** Lets other internal modules call easy-layer helpers without exposing them publicly.
- **Risks:** Guard mismatches (`CURL_DISABLE_WEBSOCKETS`, `DEBUGBUILD`) can break link expectations.
- **Study notes:** Small but central include for connect-only and debug transfer paths.

## FILE: `sources/base-system/curl/lib/easyoptions.c`
- **Purpose:** Generated canonical table of all easy setopt options and metadata.
- **Important symbols/config:** `Curl_easyopts[]` entries (`name`, `id`, `type`, `flags`), alias flags (`CURLOT_FLAG_ALIAS`), debug sync check `Curl_easyopts_check`.
- **Dependencies:** Generated from `optiontable.pl`; `easyoptions.h`.
- **Integration role:** Source of truth for `easygetopt` introspection APIs.
- **Risks:** Manual edits are prohibited; table/header mismatch detected only in debug via modulus check.
- **Study notes:** Ends with sentinel `{ NULL, CURLOPT_LASTENTRY, ... }`.

## FILE: `sources/base-system/curl/lib/easyoptions.h`
- **Purpose:** Declaration header for generated easy-option table.
- **Important symbols/config:** `extern const struct curl_easyoption Curl_easyopts[];`, optional debug checker prototype.
- **Dependencies:** Public/internal option struct definitions from included curl headers.
- **Integration role:** Included by option-lookup implementation and any internal users needing table access.
- **Risks:** Build break if generated source and header go out of sync.
- **Study notes:** Minimal glue layer; behavior lives in generated `.c`.

## FILE: `sources/base-system/curl/lib/escape.c`
- **Purpose:** URL percent-encode/decode utilities, ABI compatibility wrappers, and hex helpers.
- **Important symbols/config:** `curl_easy_escape/unescape`, `Curl_urldecode`, `Curl_hexencode`, `Curl_hexbyte`, `curl_free`.
- **Dependencies:** `dynbuf`, hex parsing helpers, `urldata` macros, memory wrappers.
- **Integration role:** Shared utility used broadly across URL/protocol parsing and diagnostics.
- **Risks:** Decoding policy depends on `urlreject` mode; potential large allocation paths if caller passes huge lengths.
- **Study notes:** `curl_easy_escape` ignores `CURL *` since 7.82.0; decoded output can include NUL unless caller chooses reject mode.

## FILE: `sources/base-system/curl/lib/escape.h`
- **Purpose:** Declarations for URL decode policy and hex/escape helpers.
- **Important symbols/config:** `enum urlreject` (`REJECT_NADA`, `REJECT_CTRL`, `REJECT_ZERO`), `Curl_urldecode`, `Curl_hexencode`, `Curl_hexbyte`.
- **Dependencies:** Common curl types/macros.
- **Integration role:** Shared include for modules needing strict decode behavior control.
- **Risks:** Enum starts at `2` intentionally; misuse with boolean-like values can trip assertions.
- **Study notes:** Useful for security-sensitive parsing paths that must reject control/NUL bytes.

## FILE: `sources/base-system/curl/lib/fake_addrinfo.c`
- **Purpose:** Memdebug-only shim implementing `getaddrinfo`/`freeaddrinfo` via c-ares for allocator tracking compatibility.
- **Important symbols/config:** `r_getaddrinfo`, `r_freeaddrinfo`, `mk_getaddrinfo`, async callback + `ares_queue_wait_empty`.
- **Dependencies:** c-ares (`ares_addrinfo` APIs), platform `addrinfo` structures, env var `CURL_DNS_SERVER`.
- **Integration role:** Test/debug infrastructure so DNS allocations flow through curl memory hooks.
- **Risks:** Limited to supported address families; behavior differs from system resolver semantics; error mapping is coarse (`EAI_MEMORY`/`EAI_NONAME`).
- **Study notes:** Compiled only under narrow feature combination (`CURL_MEMDEBUG` + `USE_ARES` + modern ares + `HAVE_GETADDRINFO`).

## FILE: `sources/base-system/curl/lib/fake_addrinfo.h`
- **Purpose:** Build-gated declarations for fake addrinfo shim.
- **Important symbols/config:** `USE_FAKE_GETADDRINFO` condition definition, prototypes for `r_getaddrinfo/r_freeaddrinfo`.
- **Dependencies:** c-ares version macro checks and platform socket headers.
- **Integration role:** Allows conditional substitution in debug builds.
- **Risks:** Conditional complexity can lead to platform-specific build drift.
- **Study notes:** Guard logic is the key content here.

## FILE: `sources/base-system/curl/lib/file.c`
- **Purpose:** `file://` protocol implementation for local file download/upload and directory listing.
- **Important symbols/config:** `struct FILEPROTO`, `file_setup_connection/connect/do/done/disconnect`, `Curl_protocol_file`, metadata key `CURL_META_FILE_EASY`.
- **Dependencies:** URL decode (`Curl_urldecode`), transfer/progress APIs, platform FS APIs (`open/read/write/stat/opendir`), range handling (`Curl_range`).
- **Integration role:** Protocol handler plugged into curl’s generic protocol vtable, emulating connect+transfer for local filesystem paths.
- **Risks:** Platform-specific path normalization (DOS/Amiga) has edge cases; upload overwrite/append behavior depends on resume flags; directory listing availability varies by platform.
- **Study notes:** Uses easy metadata to store per-transfer protocol state; does synchronous file I/O inside protocol `do_it` path.

## FILE: `sources/base-system/curl/lib/file.h`
- **Purpose:** Exposes file protocol handler symbol when enabled.
- **Important symbols/config:** `extern const struct Curl_protocol Curl_protocol_file;`.
- **Dependencies:** `CURL_DISABLE_FILE` build guard.
- **Integration role:** Included by protocol registration code.
- **Risks:** None beyond feature-guard consistency.
- **Study notes:** Simple declaration-only header.

## FILE: `sources/base-system/curl/lib/fileinfo.c`
- **Purpose:** Alloc/free helpers for FTP wildcard file metadata container.
- **Important symbols/config:** `Curl_fileinfo_alloc`, `Curl_fileinfo_cleanup`.
- **Dependencies:** `dynbuf` cleanup, `CURL_DISABLE_FTP` guard.
- **Integration role:** Utility used by FTP listing/wildcard code paths.
- **Risks:** Minimal; cleanup must handle partially initialized `dynbuf`.
- **Study notes:** Tiny lifecycle helper module.

## FILE: `sources/base-system/curl/lib/fileinfo.h`
- **Purpose:** Defines internal `fileinfo` wrapper object.
- **Important symbols/config:** `struct fileinfo` (`curl_fileinfo`, list node, `dynbuf`), alloc/cleanup prototypes.
- **Dependencies:** linked-list and dynbuf headers.
- **Integration role:** Connects parsed FTP listing metadata with internal list management.
- **Risks:** Caller ownership discipline required when queued in lists.
- **Study notes:** Bridges public-ish `curl_fileinfo` payload with internal bookkeeping.

## FILE: `sources/base-system/curl/lib/formdata.c`
- **Purpose:** Legacy `curl_formadd` API implementation and conversion to modern MIME parts.
- **Important symbols/config:** `FormAdd`, `FormAddCheck`, `curl_formadd/formget/formfree`, `Curl_getformdata`, `FormInfo`/`curl_httppost` transformation.
- **Dependencies:** MIME subsystem (`curl_mime_*`), `bufref`, file I/O callbacks, content-type sniffing (`Curl_mime_contenttype`).
- **Integration role:** Backward-compat layer so old formpost API still works by materializing MIME structure used by transfer engine.
- **Risks:** Complex option combinatorics and ownership flags are error-prone; mixed pointer/copy semantics can cause misuse in callers; some legacy behaviors (`"-"` stdin filename) are fragile.
- **Study notes:** Key mental model is two-stage parse/validate then build: temporary `FormInfo` chain -> validated -> `curl_httppost` -> MIME parts.

## FILE: `sources/base-system/curl/lib/formdata.h`
- **Purpose:** Internal declarations for legacy form-data conversion.
- **Important symbols/config:** `struct FormInfo` fields/flags staging storage, `Curl_getformdata()` prototype.
- **Dependencies:** `bufref`, MIME types via included headers, feature guard `CURL_DISABLE_FORM_API`.
- **Integration role:** Shared type contract for `formdata.c`.
- **Risks:** Field ownership varies by flags; callers must respect API paths rather than manipulating internals directly.
- **Study notes:** Primarily an implementation support header.

## FILE: `sources/base-system/curl/lib/ftp-int.h`
- **Purpose:** Internal FTP protocol state definitions for easy-level and connection-level state machines.
- **Important symbols/config:** FTP state enum (`FTP_WAIT220` ... `FTP_QUIT`), `struct FTP`, `struct ftp_conn`, metadata keys `CURL_META_FTP_EASY` / `CURL_META_FTP_CONN`.
- **Dependencies:** `pingpong` command-response engine, feature guard `CURL_DISABLE_FTP`.
- **Integration role:** Backbone types for FTP control/data flow handling across transfers and reused connections.
- **Risks:** State machine complexity and multiple counters/bitflags can create subtle transition bugs; path component bookkeeping must stay consistent with CWD logic.
- **Study notes:** Distinguish per-easy (`struct FTP`) from per-connection (`struct ftp_conn`) ownership to understand reuse behavior.

