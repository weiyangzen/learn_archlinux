# Research: sources/virtualization-containers/moby/vendor/go.etcd.io/raft/v3/tracker/inflights.go

Source group: `group-034114-96fabd9ecb00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/go.etcd.io/raft/v3/tracker/inflights.go`

- **Purpose**
  - Implements a bounded ring-buffer (`Inflights`) tracking outstanding `MsgApp` sends per follower: count-limited and optionally byte-limited.
- **Important symbols / configuration**
  - `type inflight { index, bytes }`: one append RPC’s last log index + payload size.
  - `type Inflights`: `start`, `count`, `bytes`, `size`, `maxBytes`, `buffer`.
  - `NewInflights(size, maxBytes)`: byte limit is soft (single message may cross threshold).
  - `Add(index, bytes)`: requires `!Full()`, panics otherwise, assumes monotonic indexes.
  - `FreeLE(to)`: frees all tracked messages with `index <= to` and updates ring start.
  - `Full()`: true when message slots full or byte budget reached.
- **Dependencies**
  - No external imports; pure local data-structure logic.
- **Integration role**
  - Used by `Progress` flow control in replication state to throttle append traffic and reclaim quota on follower ACK/replies.
- **Risks / edge cases**
  - Misordered/non-monotonic `Add` calls break correctness assumptions.
  - Calling `Add` when full panics (caller discipline required).
  - Not thread-safe; requires serialized access by Raft state machine loop.
  - `maxBytes=0` disables byte throttling; can increase burst memory/network pressure.
- **Study notes**
  - Ring behavior (`start + count` modulo `size`) and `grow()` strategy are central.
  - `FreeLE` is the ACK path counterpart to `Add`; read together with `Progress.SentEntries` and response handlers.

---

## `sources/virtualization-containers/moby/vendor/go.etcd.io/raft/v3/tracker/progress.go`

- **Purpose**
  - Models leader-side replication state for one follower/learner, including log position, throttling, snapshot mode, and state transitions.
- **Important symbols / configuration**
  - Core fields: `Match`, `Next` (invariant `Match < Next`), `sentCommit`, `State`, `PendingSnapshot`, `RecentActive`, `MsgAppFlowPaused`, `Inflights`, `IsLearner`.
  - State transitions:
    - `BecomeProbe()`: probing mode, conservative `Next`.
    - `BecomeReplicate()`: steady streaming mode.
    - `BecomeSnapshot(snapshoti)`: pause appends, wait for snapshot recovery.
  - Send/receive updates:
    - `SentEntries(entries, bytes)`: optimistic `Next` advance in replicate mode; updates inflights and pause flag.
    - `MaybeUpdate(n)`: handles ACK, advances `Match/Next`, unpauses.
    - `MaybeDecrTo(rejected, matchHint)`: handles rejection/backoff, with different logic in replicate vs probe.
  - Flow checks: `IsPaused()`, `CanBumpCommit(index)`, `SentCommit(commit)`.
  - Debugging/stringification: `String()`, `ProgressMap.String()`.
- **Dependencies**
  - Stdlib: `fmt`, `slices`, `strings`.
  - Internal package types: `StateType`, `Inflights`.
- **Integration role**
  - Per-peer unit used by leader logic in `raft` core to decide when/how much to send, when to probe, and when to switch to snapshot transfer.
- **Risks / edge cases**
  - Incorrect state transition ordering can regress `sentCommit` or stall replication.
  - `SentEntries` panics if called in unsupported state.
  - Probe-mode pausing currently conditioned on `entries > 0` (noted TODO), which may preserve legacy quirks.
  - `Inflights` usage must stay in-order with reply-based freeing to avoid false saturation.
- **Study notes**
  - Read this as a distributed state machine with behavior split across this file and higher-level `raft` message handlers.
  - Track invariants around `Match/Next/sentCommit` during rejection and snapshot recovery paths.

---

## `sources/virtualization-containers/moby/vendor/go.etcd.io/raft/v3/tracker/state.go`

- **Purpose**
  - Defines follower replication state enum used by `Progress`.
- **Important symbols / configuration**
  - `StateType` values: `StateProbe`, `StateReplicate`, `StateSnapshot`.
  - `String()` maps enum values via `prstmap`.
- **Dependencies**
  - No imports; consumed by `progress.go` and broader tracker/raft logic.
- **Integration role**
  - Canonical state labels for replication mode transitions and pause behavior.
- **Risks / edge cases**
  - `String()` uses direct array index lookup; invalid enum values would panic.
- **Study notes**
  - Keep semantic intent per state in mind when analyzing `MaybeDecrTo`, `SentEntries`, and `IsPaused`.

---

## `sources/virtualization-containers/moby/vendor/go.etcd.io/raft/v3/tracker/tracker.go`

- **Purpose**
  - Implements cluster-wide tracking: active config (voters/learners/joint consensus), per-node `Progress`, vote accounting, and committed-index calculation.
- **Important symbols / configuration**
  - `Config`: `Voters quorum.JointConfig`, `AutoLeave`, `Learners`, `LearnersNext`; includes detailed learner-demotion invariant commentary.
  - `Config.Clone()`: deep-copy of map fields and joint voter sets.
  - `ProgressTracker`: embeds `Config`; adds `Progress`, `Votes`, `MaxInflight`, `MaxInflightBytes`.
  - `MakeProgressTracker(maxInflight, maxBytes)`: initializes empty baseline tracker.
  - `ConfState()`: exports protobuf `raftpb.ConfState`.
  - Commit/quorum paths:
    - `Committed()`: quorum-based committed index from `Progress.Match`.
    - `QuorumActive()`: computes activity-based quorum status.
  - Membership helpers: `IsSingleton()`, `VoterNodes()`, `LearnerNodes()`, `Visit(...)` (stable sorted iteration).
  - Elections: `ResetVotes()`, `RecordVote()`, `TallyVotes()`.
- **Dependencies**
  - Stdlib: `fmt`, `slices`, `strings`.
  - Internal: `go.etcd.io/raft/v3/quorum`, `go.etcd.io/raft/v3/raftpb`.
- **Integration role**
  - Central coordination object for Raft leader/candidate behavior: membership transitions, commit advancement, liveness checks, and election tallies.
- **Risks / edge cases**
  - Correctness depends on `Config` invariants (no voter/learner overlap except transitional intent via `LearnersNext`).
  - `Votes` may include stale ids; code intentionally filters for informational counts but quorum result still uses current voter set.
  - Ordering-sensitive paths rely on deterministic `Visit` sorting to avoid nondeterministic behavior in callers/tests.
- **Study notes**
  - Joint consensus semantics (`Voters[0]` incoming, `Voters[1]` outgoing) are key to understanding `Committed()` and `VoteResult`.
  - Follow how `MaxInflight*` is used when constructing per-node `Progress.Inflights` in surrounding raft configuration code (not shown here).

