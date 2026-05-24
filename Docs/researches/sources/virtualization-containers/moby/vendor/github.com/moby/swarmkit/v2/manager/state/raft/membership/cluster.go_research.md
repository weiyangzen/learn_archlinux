# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/raft/membership/cluster.go

Source group: `group-033825-c8f7b44d1f5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/raft/membership/cluster.go`

**Purpose**
- Maintains in-memory Raft membership state for SwarmKit manager logic.
- Tracks active members (`members`) and permanently removed Raft IDs (`removed`).
- Publishes peer-list changes through `PeersBroadcast` (`watch.Queue`).

**Important symbols / configuration**
- Errors: `ErrIDExists`, `ErrIDRemoved`, `ErrIDNotFound`, `ErrConfigChangeInvalid`, `ErrCannotUnmarshalConfig`, `ErrMemberRemoved`.
- `Cluster`:
  - `mu sync.RWMutex` for concurrency control.
  - `members map[uint64]*Member` active Raft members by RaftID.
  - `removed map[uint64]bool` tombstones to prevent ID reuse.
  - `PeersBroadcast *watch.Queue` for update notifications.
- Core methods:
  - Mutation: `AddMember`, `RemoveMember`, `UpdateMember`, `ClearMember`, `Clear`.
  - Query: `Members`, `Removed`, `GetMember`, `IsIDRemoved`.
  - Validation: `ValidateConfigurationChange(raftpb.ConfChange)`.

**Dependencies**
- `go.etcd.io/raft/v3/raftpb` for `ConfChange` types.
- `github.com/moby/swarmkit/v2/api` for `RaftMember` and `Peer`.
- `github.com/moby/swarmkit/v2/watch` for pub/sub queue.
- `github.com/gogo/protobuf/proto` for unmarshalling `cc.Context`.

**Integration role**
- Sits between Raft config-change proposals/application and higher-level manager components needing current peer addresses.
- `broadcastUpdate()` turns current member set into `[]*api.Peer` and publishes to subscribers.

**Risks / edge cases**
- `Members()` and `GetMember()` expose pointers; callers can mutate shared member objects outside lock discipline.
- `broadcastUpdate()` runs while lock is held (via callers), so slow publish paths could extend lock hold time.
- `Clear()` resets state but does not publish an empty peer update; subscribers may retain stale view until next mutation.
- `ValidateConfigurationChange()` always unmarshals `cc.Context`; remove/update changes with empty/invalid context fail validation.

**Study notes**
- Distinction between `RemoveMember` (adds tombstone) vs `ClearMember` (no tombstone) is central for Raft ID reuse semantics.
- `UpdateMember` enforces `NodeID` immutability and only updates on address change.

