# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/raft/transport/transport.go

Source group: `group-033827-6bd296ccf4e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/raft/transport/peer.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/raft/transport/peer.go)

- **Purpose:** Implements per-remote-node Raft transport worker. It owns one gRPC connection, queues outbound `raftpb.Message`, sends them (including snapshot streaming), tracks liveness, and handles deferred address switchovers.
- **Important symbols/configuration:**  
  - `GRPCMaxMsgSize` (4 MiB) caps per-message gRPC payload assumptions.  
  - `peer.msgc` buffered channel (`4096`) is the non-blocking send queue.  
  - `sendProcessMessage` uses streaming RPC `StreamRaftMessage` with a watchdog (`SendTimeout`) instead of a single global stream timeout.  
  - Snapshot helpers: `needsSplitting`, `splitSnapshotData`, `raftMessagePayloadSize` split `MsgSnap` into chunked stream requests.  
  - State/liveness: `active`, `becameActive`, `setActive/setInactive/activeTime`.
- **Dependencies:**  
  - Swarmkit APIs: `api.RaftClient` (`StreamRaftMessage`, `ProcessRaftMessage`, `ResolveAddress`), `api.HealthClient`.  
  - Raft core: `go.etcd.io/raft/v3`, `raftpb`.  
  - Membership signaling via `membership.ErrMemberRemoved`.  
  - gRPC status/codes for fallback/error branching.
- **Integration role:**  
  - Called by `Transport.Send` through `peer.send`.  
  - Reports outcomes upward through `Transport.config` callbacks: `ReportUnreachable`, `ReportSnapshot`, `NodeRemoved`, `UpdateNode`.  
  - `run()` is the long-lived sender loop; `handleAddressChange()` lazily promotes `newAddr` after failure + health check.
- **Risks / edge cases:**  
  - `send` marks peer inactive on enqueue failure (including full queue), conflating backpressure with connectivity failure.  
  - `raftMessagePayloadSize` can become non-positive if message overhead exceeds `GRPCMaxMsgSize`; chunk logic could misbehave in extreme metadata-heavy snapshots.  
  - `stream.CloseAndRecv()` error on send failure is ignored.  
  - Fallback to unary RPC only on `codes.Unimplemented`; other stream incompatibilities won’t fallback.
- **Study notes:**  
  - Watchdog design is intentional to avoid prior global stream timeout behavior; this is a critical historical rationale in comments.  
  - Address updates are “best effort eventually consistent” under rapid address churn.

## [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/raft/transport/transport.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/raft/transport/transport.go)

- **Purpose:** Cluster-level transport manager around `peer` instances. Provides non-blocking Raft message dispatch, peer lifecycle management, unknown-peer resolution flow, and shared shutdown semantics.
- **Important symbols/configuration:**  
  - `Config` embeds `Raft` callback interface and transport knobs (`HeartbeatInterval`, `SendTimeout`, TLS `Credentials`, `RaftID`).  
  - `Transport.peers` map is the authoritative peer registry.  
  - `unknownc` channel routes messages for unknown IDs to async resolution/send path.  
  - `deferredConns` keeps removed-peer conns alive for 8s before closing (grace/drain behavior).  
  - `dial()` sets interceptors, backoff, optional TLS, custom TCP dialer, and `MaxCallRecvMsgSize(math.MaxInt32)`.
- **Dependencies:**  
  - gRPC client stack + prometheus interceptors.  
  - etcd/raft `raftpb.Message` and snapshot status callbacks.  
  - Internal `peer` type for actual wire operations.
- **Integration role:**  
  - Entry points used by Raft layer: `Send`, `AddPeer`, `RemovePeer`, `UpdatePeer`, `HealthCheck`, `PeerConn`, `Active`, `LongestActive`.  
  - Unknown recipient flow: `Send` -> `unknownc` -> `sendUnknownMessage` -> `resolvePeer` (via longest-active node’s `ResolveAddress`) -> temporary peer send.
- **Risks / edge cases:**  
  - `unknownc` is unbuffered but used with non-blocking send (`select ... default`), so unknown-peer messages are likely dropped unless receiver is ready at that instant.  
  - `longestActive()` has a logic flaw: `longestTime` is never initialized when first active peer is selected, making later comparisons against zero-time incorrect/non-deterministic by map iteration order.  
  - `dial()` uses deprecated patterns (`WithInsecure`, `WithTimeout`, `WithDialer`) in newer gRPC ecosystems; vendor pin likely masks this but upgrades are risky.  
  - `RemovePeer` defers conn close; if many churn events happen, temporary connection retention may increase resource pressure.
- **Study notes:**  
  - `withContext` ties external operation contexts to transport lifetime; useful pattern to audit for cancellation leaks.  
  - Unknown-peer address resolution depends on at least one active peer; failure mode is explicit via `longestActive` error path.

