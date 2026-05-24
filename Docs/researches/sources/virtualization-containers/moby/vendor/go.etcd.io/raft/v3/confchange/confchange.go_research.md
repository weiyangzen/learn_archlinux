# Research: sources/virtualization-containers/moby/vendor/go.etcd.io/raft/v3/confchange/confchange.go

Source group: `group-034111-a861674615a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/go.etcd.io/raft/v3/confchange/confchange.go`

- **Purpose**: Core engine for Raft membership transitions. `Changer` applies validated config mutations for simple changes and joint-consensus transitions, while keeping `tracker.Config` and `tracker.ProgressMap` consistent.
- **Important symbols / config**:
  - `Changer{Tracker, LastIndex}`: input state plus log index used for initializing new replica progress.
  - `EnterJoint(autoLeave, ccs...)`: moves from single config to joint config (`incoming && outgoing`) and applies changes to incoming side.
  - `LeaveJoint()`: exits joint config, promotes `LearnersNext` to `Learners`, drops obsolete outgoing-only peers.
  - `Simple(ccs...)`: applies non-joint changes but enforces at most one voter delta via `symdiff`.
  - `apply`, `makeVoter`, `makeLearner`, `remove`, `initProgress`: mutation primitives.
  - `checkInvariants` + `checkAndCopy`/`checkAndReturn`: hard safety checks (progress entries exist, learner/voter disjointness, joint/non-joint shape constraints, `AutoLeave` validity).
  - Helpers: `nilAwareAdd/Delete`, `joint`, `incoming/outgoing`, `Describe`.
- **Dependencies**:
  - `go.etcd.io/raft/v3/quorum` for majority/joint voter sets.
  - `go.etcd.io/raft/v3/tracker` for per-node replication progress and inflight control.
  - `go.etcd.io/raft/v3/raftpb` (`ConfChangeSingle` and change types).
  - Standard `errors`, `fmt`, `strings`.
- **Integration role**: This is the authoritative transition logic used by higher-level Raft code when applying membership changes or validating proposal results before committing state into active tracker config.
- **Risks / edge cases**:
  - `initProgress.Next = max(LastIndex,1)` is explicitly noted as optimistic; may cause extra probe/snapshot churn for brand-new replicas.
  - `Simple` rejects multi-voter changes; callers must use joint mode for larger topology changes.
  - Zero-voter end state is forbidden in `apply`, but bootstrap from empty is intentionally allowed for initial construction.
  - `NodeID==0` changes are silently ignored by design (etcd downstream behavior), which can hide upstream intent bugs if not monitored.
- **Study notes**:
  - Track the invariant model first: voter sets (`Voters[0]/Voters[1]`), `Learners`, `LearnersNext`, and `Progress.IsLearner` must agree.
  - Understand staged demotion path: voter in outgoing set cannot immediately become learner; it is deferred via `LearnersNext` until `LeaveJoint`.
  - Read with Raft thesis §4.3 terminology (`C_old`, `C_new`, `C_new,old`) to map method semantics.

## `sources/virtualization-containers/moby/vendor/go.etcd.io/raft/v3/confchange/restore.go`

- **Purpose**: Reconstructs a tracker configuration from a serialized `raftpb.ConfState` by translating state into executable `ConfChangeSingle` operations and replaying them through `Changer`.
- **Important symbols / config**:
  - `toConfChangeSingle(cs)`: emits two operation streams:
    - `out`: build former outgoing voter set as a temporary single config.
    - `in`: remove outgoing voters, then add desired incoming voters, learners, and `LearnersNext`.
  - `chain(chg, ops...)`: sequentially applies generated ops, feeding each result back into `chg.Tracker`.
  - `Restore(chg, cs)`: orchestrates replay:
    - Non-joint `ConfState`: apply `incoming` via repeated `Simple`.
    - Joint `ConfState`: apply `outgoing` via `Simple`, then `EnterJoint(cs.AutoLeave, incoming...)`.
- **Dependencies**:
  - `raftpb.ConfState` as serialized source of voters/learners/joint flags.
  - `confchange.Changer` methods (`Simple`, `EnterJoint`) for validation/invariant enforcement.
  - `tracker.Config`/`ProgressMap` for returned reconstructed runtime state.
- **Integration role**: Bridge between persisted snapshot/conf-state metadata and live Raft tracking structures, ensuring restoration reuses the same correctness checks as runtime config changes.
- **Risks / edge cases**:
  - Assumes starting `Changer` represents an empty configuration (documented requirement); misuse can yield invalid merged state or errors.
  - Replay is order-sensitive; closures correctly use loop-local `cc := cc` to avoid capture bugs.
  - Reconstruction cannot infer some historical learner details (commented in code), but encodes an equivalent valid end state.
- **Study notes**:
  - The “outgoing then incoming” synthesis is key: it converts static `ConfState` into legal transition steps instead of mutating structs directly.
  - Good example of reusing production mutation paths for restore logic to avoid drift between “normal apply” and “state rebuild.”

