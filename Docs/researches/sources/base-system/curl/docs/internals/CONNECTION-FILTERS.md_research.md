# Research: sources/base-system/curl/docs/internals/CONNECTION-FILTERS.md

Source group: `group-001321-749d7556be57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/docs/internals/BUFQ.md`
- **Purpose:** Internal queued I/O buffer abstraction with bounded growth and chunked storage.
- **Important symbols/config:** `Curl_bufq_{init,initp,free,reset,write,read,slurp,pass,peek,skip,len,is_empty,is_full}`; options `BUFQ_OPT_NO_SPARES`, `BUFQ_OPT_SOFT_LIMIT`; pooling via `struct bufc_pool`.
- **Dependencies:** `CURLcode`, internal chunk allocator/pool, callback-based reader/writer functions.
- **Integration role:** Used where curl needs backpressure-aware staged buffering, zero/low-copy callback ingestion, and controlled forwarding.
- **Risks:** `CURLE_AGAIN`/`pn*=-1` handling is easy to misuse; “full” is chunk-topology dependent (not just `len`); soft-limit can grow unbounded if not externally constrained.
- **Study notes:** Understand chunk head/tail mechanics and how pool/spare behavior changes memory footprint and latency.

## `sources/base-system/curl/docs/internals/BUFREF.md`
- **Purpose:** Lifetime-safe buffer reference wrapper with destructor ownership.
- **Important symbols/config:** `Curl_bufref_{init,free,set,memdup0,ptr,uptr,len,dup}`; destructor can be `NULL` for static buffers.
- **Dependencies:** `malloc`/`curl_free` usage through API helpers; `CURLcode`.
- **Integration role:** Prevents ad hoc ownership bugs when passing binary/text buffers across internal layers.
- **Risks:** Calling `init` to invalidate bypasses destruction by design; `dup()` assumes null-terminated data.
- **Study notes:** Treat `struct bufref` fields as opaque; always move through API.

## `sources/base-system/curl/docs/internals/CHECKSRC.md`
- **Purpose:** Style/lint gate for common C style and safety violations.
- **Important symbols/config:** `checksrc.pl`; options `-W`, `-D`, `-h`; inline controls `/* !checksrc! disable/enable ... */`; extended warnings via `.checksrc`.
- **Dependencies:** CODE_STYLE alignment and repository scripts.
- **Integration role:** Early contributor feedback, CI hygiene, consistency enforcement.
- **Risks:** False positives/over-ignoring; directory-wide skip mechanism is legacy and can hide real regressions.
- **Study notes:** Learn warning taxonomy and prefer tightly scoped inline ignores with explicit counts.

## `sources/base-system/curl/docs/internals/CLIENT-READERS.md`
- **Purpose:** Internal upload pipeline abstraction (client -> server) via chained reader stages.
- **Important symbols/config:** `Curl_client_read`; `struct Curl_crtype`, `struct Curl_creader`; phases `CURL_CR_NET`, `TRANSFER_ENCODE`, `PROTOCOL`, `CONTENT_ENCODE`, `CLIENT`; rewind/resume APIs.
- **Dependencies:** Protocol handlers (HTTP etc.), transfer loop, callback-based data sources.
- **Integration role:** Centralizes upload transforms (chunked, CRLF, null/buffer readers), length discovery, retry/rewind behavior.
- **Risks:** Unknown total length after transforms; resume is additive/no undo; rewind correctness is critical for retries/auth flows.
- **Study notes:** Track phase ordering first; then map how EOS, length, and rewind flags propagate.

## `sources/base-system/curl/docs/internals/CLIENT-WRITERS.md`
- **Purpose:** Internal download/response pipeline (server -> client) using chained writers.
- **Important symbols/config:** `Curl_client_write(type, buf, len)`; `CLIENTWRITE_*` flags; `struct Curl_cwtype`, `Curl_cwriter`; phases `RAW`, `TRANSFER_DECODE`, `PROTOCOL`, `CONTENT_DECODE`, `CLIENT`.
- **Dependencies:** Protocol handlers, decompression/transfer decoding logic, app callbacks (`CURLOPT_WRITEFUNCTION`, header callback).
- **Integration role:** Uniform response handling across protocols with protocol-specific extension points (notably HTTP encodings).
- **Risks:** Phase misordering can break length enforcement or decode semantics; pause handling complexity in client writer.
- **Study notes:** Understand default 3-writer chain and where HTTP inserts additional decode stages.

## `sources/base-system/curl/docs/internals/CODE_STYLE.md`
- **Purpose:** Canonical C coding style for readability, portability, and maintainability.
- **Important symbols/config:** 79-column rule, C89 comments, brace/spacing/indentation rules, banned function list, `checksrc` integration.
- **Dependencies:** Enforced partly by `scripts/checksrc.pl`.
- **Integration role:** Shared style contract for all contributors; reduces review/debug friction.
- **Risks:** Violations trigger CI/review churn; banned function misuse can introduce security/portability defects.
- **Study notes:** Internalize operator spacing, no assignment-in-condition, and platform-feature (`HAVE_*`) conditional patterns.

## `sources/base-system/curl/docs/internals/CONNECTION-FILTERS.md`
- **Purpose:** Core composable transport architecture for connect/read/write/close operations.
- **Important symbols/config:** `struct Curl_cfilter`; filter type flags `CF_TYPE_IP_CONNECT`, `CF_TYPE_SSL`, `CF_TYPE_MULTIPLEX`; filter types (TCP/SSL/proxy/H2/H3/meta filters).
- **Dependencies:** `connectdata`, protocol stacks, proxy/TLS backends, trace system (`--trace-config`).
- **Integration role:** Enables layered transports and meta strategies (happy-eyeballs, HTTP/3 race) with low coupling.
- **Risks:** Connect/close ordering errors, flag-based property inference mistakes, chain composition complexity under proxies/tunnels.
- **Study notes:** Start with chain semantics and meta-filters (`SETUP`, `HAPPY-EYEBALLS`, `HTTPS-CONNECT`).

## `sources/base-system/curl/docs/internals/CREDENTIALS.md`
- **Purpose:** Defines credential storage, comparison, and placement across transfer/connection/proxy scopes.
- **Important symbols/config:** `struct Curl_creds` fields (`user`, `passwd`, `sasl_authzid`, `oauth_bearer`, `source`, `refcount`); constant-time compare via `Curl_timestrcmp()`.
- **Dependencies:** PEERS/origin logic, protocol flags like `PROTOPT_CREDSPERREQUEST`, auth schemes (NTLM/NEGOTIATE).
- **Integration role:** Prevents cross-origin leakage and controls connection reuse constraints tied to auth semantics.
- **Risks:** Incorrect origin matching or conn-credential binding can leak creds or over-restrict reuse.
- **Study notes:** Focus on `data->state.initial_origin` vs current origin decision path.

## `sources/base-system/curl/docs/internals/CURLX.md`
- **Purpose:** Documents `curlx_` internal-global helpers intended to be reusable in tool/tests.
- **Important symbols/config:** Prefix contract: no `Curl_easy` coupling, avoid lib-specific printf defines.
- **Dependencies:** Built outside libcurl core in some targets.
- **Integration role:** Shared utility layer between library, CLI, and test code.
- **Risks:** Treating it as public API/ABI (it is not); accidental tight coupling to lib internals.
- **Study notes:** Use for portability/reuse boundaries, not stable external consumption.

## `sources/base-system/curl/docs/internals/DYNBUF.md`
- **Purpose:** Dynamic growable buffer API with always-terminated storage.
- **Important symbols/config:** `curlx_dyn_{init,free,addn,add,addf,vaddf,reset,tail,ptr,uptr,len,setlen,take}`; `toobig` cap.
- **Dependencies:** Allocation helpers and `CURLcode`.
- **Integration role:** Common safe string/binary accumulation primitive across internals.
- **Risks:** On append failure buffer is freed/reset; pointer returned by `ptr/uptr` invalidates after mutation.
- **Study notes:** Distinguish `setlen` (keep head) vs `tail` (keep tail), and ownership transfer via `take`.

## `sources/base-system/curl/docs/internals/HASH.md`
- **Purpose:** Generic internal hash table abstraction with pluggable hash/compare/destructors.
- **Important symbols/config:** `Curl_hash_{init,add,add2,delete,pick,destroy,clean,clean_with_criterium,count,start_iterate,next_element}`.
- **Dependencies:** Caller-provided hash/comparator/dtor callbacks.
- **Integration role:** O(1)-ish keyed storage utility used by multiple subsystems.
- **Risks:** Iterator invalid if table mutates; poor hash/comparator choices degrade behavior.
- **Study notes:** `add2` enables per-entry destructor override; initialization is separate from lazy allocation.

## `sources/base-system/curl/docs/internals/LLIST.md`
- **Purpose:** Allocation-free linked-list utility with external node storage.
- **Important symbols/config:** `Curl_llist_{init,destroy,append,insert_next,head}` and node APIs `Curl_node_{uremove,remove,elem,next}`.
- **Dependencies:** Caller-owned node structs; optional list destructor callback.
- **Integration role:** Lightweight intrusive list used where ownership and memory control matter.
- **Risks:** Same node cannot be in multiple lists unless separate node storage exists; docs show a likely naming typo (`Curl_llist_remove` vs node-remove APIs).
- **Study notes:** Treat structs as opaque outside `llist.c` despite examples showing embedded node fields.

## `sources/base-system/curl/docs/internals/MID.md`
- **Purpose:** Transfer identifiers (`mid`) for stable easy-handle referencing inside multi.
- **Important symbols/config:** Reserved IDs `0` (admin), `UINT_MAX` (invalid); table `multi->xfers`; set types `uint_bset`/`uint_spbset`.
- **Dependencies:** `uint-table.[ch]`, `UINT_SETS.md`, multi lifecycle.
- **Integration role:** Safer iteration and cross-reference tracking versus raw pointers when handles are added/removed.
- **Risks:** Partial codebase migration (not all pointer refs converted); ID reuse implications if assumptions on monotonic uniqueness leak out.
- **Study notes:** Understand table growth threshold behavior and why it reduces immediate ID reuse.

## `sources/base-system/curl/docs/internals/MQTT.md`
- **Purpose:** Describes curl’s MQTT usage model for subscribe/publish and current limitations.
- **Important symbols/config:** `mqtt://` and `mqtts://`; GET=subscribe, POST (`-d`)=publish; keepalive/upkeep option mention.
- **Dependencies:** Transfer engine + TLS for MQTTS.
- **Integration role:** Maps MQTT semantics into curl’s request model.
- **Risks:** QoS limited to 0 for publish, no retain flag, naive EAGAIN split-message handling.
- **Study notes:** Response format for subscribe includes 2-byte topic length + topic + payload.

## `sources/base-system/curl/docs/internals/MULTI-EV.md`
- **Purpose:** Internal event-driven multi-socket orchestration.
- **Important symbols/config:** `lib/multi_ev.[ch]`; assess APIs `Curl_multi_ev_assess_xfer/conn`; cleanup hooks `*_xfer_done`, `*_conn_done`, `*_socket_done`.
- **Dependencies:** `multi->socket_cb`, socket hash tracking (`mev_sh_entry`), connection cache/internal admin handle.
- **Integration role:** Diffs current vs prior pollsets and emits precise socket callback changes for app event loops.
- **Risks:** Must clean tracking before socket close due to FD reuse; many-to-one socket↔transfer mappings are easy to mishandle.
- **Study notes:** Separate transfer-scoped and connection-scoped event tracking models.

## `sources/base-system/curl/docs/internals/NEW-PROTOCOL.md`
- **Purpose:** Policy/guidance for proposing new protocol support.
- **Important symbols/config:** Emphasis on transfer-oriented client semantics, URL scheme legitimacy, broad usage, tests/docs/code quality.
- **Dependencies:** Project governance, CI/test infrastructure, coding standards.
- **Integration role:** Sets acceptance bar and review framing for protocol additions.
- **Risks:** “Do not compare with legacy shortcuts” signals stricter modern standards than historical code.
- **Study notes:** Key gate is mutual project benefit, not just technical feasibility.

## `sources/base-system/curl/docs/internals/PEERS.md`
- **Purpose:** Defines `Curl_peer` endpoint identity and routing semantics (`origin`, `via_peer`, proxy peers).
- **Important symbols/config:** Fields for normalized hostname, port, IPv6/scope, unix socket, scheme; refcounted `Curl_peer_link/unlink`.
- **Dependencies:** Connection filters (`SETUP`), proxy/TLS layers, credential handling.
- **Integration role:** Central abstraction for “who we talk to” through direct/proxy/connect-to/unix-socket paths.
- **Risks:** Credential leak history motivates strict peer matching; TLS verification must align with logical origin even via `via_peer`.
- **Study notes:** Understand peer selection per hop (DNS/TCP target vs TLS identity target).

## `sources/base-system/curl/docs/internals/PORTING.md`
- **Purpose:** Practical path for porting libcurl to unsupported OS/build setups.
- **Important symbols/config:** Build all `lib/` C files, define OS macro, add `config-operatingsystem.h` include in `curl_config.h`, use `CURL_DISABLE_*` early.
- **Dependencies:** `lib/Makefile.inc`, per-platform config headers.
- **Integration role:** Bootstraps bring-up strategy before full feature parity.
- **Risks:** Misconfigured feature macros produce subtle compile/runtime issues; initially disabling features can hide missing integrations.
- **Study notes:** Iterate warnings/errors primarily through config header tuning.

## `sources/base-system/curl/docs/internals/RATELIMITS.md`
- **Purpose:** Token-bucket-like rate limiting for upload/download, plus scheduler interaction.
- **Important symbols/config:** `struct Curl_rlimit` (`rate_per_sec`, `tokens`, `burst_per_sec`, `ts`, `spare_us`, `blocked`); options `CURLOPT_MAX_RECV_SPEED_LARGE`, `CURLOPT_MAX_SEND_SPEED_LARGE`.
- **Dependencies:** Progress state, client reader/writer paths, protocol-specific flow control (H2/H3).
- **Integration role:** Enforces transfer speed and suppresses unnecessary polling/CPU when throttled.
- **Risks:** Backend gaps (quiche download limit caveat), negative-token overshoot behavior, delayed effect on H2/H3 windows.
- **Study notes:** Distinguish speed enforcement from transfer suspension mechanics (`TOOFAST` timer, pollset pruning).

## `sources/base-system/curl/docs/internals/README.md`
- **Purpose:** Directory-level scope statement for libcurl internal docs.
- **Important symbols/config:** N/A.
- **Dependencies:** Points to public docs for public APIs.
- **Integration role:** Documentation boundary marker.
- **Risks:** Minimal content; readers must navigate sibling docs for details.
- **Study notes:** Use as entry-point, not a technical reference.

## `sources/base-system/curl/docs/internals/SCORECARD.md`
- **Purpose:** Documents `tests/http/scorecard.py` performance benchmarking harness.
- **Important symbols/config:** Modes `--downloads/--uploads/--requests`, protocols `h1/h2/h3`, `--json`, SOCKS options, `--flame`.
- **Dependencies:** curl pytest environment, local httpd/Caddy, optional danted, `perf`/`dtrace`, FlameGraph repo.
- **Integration role:** Reproducible perf regression/improvement tracking in controlled scenarios.
- **Risks:** Not real-world benchmarking; flame mode needs elevated privileges and platform support limits.
- **Study notes:** For flame graphs, isolate to a single meaningful run to keep stacks interpretable.

## `sources/base-system/curl/docs/internals/SPLAY.md`
- **Purpose:** Self-balancing timeout tree used for scalable expiration handling.
- **Important symbols/config:** `Curl_splay`, `Curl_splayinsert`, `Curl_splaygetbest`, `Curl_splayremove`, `Curl_splayset/get`.
- **Dependencies:** `struct Curl_easy` timeout linked lists and scheduler logic.
- **Integration role:** Fast next-expiry lookup and expired-timeout draining across many transfers.
- **Risks:** Tree iteration/modification correctness is subtle; each easy has one active tree node despite multiple pending timeouts.
- **Study notes:** Internal pattern: tree keyed by per-easy nearest timeout, remainder stays in easy-local sorted list.

## `sources/base-system/curl/docs/internals/STRPARSE.md`
- **Purpose:** Pointer-advancing parsing helpers for structured string/token parsing.
- **Important symbols/config:** `struct Curl_str`; parsers `curlx_str_*` for words, delimiters, numbers, hex/octal, quotes, blanks/newlines, compares, nudge.
- **Dependencies:** Null-terminated input requirement.
- **Integration role:** Shared low-level parser toolkit that reduces ad hoc parsing bugs.
- **Risks:** Off-edge reads if input not null-terminated; many funcs require non-empty token and strict maxima.
- **Study notes:** Chaining style is core; non-zero return indicates parse failure.

## `sources/base-system/curl/docs/internals/THRDPOOL-AND-QUEUE.md`
- **Purpose:** Async work execution primitives: generic thread pool and bidirectional thread queue.
- **Important symbols/config:** `Curl_thrdpool_*` callbacks (`take/process/return`), `Curl_thrdq_*` callbacks (`free/process/event`), min/max threads, idle timeout, send-queue max.
- **Dependencies:** pthreads or Win32 threading, mutex/condition vars.
- **Integration role:** Offloads opaque work items while integrating completion signaling back to user code.
- **Risks:** Deadlock risk if callbacks call pool APIs; ownership rules strict (sent/taken items should not be externally referenced).
- **Study notes:** `process` runs unlocked; other callback contexts are under lock.

## `sources/base-system/curl/docs/internals/TIME-KEEPING.md`
- **Purpose:** Defines monotonic time strategy and fixes for historical “time jump” bugs.
- **Important symbols/config:** `curlx_now()` as monotonic source; transfer-facing `Curl_pgrs_now(data)` preferred; multi/easy cached “now”.
- **Dependencies:** Multi/easy progress/timeline code.
- **Integration role:** Ensures consistent causal ordering of transfer timeline events and timeout calculations.
- **Risks:** Storing `Curl_pgrs_now()` pointer beyond call scope is invalid; mixing direct `curlx_now()` with cached now can reintroduce inconsistencies.
- **Study notes:** Use direct `curlx_now()` mainly in loop orchestration, not transfer event stamping.

## `sources/base-system/curl/docs/internals/TLS-SESSIONS.md`
- **Purpose:** Session ticket cache design, keying, TLS1.2 vs TLS1.3 semantics, and persistence model.
- **Important symbols/config:** `ssl_peer_key` composition (host/port + TLS config traits), put/take/return cache lifecycle, salted SHA256 export/import for privacy-preserving persistence.
- **Dependencies:** SSL connection filters, ALPN/0-RTT decisions, client-cert/SRP matching.
- **Integration role:** Enables safe resumption and optional 0-RTT while preventing cross-config ticket misuse.
- **Risks:** Peer keys leak host privacy if persisted; file-path-based key material doesn’t reflect file content changes; TLS1.3 ticket reuse rules are stricter.
- **Study notes:** Key conceptual split: exact-match runtime cache vs salted-hash rediscovery on import.

## `sources/base-system/curl/docs/internals/UINT_SETS.md`
- **Purpose:** Data structures for `uint32_t` handle/index tracking optimized for multi.
- **Important symbols/config:** `uint32_tbl`, `uint32_bset`, `uint32_spbset`, `uint32_hash`; safe iteration contracts during add/remove/resize.
- **Dependencies:** MID/multi internals and high-scale transfer/socket tracking.
- **Integration role:** Provides efficient ID->pointer lookup and set membership models for different density patterns.
- **Risks:** `uint32_tbl` add can degrade toward O(N) under high occupancy; sparse set worst-case chunk fragmentation.
- **Study notes:** Pick structure by density/access pattern: table for direct mapping, bset for dense membership, spbset for sparse socket-like associations.

## `sources/base-system/curl/docs/internals/WEBSOCKET.md`
- **Purpose:** Internal overview of libcurl WebSocket support, APIs, behavior, and roadmap.
- **Important symbols/config:** URL schemes `ws://`, `wss://`; APIs `curl_ws_recv/send/meta`; option `CURLOPT_WS_OPTIONS` (`CURLWS_RAW_MODE`, `CURLWS_NOAUTOPONG`); `CURLOPT_CONNECT_ONLY=2L` mode.
- **Dependencies:** HTTP(S) upgrade path, TLS options for `wss`, test server `sws`.
- **Integration role:** Adds frame-level WS I/O on top of curl transfer/setup machinery.
- **Risks:** Current max frame size ~64K; failed upgrade returns `CURLE_HTTP_RETURNED_ERROR` even on 2xx; future validation/fuzzing/compression work still pending.
- **Study notes:** Two operation styles matter: callback-delivered frames vs connect-only explicit recv/send loop.

