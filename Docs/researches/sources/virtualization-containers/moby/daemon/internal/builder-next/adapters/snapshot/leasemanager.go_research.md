# Research: sources/virtualization-containers/moby/daemon/internal/builder-next/adapters/snapshot/leasemanager.go

Source group: `group-032436-3180fd07fc80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/moby/daemon/internal/builder-next/adapters/snapshot/layer.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/internal/builder-next/adapters/snapshot/layer.go)
- **Purpose:** Converts snapshot keys/graphdriver layers into canonical `layer.Layer` entries and returns diff chains for BuildKit-facing snapshot operations.
- **Important symbols/configuration:** `GetDiffIDs` (fast path via cached/resolved layer), `EnsureLayer` (single-key lock + convert/register flow), `getDiffChain` (recursive parent-to-child diff list), `getGraphID` (requires `CacheID()` support), Bolt key `keyChainID` writeback.
- **Dependencies:** `graphIDRegistrar` (`ChecksumForGraphID`, `RegisterByGraphID`), `bbolt` metadata buckets, `longpath.MkdirTemp` + tar-split temp file, `errgroup` for parallel parent-resolution/checksum work, OCI `identity.ChainID`.
- **Integration role:** This is the bridge from graphdriver state (`id`, parent graph id, diff checksum) into Docker layerstore chain IDs so other snapshotter paths can treat snapshots as committed layer chains.
- **Risks:** `EnsureLayer` has in-process per-key locking but TODO notes missing broader flight control; duplicate conversion across processes is possible. `tx.Bucket([]byte(key))` is used without nil-check before `Put`, relying on bucket preexistence invariants. Recursive parent `EnsureLayer` can amplify latency on deep chains.
- **Study notes:** Trace callsites of `EnsureLayer` and verify lifecycle assumptions that guarantee bucket creation before chain-id persistence.

## [sources/virtualization-containers/moby/daemon/internal/builder-next/adapters/snapshot/leasemanager.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/internal/builder-next/adapters/snapshot/leasemanager.go)
- **Purpose:** Wraps containerd `leases.Manager` to maintain snapshot↔lease reference indices and trigger snapshot cleanup when last lease reference disappears.
- **Important symbols/configuration:** `sLM.byLease`, `sLM.bySnapshot`, `AddResource`/`DeleteResource` filtering on `resource.Type == "snapshots/default"`, `addRef`/`delRef` internal bookkeeping.
- **Dependencies:** containerd leases API, snapshotter internal `getLayer`, `chainID`, `remove`, and Bolt DB writes.
- **Integration role:** Connects containerd lease GC semantics to this snapshot adapter’s custom removal path (`s.remove`) instead of exposing public `Remove`.
- **Risks:** There are strong signs of map bookkeeping bugs:
  - In `addRef`, snapshot index init writes to `l.byLease[sID]` instead of `l.bySnapshot[sID]` (likely typo).
  - In `delRef`, both cleanup branches are gated by `if !ok` instead of `if ok`, so real entries are not removed and last-reference cleanup may never run.
  - `db.Update` error in `addRef` is ignored.
- **Study notes:** Validate whether these conditions are known upstream issues or local drift; they directly affect leak/GC correctness.

## [sources/virtualization-containers/moby/daemon/internal/builder-next/adapters/snapshot/snapshot.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/internal/builder-next/adapters/snapshot/snapshot.go)
- **Purpose:** Implements BuildKit `snapshot.Snapshotter` on top of Docker graphdriver + layerstore with Bolt metadata for parent/commit/size mappings.
- **Important symbols/configuration:** metadata keys (`keyParent`, `keyCommitted`, `keyIsCommitted`, `keyChainID`, `keySize`), `Opt` (GraphDriver/LayerStore/Root/IdentityMapping), `snapshotter.refs` cache, `layerCreateLocker`, `mountable` ref-counted mount lifecycle.
- **Dependencies:** containerd snapshots/leases/mount APIs, BuildKit snapshot and lease util, Docker graphdriver and layer store, Bolt DB, digest parsing for `sha256:` chain IDs.
- **Integration role:** Central adapter: prepares active graphdriver snapshots, commits metadata aliases, resolves committed layers, serves mounts and usage, and cooperates with lease manager for GC.
- **Risks:** `Walk` is stubbed (`nil`), `Update` is effectively no-op, and `Remove` is intentionally forbidden publicly (all cleanup must flow through internal lease path). `Usage` caches size via `strconv.Itoa(int(diffSize))`, which can truncate on 32-bit builds. `getGraphDriverID` collapses “not found”/“active” to `(key,false)`, which may blur error diagnosis.
- **Study notes:** Review invariants around `Commit`/`getGraphDriverID`/`Stat` transitions, and confirm callers tolerate partial snapshot API implementation (`Walk`, `Update`, public `Remove`).

