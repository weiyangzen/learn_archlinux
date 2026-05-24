# Research: sources/base-system/curl/lib/multihandle.h

Source group: `group-001341-c8dee95b1070`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/lib/mqtt.c`
- **Purpose:** Implements curl’s MQTT/MQTTS protocol engine (CONNECT, optional SUBSCRIBE flow, PUBLISH flow, keepalive ping, packet parsing) as a state machine used by the multi interface.
- **Important symbols/config:** `enum mqttstate`, `struct mqtt_conn` (connection state + packet id), `struct MQTT` (per-easy send/recv dynbuf + keepalive state), protocol bytes like `MQTT_MSG_CONNECT/PUBLISH/SUBACK/PINGRESP`, `MQTT_CLIENTID_LEN`, `MAX_MQTT_MESSAGE_SIZE`, meta keys `CURL_META_MQTT_EASY` / `CURL_META_MQTT_CONN`.
- **Dependencies:** Transfer I/O (`Curl_xfer_send/recv`, `Curl_client_write`), progress/timing (`Curl_pgrs_now`, `Curl_pgrsSetDownloadSize`), URL decode (`Curl_urldecode`), creds (`data->state.creds`, `Curl_creds_unlink`), random ID generation (`Curl_rand_alnum`), dynbuf/meta APIs.
- **Integration role:** Exposes `Curl_protocol_mqtt` and `Curl_protocol_mqtts` vtables consumed by multi state transitions (`do_it`, `doing`, `doing_pollset`, TLS `connecting` for MQTTS). Uses pollset input readiness and internal packet state to progress nonblocking operations.
- **Risks/edge cases:** Stateful parser complexity (first byte + variable-length remainder + nextstate handoff), partial send buffering correctness, strict expectations for CONNACK/SUBACK lengths/codes, topic/path URL encoding requirements, ping timing correctness, and potential subtle handling of publish headers/QoS assumptions when delivering body bytes.
- **Study notes:** Trace `mqtt_do` → `mqtt_doing` → `mqtt_read_publish`; inspect how `mqtt_send` handles short writes; verify reserved-bit checks for `PINGRESP`/`DISCONNECT`; note connect payload construction helpers (`add_user/passwd/client_id`) and dynamic metadata lifecycle destructors.

### `sources/base-system/curl/lib/mqtt.h`
- **Purpose:** Public internal declarations for MQTT protocol handlers.
- **Important symbols/config:** `extern const struct Curl_protocol Curl_protocol_mqtt;` and conditional `Curl_protocol_mqtts` under `USE_SSL`; gated by `CURL_DISABLE_MQTT`.
- **Dependencies:** Requires protocol struct type declarations from broader curl internals.
- **Integration role:** Lets URL/protocol dispatch bind MQTT handler tables at link time.
- **Risks/edge cases:** Build-flag dependent symbol availability (`CURL_DISABLE_MQTT`, `USE_SSL`) must match compilation units.
- **Study notes:** Small but critical boundary file; check compile guards when diagnosing missing protocol support.

### `sources/base-system/curl/lib/multi.c`
- **Purpose:** Core multi interface runtime: handle lifecycle, transfer state machine, socket polling, timers, pending queueing, completion messaging, connection reuse/teardown decisions, and callback orchestration.
- **Important symbols/config:** `CURL_MULTI_HANDLE` magic checks, `CURL_XFER_TABLE_SIZE`, `CURL_SOCKET_HASH_TABLE_SIZE`; state engine via `multistate()` over `CURLMstate`; sets `process/dirty/pending/msgsent`; timer tree (`timetree`); wakeup support (`ENABLE_WAKEUP`); borrowed shared buffers (`xfer_buf`, `xfer_ulbuf`, `xfer_sockbuf`).
- **Dependencies:** Connection layer (`connect.h`, `cfilters.h`, cpool/cshutdn), protocol vtables (`conn->scheme->run` callbacks), event bookkeeping (`multi_ev`), notification queue (`multi_ntfy`), DNS/SSL caches, progress/rate limiting/timeouts, platform polling (POSIX/Winsock).
- **Integration role:** Central scheduler driving all protocols (including MQTT) through `CONNECT -> PROTOCONNECT -> DO/DOING -> PERFORMING -> DONE/COMPLETED`; provides public APIs (`curl_multi_*`) and internal helpers (`Curl_expire`, `Curl_multi_mark_dirty`, etc.).
- **Risks/edge cases:** High state complexity; callback reentrancy protection (`in_callback`, `in_ntfy_callback`) is crucial; pending/process set consistency must be maintained; timeout handling races with immediate reruns; cleanup paths must detach/terminate connections exactly once.
- **Study notes:** Follow `multi_runsingle()` for authoritative state progression; `multi_wait()`/`Curl_multi_pollset()` for I/O readiness model; `multi_done_locked()` for reuse vs close policy; `handle_completed()` for user-visible DONE messages.

### `sources/base-system/curl/lib/multi_ev.c`
- **Purpose:** Socket-event bookkeeping layer for multi socket API; tracks which transfers/connections are interested in which sockets and emits socket callback updates only on diffs.
- **Important symbols/config:** `struct mev_sh_entry` (per-socket readers/writers/action/announced/user_data), hash functions/destructor, meta pollset key usage, `mev_pollset_diff()` diff engine, `Curl_multi_ev_dirty_xfers()` to wake affected transfers.
- **Dependencies:** `Curl_hash`, sparse bitsets (`uint32_spbset`), pollset utilities, multi callback hooks.
- **Integration role:** Called by multi runtime to assess each transfer/connection and keep app-facing `socket_cb` synchronized; handles socket remove notification and stale event tolerance.
- **Risks/edge cases:** Correct refcounting of readers/writers across many transfers per socket; handling socket-number reuse safely (`forget_socket`); callback failure (`-1`) marks multi dead.
- **Study notes:** Study `mev_assess` and `mev_pollset_diff` together; they define when `CURL_POLL_IN/OUT/REMOVE` transitions are emitted.

### `sources/base-system/curl/lib/multi_ev.h`
- **Purpose:** Interface for multi event bookkeeping module.
- **Important symbols/config:** `CURL_META_MEV_POLLSET`, `struct curl_multi_ev { struct Curl_hash sh_entries; }`, APIs for assess/assign/dirty/done lifecycle.
- **Dependencies:** Hash, multi/easy/connectdata forward declarations.
- **Integration role:** Used by `multi.c` and connection lifecycle paths to keep socket callback state coherent.
- **Risks/edge cases:** Must pair `*_init`/`*_cleanup` and `*_xfer_done`/`*_conn_done` to avoid stale socket bookkeeping.
- **Study notes:** Header maps the contract; implementation details are in `multi_ev.c`.

### `sources/base-system/curl/lib/multi_ntfy.c`
- **Purpose:** Internal deferred notification queue for multi-level events, decoupling event production from callback dispatch timing.
- **Important symbols/config:** Chunked queue (`CURL_MNTFY_CHUNK_SIZE`, `struct mntfy_chunk`), enabled-type bitset, failure latch (`multi->ntfy.failure`), dispatch loop with recursion guard (`in_ntfy_callback`).
- **Dependencies:** Multi handle table lookup (`Curl_multi_get_easy`), bitsets, trace/logging.
- **Integration role:** `multi.c` enqueues events via `CURLM_NTFY` macro and dispatches after processing loops (`Curl_mntfy_dispatch_all`).
- **Risks/edge cases:** Notification callback may enqueue more notifications; OOM during enqueue sets failure state; dispatch must tolerate transfer disappearance by `mid`.
- **Study notes:** Queue is append-only per chunk and reset/reused; easy-done notifications are filtered by current enabled bitset at dispatch time.

### `sources/base-system/curl/lib/multi_ntfy.h`
- **Purpose:** Declaration of multi notification subsystem and lightweight macros.
- **Important symbols/config:** `struct curl_multi_ntfy` fields (`ntfy_cb`, `enabled`, chunk head/tail, failure, `has_entries`), macro `CURLM_NTFY(d,t)`, `CURL_MNTFY_HAS_ENTRIES`.
- **Dependencies:** `uint-bset`, curl callback types.
- **Integration role:** Provides notification plumbing used by multi state transitions and completion logic.
- **Risks/edge cases:** Macro assumes valid `data->multi`; disabled notification types are dropped silently.
- **Study notes:** Keep this in sync with notification enum bounds (`CURLMNOTIFY_EASY_DONE`).

### `sources/base-system/curl/lib/multihandle.h`
- **Purpose:** Internal definition of `struct Curl_multi` and multi state enum used by the scheduler.
- **Important symbols/config:** `CURLMstate` values (`INIT`..`MSGSENT`), multi membership sets (`process/dirty/pending/msgsent`), caches (`dnscache`, `ssl_scache`, `cpool`), timer fields, wakeup sockets, callback pointers, and safety flags (`dead`, `in_callback`, borrow flags).
- **Dependencies:** Many subsystems (`conncache`, `cshutdn`, `multi_ev`, `multi_ntfy`, bitsets/tables/hash/list).
- **Integration role:** Shared structural contract between `multi.c` and supporting modules.
- **Risks/edge cases:** Any field invariant break (e.g., set membership, `xfers_alive`, borrowed-buffer flags) can destabilize scheduling and cleanup.
- **Study notes:** Read together with `multi.c` for actual invariants and transitions; enum ordering matters for state comparisons.

### `sources/base-system/curl/lib/multiif.h`
- **Purpose:** Internal function interface exported by `multi.c` to the rest of libcurl.
- **Important symbols/config:** Timer APIs (`Curl_expire*`, `Curl_update_timer`), connection attach/detach, polling (`Curl_multi_pollset`), dirty marking, buffer borrow/release APIs, helper queries (`Curl_is_connecting`, `Curl_multi_xfers_running`, etc.).
- **Dependencies:** Types from easy/multi/connectdata and timeout IDs.
- **Integration role:** Defines the stable internal API that protocol and transfer layers call into for scheduler/timer/buffer cooperation.
- **Risks/edge cases:** Borrowed-buffer contracts are strict (single borrower, release required); misusing callback-state helpers can cause recursive API errors.
- **Study notes:** Good entry point for understanding what multi services other modules are expected to use.

### `sources/base-system/curl/lib/netrc.c`
- **Purpose:** Implements `.netrc` loading, tokenization, parsing, host/user credential matching, and cached file reuse for authentication lookup.
- **Important symbols/config:** Grammar-aware lexer/scanner (`netrc_lexer`, `netrc_scanner`), token enum (`NETRC_TOK_*`), size guards (`MAX_NETRC_LINE`, `MAX_NETRC_FILE`, `MAX_NETRC_TOKEN`), `Curl_netrc_scan` + fallback home path logic, `store_netrc.loaded`.
- **Dependencies:** Credentials API (`Curl_creds_create/link/unlink`), dynbuf/string parsing helpers, environment and platform account APIs (`HOME`, `NETRC`, `getpwuid*`, Windows `_netrc` fallback), file I/O wrappers.
- **Integration role:** Used by auth flows to resolve credentials from netrc once per store cache, returning `struct Curl_creds`.
- **Risks/edge cases:** Syntax tolerance means ignored junk/macros; quoted token handling supports escapes but malformed quotes return syntax error; file size/token caps prevent unbounded memory use; host/user match semantics may differ from user expectations in mixed/default entries.
- **Study notes:** Parser is intentionally permissive and non-validating beyond needed fields; `default` entries and user-specific matching logic are in `netrc_scan_end_entry`.

### `sources/base-system/curl/lib/netrc.h`
- **Purpose:** Public internal declarations for netrc scanning and cache store.
- **Important symbols/config:** `struct store_netrc` (`dynbuf filebuf`, `loaded` flag), `NETRCcode` enum, `Curl_netrc_scan/init/cleanup`, disable stubs under `CURL_DISABLE_NETRC`.
- **Dependencies:** dynbuf and basic curl setup types.
- **Integration role:** Contract between auth callers and netrc parser implementation.
- **Risks/edge cases:** Build flag can compile out behavior; callers must handle `NETRC_NO_MATCH` vs hard errors distinctly.
- **Study notes:** `filename` field exists in struct but this unit primarily uses in-memory `filebuf` + loaded flag.

### `sources/base-system/curl/lib/noproxy.c`
- **Purpose:** Evaluates whether a target host/IP should bypass proxy based on `no_proxy` patterns, including CIDR for IPv4/IPv6.
- **Important symbols/config:** `cidr4_match`, `cidr6_match`, hostname matching (`match_host` with exact/tail domain semantics), IP matching with optional `/bits` (`match_ip`), main API `Curl_check_noproxy`.
- **Dependencies:** IP parsing (`curlx_inet_pton`), string/number parsing helpers (`curlx_str_number`, `curlx_str_passblanks`), optional IPv6 compile guard.
- **Integration role:** Proxy selection logic calls this to decide direct vs proxied connection.
- **Risks/edge cases:** Token parsing allows blanks/commas; `*` short-circuits to bypass all; trailing dots are normalized for hostnames/tokens; CIDR bit bounds enforced; behavior differs between hostname and IP literal inputs.
- **Study notes:** Host matching is suffix-based with dot boundary guard (prevents `nonexample.com` false-positive).

### `sources/base-system/curl/lib/noproxy.h`
- **Purpose:** Declaration of proxy-bypass check helper.
- **Important symbols/config:** `bool Curl_check_noproxy(const char *name, const char *no_proxy);` gated by `CURL_DISABLE_PROXY`.
- **Dependencies:** curl setup/basic bool types.
- **Integration role:** Lightweight include point for proxy decision codepaths.
- **Risks/edge cases:** If proxy support is disabled, symbol is omitted at compile time.
- **Study notes:** Minimal API surface; all matching logic lives in `noproxy.c`.

