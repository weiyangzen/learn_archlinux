# Research: sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/conflict_delegate.go

Source group: `group-033497-1c1cfaa3d210`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/broadcast.go`
- **Purpose:** Minimal wrapper implementing `memberlist.Broadcast`/`UniqueBroadcast` for Serf-specific gossip payloads.
- **Key symbols:** `broadcast{msg, notify}`, `Message()`, `Finished()`, `Invalidates()` always `false`.
- **Dependencies:** `github.com/hashicorp/memberlist`.
- **Integration role:** Used by Serf queues (`broadcasts`, `eventBroadcasts`, `queryBroadcasts`) to enqueue encoded wire messages and optionally signal completion via `notify`.
- **Risks:** `Finished()` closes `notify`; callers must ensure channel is not closed elsewhere.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/coalesce.go`
- **Purpose:** Generic event coalescing loop with two timers: max coalesce quantum and quiescent flush.
- **Key symbols/config:** `coalescer` interface (`Handle`, `Coalesce`, `Flush`), `coalescedEventCh`, `coalesceLoop`, `coalescePeriod`, `quiescentPeriod`.
- **Dependencies:** `time`, Serf `Event` abstraction.
- **Integration role:** Wraps configured `EventCh` in `Create()` when coalescing is enabled.
- **Risks:** Uses `time.After` repeatedly (alloc-heavy under high event rates); potential event-loop blocking if downstream `outCh` blocks.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/coalesce_member.go`
- **Purpose:** Coalesces member lifecycle events by node name and emits grouped `MemberEvent`s per type.
- **Key symbols:** `memberEventCoalescer.lastEvents`, `latestEvents`, `Handle()` for member event types, `Flush()` dedupe logic except `EventMemberUpdate`.
- **Dependencies:** Serf `Event`, `MemberEvent`, `EventType`.
- **Integration role:** Optional member-event noise reduction before client-facing `EventCh`.
- **Risks:** `latestEvents` is not cleared in `Flush()`; stale entries can persist into later batches (notably `EventMemberUpdate` may re-emit).

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/coalesce_user.go`
- **Purpose:** Coalesces user events by event name and keeps only newest Lamport epoch per name.
- **Key symbols:** `latestUserEvents{LTime, Events}`, `userEventCoalescer.events`, `Handle()` gates on `EventUser` + `Coalesce` flag.
- **Dependencies:** Serf `UserEvent`, Lamport ordering.
- **Integration role:** Optional user-event reduction pipeline.
- **Risks:** Same-LTime duplicates are intentionally retained; downstream must tolerate multiple payload variants at same logical time.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/config.go`
- **Purpose:** Central runtime configuration and defaults for Serf behavior.
- **Key symbols/config:** `Config` (timeouts, queue limits, event/query buffers, coalescing knobs, keyring path, merge delegate, metrics labels, node-name validation, msgpack time format), `ProtocolVersionMap`, `DefaultConfig()`, `Init()`.
- **Dependencies:** `memberlist`, `go-metrics/compat`, `log`, `time`, `io`.
- **Integration role:** Consumed by `Create()` to wire delegates, buffers, background tasks, protocol mapping.
- **Risks:** `Logger` and `LogOutput` are mutually exclusive by contract but not enforced here; mis-sized buffers/limits can cause drops/backpressure.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/conflict_delegate.go`
- **Purpose:** Adapter from memberlist conflict callback into Serf conflict handler.
- **Key symbols:** `conflictDelegate.NotifyConflict`.
- **Dependencies:** `memberlist.Node`.
- **Integration role:** Installed in `Create()` as `MemberlistConfig.Conflict`.
- **Risks:** None in file; behavior risk delegated to `Serf.handleNodeConflict`.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/delegate.go`
- **Purpose:** Core memberlist delegate handling gossip receive/send and push/pull state sync.
- **Key symbols:** `NotifyMsg`, `GetBroadcasts`, `LocalState`, `MergeRemoteState`, `NodeMeta`.
- **Dependencies:** `memberlist`, msgpack codec, Serf message types/handlers, metrics.
- **Integration role:** Main protocol bridge: decodes incoming messages, invokes Serf handlers, conditionally rebroadcasts, exports local state during anti-entropy.
- **Risks:** Unknown message types only logged; any decode errors drop messages. `GetBroadcasts` metric label for event msgs uses `d.serf.keyManager.serf.metricLabels` (indirect path, fragile style).

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/event.go`
- **Purpose:** Public event model and query response API.
- **Key symbols:** `EventType`, `Event` interface, `MemberEvent`, `UserEvent`, `Query` methods (`Respond`, `SourceNode`, `Deadline`).
- **Dependencies:** `net`, `time`, `memberlist`, internal message encoder.
- **Integration role:** Defines what clients receive on `EventCh` and how query handlers reply.
- **Risks:** `Query.respondWithMessageAndResponse` is single-use via deadline zeroing; late/double responses return errors, so handlers must be timely and idempotent-aware.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/event_delegate.go`
- **Purpose:** Adapter for memberlist membership callbacks.
- **Key symbols:** `NotifyJoin`, `NotifyLeave`, `NotifyUpdate`.
- **Dependencies:** `memberlist`.
- **Integration role:** Connected in `Create()` as `MemberlistConfig.Events`, feeding Serf’s member state machine.
- **Risks:** None in file; depends on Serf handler locking correctness.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/internal_query.go`
- **Purpose:** Handles Serf-reserved queries (`_serf_*`) internally instead of forwarding to clients.
- **Key symbols/config:** `InternalQueryPrefix`, internal query names (`ping`, `conflict`, keyring operations), `serfQueries.stream/handleQuery`, `nodeKeyResponse`, truncation helper for `list-keys`.
- **Dependencies:** Serf query/event pipeline, keyring APIs, base64, msgpack.
- **Integration role:** Inserted before snapshot/event consumers in `Create()` to process control-plane requests.
- **Risks:** Key list truncation is size-estimate-driven and iterative; still sensitive to payload growth. Internal queries run in goroutines per query.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/keymanager.go`
- **Purpose:** Cluster-wide keyring management client API over Serf queries.
- **Key symbols:** `KeyManager`, `KeyResponse`, `KeyRequestOptions{RelayFactor}`, `InstallKey/UseKey/RemoveKey/ListKeys` (+ options variants), `streamKeyResp`.
- **Dependencies:** Base64 decoding, Serf query subsystem, internal key query names.
- **Integration role:** Operator-facing orchestration for distributed key updates and consistency checks.
- **Risks:** List-key aggregation can be partial on timeout (`NumResp != NumNodes`); write operations serialize via mutex, limiting concurrent key ops by design.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/lamport.go`
- **Purpose:** Thread-safe Lamport logical clock.
- **Key symbols:** `LamportClock.Time`, `Increment`, `Witness`.
- **Dependencies:** `sync/atomic`.
- **Integration role:** Ordering backbone for membership intents, user events, and queries.
- **Risks:** Busy CAS retry loop in `Witness` under extreme contention (usually acceptable given lightweight operation).

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/merge_delegate.go`
- **Purpose:** Optional merge admission hook adapter converting memberlist nodes to Serf `Member`.
- **Key symbols:** `MergeDelegate` interface, `mergeDelegate.NotifyMerge/NotifyAlive`, `nodeToMember`, `validateMemberInfo`.
- **Dependencies:** `memberlist`, `net`.
- **Integration role:** If configured, invoked during cluster merge/alive checks to allow policy decisions.
- **Risks:** Strict validation can reject peers with invalid metadata/IP encoding and abort merge path.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/messages.go`
- **Purpose:** Wire protocol definitions and codec helpers.
- **Key symbols:** `messageType` enum, query flags, filter structs/types, `message*` structs, `encodeMessage/decodeMessage`, `encodeRelayMessage`, `encodeFilter`.
- **Dependencies:** msgpack codec, `net`, `time`.
- **Integration role:** Shared serialization contract across gossip, query, key management, push/pull sync.
- **Risks:** Compatibility tied to message prefixes/order and msgpack time-format option; protocol drift here is high impact.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/ping_delegate.go`
- **Purpose:** Piggybacks network coordinates on ping ACK payloads and updates Vivaldi-like coordinate model.
- **Key symbols:** `PingVersion`, `AckPayload`, `NotifyPingComplete`.
- **Dependencies:** `memberlist.Ping`, Serf `coordinate` package, msgpack, metrics.
- **Integration role:** Enabled when `DisableCoordinates=false`; improves RTT-distance estimation and cache freshness.
- **Risks:** Version mismatch or decode failures drop coordinate updates; stale/invalid coords are rejected and counted.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/query.go`
- **Purpose:** Query parameter encoding, response tracking, query filtering, and relay helper utilities.
- **Key symbols/config:** `QueryParam` (filters, ack, relay, timeout), `DefaultQueryTimeout` formula (`GossipInterval * QueryTimeoutMult * ceil(log10(N+1))`), `QueryResponse`, `shouldProcessQuery`, `relayResponse`, `kRandomMembers`.
- **Dependencies:** `regexp`, `math/rand`, `memberlist`, Serf message/filter encoding.
- **Integration role:** Used by `Serf.Query()` and incoming query handling to target nodes and collect bounded-time responses.
- **Risks:** Filter regex compilation per message can be costly; response/ack channels can drop on backpressure (`default` case returns error).

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/serf.go`
- **Purpose:** Main Serf runtime: creation, membership state machine, gossip/query/user-event processing, lifecycle, maintenance loops.
- **Key symbols/config:** `Serf` struct (locks, clocks, queues, buffers, delegates, snapshotter, key manager, coordinate cache), lifecycle APIs (`Create`, `Join`, `Leave`, `Shutdown`), operations (`UserEvent`, `Query`, `SetTags`, `ForceLeave`), handlers (`handleNode*`, `handleUserEvent`, `handleQueryResponse`), queue depth enforcement.
- **Dependencies:** `memberlist`, metrics, msgpack, coordinate client, snapshotter, internal query/key systems.
- **Integration role:** Orchestrates all files in this work item; installs delegates, wraps `EventCh` pipeline (coalesce/internal/snapshot), and manages anti-entropy + rebroadcast logic.
- **Risks:** High concurrency surface (multiple locks/channels/goroutines). Event channel blocking can stall internals. Intent/event/query buffers trade memory vs duplicate suppression window.

### `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/serf/snapshot.go`
- **Purpose:** Durable append-log snapshot of alive nodes and Lamport clocks for restart recovery and replay suppression.
- **Key symbols/config:** `Snapshotter`, `NewSnapshotter`, `teeStream`, `stream`, `processMemberEvent/UserEvent/Query`, `compact`, `replay`; constants for flush intervals, compaction threshold, channel sizes.
- **Dependencies:** filesystem I/O, buffered writers, metrics, event model.
- **Integration role:** Optional `Create()` stage that wraps event stream, persists state, restores `aliveNodes` + clocks, and supports rejoin behavior.
- **Risks:** Non-blocking forwarding in `teeStream` drops events when `streamCh`/`outCh` are full (intentional to avoid blocking). Snapshot corruption/IO errors rely on periodic compaction recovery attempts.

### Study Notes (cross-file)
- Coalescing, snapshotting, and internal-query handling are layered wrappers around `EventCh`; order in `Create()` is important for semantics.
- Lamport clocks are split by domain (`clock`, `eventClock`, `queryClock`), with replay windows enforced by ring buffers (`eventBuffer`, `queryBuffer`).
- Query subsystem uses direct UDP replies plus optional relays; reliability depends on timeout, relay factor, and channel consumption speed.
- Key management is fully query-driven control-plane logic; failures are reported per node and aggregated.

