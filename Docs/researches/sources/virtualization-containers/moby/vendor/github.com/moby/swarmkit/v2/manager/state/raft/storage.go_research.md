# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/raft/storage.go

Source group: `group-033824-8ab7c46053a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/raft/raft.go`

- **Purpose**
  - Primary SwarmKit Raft node implementation: lifecycle, consensus loop, membership RPCs, proposal flow, leadership signaling, and coordination with transport/storage/memory store.
- **Important symbols/configuration**
  - `Node`, `NodeOptions`, `LeadershipState`, `EncryptionKeys`, `EncryptionKeyRotator`.
  - Key defaults: `TickInterval=1s`, `SendTimeout=2s`, `DefaultNodeConfig()` (`HeartbeatTick=1`, `ElectionTick=10`, quorum checks enabled), `DefaultRaftConfig()` snapshot/log retention knobs.
  - Core state flags/channels: `signalledLeadership`, `isMember`, `RemovedFromRaft`, `doneCh`, `stopped`, `snapshotInProgress`, `ticksWithNoLeader`.
- **Dependencies**
  - etcd Raft (`raft.Node`, `raftpb`), SwarmKit API/CA/store/membership/transport/storage, gRPC, metrics, watch queue, encryption key rotation hooks.
- **Integration role**
  - Implements Raft RPC surfaces (`Join`, `Leave`, `ProcessRaftMessage`, `StreamRaftMessage`, `ResolveAddress`) and drives replication into `store.MemoryStore`.
  - Orchestrates startup modes: restart from WAL/snapshot, bootstrap single-node cluster, or join existing cluster.
  - Main `Run` loop handles ticks, `Ready()` batches, persistence, message sending, committed-entry apply, leadership transitions, and snapshot/rotation flow.
  - Proposal path: `processInternalRaftRequest` + `wait` map for synchronous commit acknowledgement.
- **Risks**
  - Concurrency complexity (`stopMu`, `membershipLock`, `addrLock`, atomics, async snapshot goroutines) is high; lock ordering mistakes can deadlock.
  - Leadership edge handling is subtle: waits are canceled on leader loss; race windows are guarded but fragile.
  - `LeaderConn` uses heuristic `lostQuorumTimeout`; may return quorum-loss error before recovery in unstable networks.
  - Membership changes depend on leader-only paths (`SetAddr`, `removeMember`, `configure`), so temporary leader churn can stall ops.
  - Some failures are logged and continued (e.g., send/apply errors), so degraded states may persist without immediate hard fail.
- **Study notes**
  - Read in this order: `JoinAndStart` -> `Run` -> `processCommitted/processEntry/processConfChange` -> membership methods -> proposal/configure waits.
  - Track invariants: `signalledLeadership` gating proposals, `appliedIndex/snapshotMeta/writtenWALIndex` for snapshot + key rotation correctness.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/raft/storage.go`

- **Purpose**
  - Durable Raft state handling: disk bootstrap, WAL/snapshot replay, force-new-cluster recovery path, snapshot creation/compaction, and snapshot restore into memory store.
- **Important symbols/configuration**
  - `readFromDisk`, `loadAndStart`, `newRaftLogs`, `triggerSnapshot`, `clusterSnapshot`.
  - Metrics: `snapshotLatencyTimer`.
  - Encryption behavior: pending/current DEK logic in `readFromDisk` with fallback on `ErrCannotDecrypt`.
- **Dependencies**
  - `storage.EncryptedRaftLogger`, `manager/encryption`, etcd Raft `MemoryStorage`, SwarmKit `api.Snapshot`, in-memory store restore/save.
- **Integration role**
  - Supplies `JoinAndStart` with restored `Config.ID`, `bootstrapMembers`, and in-memory raft log/snapshot state.
  - `forceNewCluster` rewrites membership conf changes and commits them to WAL for quorum reset scenarios.
  - `triggerSnapshot` captures store + membership, writes snapshot, and compacts in-memory raft log for slow-follower retention policy.
- **Risks**
  - `forceNewCluster` mutates history semantics; misuse can drop uncommitted entries and reshape membership.
  - `triggerSnapshot` is async and stateful (`snapshotInProgress`); sequencing bugs can affect rotation/snapshot completion.
  - `loadAndStart` calls `Fatal` on WAL save failure in force-new-cluster path, causing process termination.
- **Study notes**
  - Focus on DEK-rotation recovery branch in `readFromDisk` and how `triggerSnapshot` pairs with rotation completion logic in `raft.go`.
  - Verify understanding of membership reconstruction from snapshot + committed conf-change entries.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/raft/util.go`

- **Purpose**
  - Small support layer: gRPC dialing, Raft service registration, and wait helpers for leader/cluster readiness.
- **Important symbols/configuration**
  - `dial`: TCP dialer override, TLS creds, Prometheus interceptors, optional timeout/backoff.
  - `Register`: binds both `RaftServer` and `RaftMembershipServer`.
  - `WaitForLeader`, `WaitForCluster`: polling/watch-based readiness gates.
- **Dependencies**
  - gRPC + credentials, grpc-prometheus interceptors, SwarmKit API/state/store.
- **Integration role**
  - Shared connection helper used by join/health/peer communication paths.
  - Used by higher-level startup flows that need leader or committed cluster object before serving.
- **Risks**
  - `WaitForLeader` is polling-based (50ms ticker), potentially noisy under long unavailability.
  - `dial` behavior tightly depends on TLS creds correctness; misconfig breaks cluster join/health checks.
- **Study notes**
  - Cross-check all call sites of `dial` in `raft.go` to understand connection/error propagation.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/raft/wait.go`

- **Purpose**
  - In-memory rendezvous mechanism mapping request IDs to waiters for synchronous completion/cancellation of proposals/config changes.
- **Important symbols/configuration**
  - `waitItem{ch, cb, cancel}`, `wait.register`, `wait.trigger`, `wait.cancel`, `wait.cancelAll`.
  - Channels are buffered (`size=1`) to avoid sender blocking on trigger.
- **Dependencies**
  - Standard `sync` only; consumed heavily by `Node.processInternalRaftRequest` and `Node.configure`.
- **Integration role**
  - Bridges asynchronous raft commit/apply events back to caller-facing synchronous APIs.
  - Cancellation path is central for leadership loss and shutdown behavior.
- **Risks**
  - `register` panics on duplicate ID; correctness depends on global uniqueness from `reqIDGen`.
  - `cancelAll` executes under lock while invoking `cancel`; callbacks must stay lightweight to avoid lock contention.
- **Study notes**
  - This file is small but critical for liveness; pair it with leadership transition logic in `Run` and proposal wait branches in `processInternalRaftRequest`.

