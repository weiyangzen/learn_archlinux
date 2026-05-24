# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/combinators.go

Source group: `group-033828-ca8f0ae9e95d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/apply.go`
- **Purpose:** Replays a single `events.Event` from one store into another via one transactional `Update`.
- **Important symbols/config:** `Apply(store *MemoryStore, item events.Event)`, event type-switch over task/service/network/node create-update-delete plus `state.EventCommit`.
- **Dependencies:** `github.com/docker/go-events`, swarmkit `api`, swarmkit `state`.
- **Integration role:** Core primitive for “forked store” replication paths (snapshot + event stream catch-up).
- **Risks:** Hardcoded event coverage; unsupported event types fail with `"unrecognized event type"` and can break replay pipelines.
- **Study notes:** Compare coverage here vs all emitted event types in other tables (extensions/resources/volumes/etc.) to ensure replay completeness.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/by.go`
- **Purpose:** Defines the query selector type system (`By`) used by all `Find*` methods.
- **Important symbols/config:** `By` interface with private `isBy()` gate; constructors like `ByName`, `ByIDPrefix`, `ByServiceID`, `ByCustom`, `ByDriver`, etc.; `All` sentinel.
- **Dependencies:** swarmkit `api` enums (`TaskState`, `NodeRole`, `NodeSpec_Membership`).
- **Integration role:** Shared contract between callers and `readTx.findIterators` dispatch in `memory.go`.
- **Risks:** Adding a new `By` type requires synchronized support in `findIterators` and per-table `checkType`; mismatch yields `ErrInvalidFindBy`.
- **Study notes:** Track which `By` variants are globally defined but only valid for some tables.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/clusters.go`
- **Purpose:** Registers cluster table schema and CRUD/find/snapshot behavior.
- **Important symbols/config:** `tableCluster`, `DefaultClusterName`, indexes (`id`, `name`, `custom`), `Create/Update/Delete/Get/FindClusters`.
- **Dependencies:** `hashicorp/go-memdb`, swarmkit `api`.
- **Integration role:** Plug-in via `register(ObjectStoreConfig{...})`; participates in `Save`, `Restore`, and Raft `ApplyStoreAction`.
- **Risks:** Name uniqueness enforced case-insensitively; update path can reject renames if another cluster matches lowered name.
- **Study notes:** Pattern is canonical for many object files; useful baseline for reading others.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/combinators.go`
- **Purpose:** Adds query composition with OR semantics.
- **Important symbols/config:** `orCombinator{bys []By}`, `Or(bys ...By) By`.
- **Dependencies:** Internal `By` machinery only.
- **Integration role:** Consumed in `memory.go` `findIterators` recursion; merges multiple index iterators then dedups IDs.
- **Risks:** OR of expensive selectors may fan out iterator work; dedup done in-memory.
- **Study notes:** No AND/NOT combinators here; filtering complexity is intentionally limited.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/configs.go`
- **Purpose:** Table module for swarm `Config` objects.
- **Important symbols/config:** `tableConfig`; indexes `id/name/custom`; CRUD + `FindConfigs`; name conflict checks on create/update.
- **Dependencies:** `memdb`, swarmkit `api`, `strings` lowercase normalization.
- **Integration role:** Registered object storer used by snapshot/restore and store-action apply.
- **Risks:** Same case-insensitive naming constraints as services/secrets/networks; depends on callers handling `ErrNameConflict`.
- **Study notes:** `FindConfigs` allows only name/id/custom selectors (no “all” in checkType, but `All` bypasses via generic handling in `memory.go`).

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/doc.go`
- **Purpose:** Package-level contract docs for transactional semantics and watch/fork workflow.
- **Important symbols/config:** Describes `MemoryStore`, `View`, `Update`, watch queue, `ViewAndWatch`.
- **Dependencies:** Documentation references package APIs only.
- **Integration role:** Explains intended concurrency model (consistent tx views + pub/sub change stream).
- **Risks:** Example snippet appears older style (`tx.Nodes().Update`) vs current helper-function style in files.
- **Study notes:** Use as intent source when behavior feels ambiguous in implementation.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/extensions.go`
- **Purpose:** Supports dynamic extension types (`api.Extension`) that define custom resource kinds.
- **Important symbols/config:** `tableExtension`; wrapper `extensionEntry`; immutable update (`UpdateExtension` always errors); delete guard blocks removal if resources of that kind exist.
- **Dependencies:** `memdb`, swarmkit `api`, package `schema.Tables`, `FindResources`.
- **Integration role:** Bridges extension lifecycle with generic resource subsystem and event conversion (custom `EventUpdate` unwrap).
- **Risks:** Extension name conflict also checks built-in table names; immutability means migration/change requires delete+recreate, which may be blocked by existing resources.
- **Study notes:** Wrapper-entry/indexer adapters are key pattern where stored type differs from API pointer.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/memory.go`
- **Purpose:** Core in-memory transactional database, event publication, Raft proposal integration, batching, snapshot/restore, and watch APIs.
- **Important symbols/config:**  
  - Constants: index names, `MaxChangesPerTransaction`, `MaxTransactionBytes`, `WedgeTimeout`.  
  - Errors: `ErrExist`, `ErrNotExist`, `ErrNameConflict`, `ErrInvalidFindBy`, `ErrSequenceConflict`.  
  - Types: `MemoryStore`, `ReadTx`, `Tx`, internal `tx`, `Batch`, `timedMutex`.  
  - Key funcs: `Update`, `Batch`, `ApplyStoreActions`, `Save`, `Restore`, `ViewAndWatch`, `WatchFrom`, `findIterators`, `touchMeta`, `Wedged`.
- **Dependencies:** `go-memdb`, swarmkit `api/state/watch`, Docker metrics/events, protobuf timestamps, proposer interface for versioned replication.
- **Integration role:** Central execution engine all per-object modules register into (`objectStorers`, `schema`, `applyStoreAction` fanout).
- **Risks:**  
  - Lock contention/deadlock sensitivity around `updateLock` (mitigated by `timedMutex`, `Wedged`, metrics).  
  - Batch semantics are partial-commit on error by design.  
  - Replay/version behavior depends on proposer history retention (`ChangesBetween` can fail after compaction).  
  - Type-switch-driven query dispatch is brittle to unsynchronized `By` additions.
- **Study notes:** This file defines package behavior; read first when debugging consistency, watch races, or sequence conflicts.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/networks.go`
- **Purpose:** Network object table CRUD/find/snapshot/apply wiring.
- **Important symbols/config:** `tableNetwork`; indexes `id/name/custom`; `FindNetworks` supports name/id/custom and explicitly `byAll`.
- **Dependencies:** `memdb`, swarmkit `api`, `strings`.
- **Integration role:** Standard registered object module consumed by `MemoryStore` generic transaction paths.
- **Risks:** Name collisions case-insensitive; no referential checks before delete in this layer.
- **Study notes:** Compare with service/task indexers that reference network IDs for dependency queries.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/nodes.go`
- **Purpose:** Node table + node-specific secondary indexes (hostname/role/membership).
- **Important symbols/config:** `tableNode`; custom indexers `nodeIndexerByHostname`, `nodeIndexerByRole`, `nodeIndexerByMembership`; `FindNodes` accepts role/membership selectors.
- **Dependencies:** `memdb`, swarmkit `api`, `strconv`, `strings`.
- **Integration role:** Enables scheduler/control-plane queries by role and membership in O(index lookup) style.
- **Risks:** Hostname index uses `indexName` alias (TODO notes planned rename), and `Description` missing means hostname index absent.
- **Study notes:** Indexers use null-terminated string keys; keep this consistent with `fromArgs/prefixFromArgs`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/object.go`
- **Purpose:** Defines object-store plugin contract and generic table restore algorithm.
- **Important symbols/config:** `ObjectStoreConfig{Table, Save, Restore, ApplyStoreAction}`; `RestoreTable`.
- **Dependencies:** `memdb`, swarmkit `api`.
- **Integration role:** Backbone for modular registration: each object file contributes one `ObjectStoreConfig`.
- **Risks:** In `RestoreTable`, if `tx.find` errors it returns `nil` (likely bug/oversight; should propagate error).
- **Study notes:** Restore is reconcile-style: upsert new snapshot objects then delete missing old ones.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/resources.go`
- **Purpose:** Table for extensible `api.Resource` objects keyed by extension-defined kind.
- **Important symbols/config:** `tableResource`; `ErrNoKind`; wrapper `resourceEntry`; `confirmExtension`; `resourceIndexerByKind`.
- **Dependencies:** `memdb`, swarmkit `api`, `pkg/errors`, `FindExtensions`.
- **Integration role:** Couples runtime resources to declared extensions; guards schema integrity at write time.
- **Risks:** Name uniqueness is global across all kinds (explicit TODO says ideally namespaced by kind); extension missing blocks create/update.
- **Study notes:** Like extensions, uses wrapper object to customize copy/update-event behavior and index adapters.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/secrets.go`
- **Purpose:** Secret object storage module.
- **Important symbols/config:** `tableSecret`; indexes `id/name/custom`; `Create/Update/Delete/Get/FindSecrets`.
- **Dependencies:** `memdb`, swarmkit `api`, `strings`.
- **Integration role:** Standard registered module; referenced indirectly by task/service secret-reference indexes.
- **Risks:** No in-store reference-protection on delete; higher layers must prevent removing in-use secrets.
- **Study notes:** Query support mirrors configs closely.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/services.go`
- **Purpose:** Service table plus indexes for runtime and referenced networks/secrets/configs.
- **Important symbols/config:** `tableService`; indexers `serviceIndexerByRuntime|Network|Secret|Config`; CRUD/find functions.
- **Dependencies:** `memdb`, swarmkit `api`, `api/naming`, `strings`.
- **Integration role:** Enables fast reverse-lookups (e.g., “which services reference config X”).
- **Risks:** `serviceIndexerByConfig` panics on unexpected type (defensive but fatal if misused internally); network indexing fallback (`Spec.Task.Networks` then `Spec.Networks`) is subtle.
- **Study notes:** Runtime index extraction can silently skip services when runtime derivation fails (`naming.Runtime` error -> no index entry).

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/tasks.go`
- **Purpose:** Task table with richest index set for scheduling/state queries.
- **Important symbols/config:** `tableTask`; indexes for runtime/service/node/slot/desired-state/current-state/network/secret/config/volume; many indexer structs.
- **Dependencies:** `memdb`, swarmkit `api`, `api/naming`, `strconv`, `strings`.
- **Integration role:** Primary execution-state dataset; supports targeted reconciliation and orchestration scans.
- **Risks:** Some indexers panic on wrong type (`taskIndexerByConfig`, `taskIndexerByVolumeAttachment`); no uniqueness checks besides ID.
- **Study notes:** `BySlot` key format must match indexer exactly (`serviceID+"\x00"+slot+"\x00"` behavior split between query/object encoding).

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/state/store/volumes.go`
- **Purpose:** Volume table with grouping and driver-based query indexes.
- **Important symbols/config:** `tableVolume`; indexes `id/name/custom/volumegroup/driver`; CRUD/find + `volumeIndexerByGroup|Driver`.
- **Dependencies:** `memdb`, swarmkit `api`, `strings`.
- **Integration role:** Supports orchestration operations that filter by volume group or driver backend.
- **Risks:** `Spec.Driver == nil` causes index omission (comment says should be prevented earlier); deletion has no usage guard here.
- **Study notes:** Pair with task `indexVolumeAttachment` to trace scheduling assignments to volumes.

