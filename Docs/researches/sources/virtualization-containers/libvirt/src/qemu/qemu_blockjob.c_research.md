# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_blockjob.c

Source group: `group-029626-1147e1f05e98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_block.c`

**Purpose**
- Core translation and orchestration layer between libvirt `virStorageSource` models and QEMU block/QMP operations.
- Builds protocol/format JSON for `blockdev-add`, `blockdev-create`, `blockdev-reopen`, snapshot/bitmap transactions, NBD export, and commit/pivot/finalize flows.
- Owns attach/detach lifecycle helpers with rollback for storage nodes, secrets, TLS objects, chardevs, and fd-passing.

**Important symbols/configuration**
- Node-name helpers: `qemuBlockStorageSourceGet*Nodename`, `qemuBlockNodeNameValidate` (32-byte QEMU node-name cap).
- Backend flags: `QEMU_BLOCK_STORAGE_SOURCE_BACKEND_PROPS_{LEGACY,TARGET_ONLY,EFFECTIVE_NODE}`.
- Format/backend builders: `qemuBlockStorageSourceGetBackendProps`, `...GetFormatProps`, per-protocol builders (`RBD`, `NBD`, `ISCSI`, `NFS`, `SSH`, `CURL`, `Gluster`, etc.).
- Attach/rollback structs+flows: `qemuBlockStorageSourceAttachData`, `...AttachPrepareBlockdev`, `...AttachApply`, `...AttachRollback`, chain attach/detach variants.
- Bitmap logic: `qemuBlockGetBitmapMergeActions`, `qemuBlockBitmapChainIsValid`, handlers for blockcopy/commit completion.
- Reopen logic: `qemuBlockReopenReadWrite`, `qemuBlockReopenReadOnly`, `qemuBlockReopenSliceExpand`.
- Creation path: `qemuBlockStorageSourceCreate*` (storage create + format create as block jobs).

**Dependencies**
- Heavy use of `qemu_monitor` APIs (`blockdev-add/del/reopen/create`, transactions, bitmap ops, export ops, job complete/finalize).
- Domain/job/state helpers from `qemu_domain.*`, `qemu_blockjob.*`, security access control, fd-pass/chardev utilities.
- JSON and URI plumbing via `virJSONValue*`, `virURI`, and storage parsing helpers.

**Integration role**
- Central “policy + serialization” layer: converts libvirt disk abstractions into exact QEMU object graphs.
- Bridges runtime actions (hotplug/create/commit/pivot/rollback) with persistent chain semantics and access-control transitions.
- Provides shared primitives used by higher-level blockjob code and hotplug/migration/snapshot workflows.

**Risks**
- Large protocol/format switch trees are easy to regress when adding new storage/file types.
- Many paths intentionally `ignore_value(...)`; subtle serialization/option failures may be harder to surface.
- Rollback is best-effort; partial monitor failures can leave dangling objects.
- Reopen/access toggling is stateful and brittle; mistakes can silently leave wrong read-only/read-write state.
- `qemuBlockReopenSliceExpand` computes `isEffective` in a way that appears inconsistent with surrounding intent (worth targeted review).

**Study notes**
- Read in this order: nodename model -> backend props -> format props -> attach/apply/rollback -> block create -> bitmap merge logic -> commit/pivot/reopen.
- Build a matrix of protocol handlers vs supported options (`target-only`, auth, TLS, cookies, nbdkit proxying) to understand behavior differences.
- Trace one real flow end-to-end (e.g., active commit) including monitor commands and chain mutations.

---

## FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_block.h`

**Purpose**
- Public/internal interface for `qemu_block.c`: declarations for storage node property generation, attach/detach data structures, block chain operations, bitmap/reopen helpers, exports, and commit/pivot/finalize entry points.

**Important symbols/configuration**
- Core structs: `qemuBlockStorageSourceAttachData`, `qemuBlockStorageSourceChainData`, throttle filter attach structs.
- Backend prop flags enum: `qemuBlockStorageSourceBackendPropsFlags`.
- APIs exposing high-value operations: backend/format props, create props, chain attach/detach, bitmap merge actions, reopen helpers, block export, commit/pivot/finalize.
- Autoptr cleanup macros for lifecycle safety.

**Dependencies**
- Includes `qemu_conf.h`, `qemu_domain.h`, `virjson.h`, `viruri.h`.
- Tightly coupled to QEMU monitor-facing callers and blockjob state machinery.

**Integration role**
- Contract boundary for other QEMU driver modules (`hotplug`, `backup`, `migration`, blockjob event handlers) to perform block-node operations consistently.

**Risks**
- Header is broad; changes ripple across many call sites.
- Several APIs accept mutable runtime objects (`virStorageSource*`), so caller assumptions about ownership/state must stay aligned.

**Study notes**
- Use this file as the index of block subsystem capabilities.
- Map each prototype back to `qemu_block.c` implementation to understand expected preconditions (monitor context, async job, chain validity).

---

## FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_blockjob.c`

**Purpose**
- Runtime block job state machine: create/register/unregister jobs, reconcile monitor-reported job state, process completion transitions, emit events, and perform post-job chain/bitmap/security cleanup.

**Important symbols/configuration**
- Enum string tables: `VIR_ENUM_IMPL(qemuBlockjobState)` and `VIR_ENUM_IMPL(qemuBlockjob)`.
- Job object lifecycle: `qemuBlockJobDataNew`, `qemuBlockJobRegister`, `qemuBlockJobStartupFinalize`, `qemuBlockJobRefreshJobs`.
- Event processing pipeline: `qemuBlockJobUpdate` -> `qemuBlockJobEventProcess` -> concluded transition handlers.
- Completion handlers by type: pull, commit, active-commit, copy pivot/abort, create, backup.
- Sync behavior: `qemuBlockJobSyncBegin/End` gates asynchronous event handling during blocking API calls.

**Dependencies**
- Consumes storage/block primitives from `qemu_block.c` (chain detach, bitmap merge helpers, reopen helpers).
- Uses monitor job APIs, VM status persistence (`qemuDomainSaveStatus/Config`), event subsystem, security metadata movers, hotplug/backup integration.

**Integration role**
- “Control plane” over block operations: keeps libvirt’s internal model consistent with QEMU job lifecycle and domain XML/runtime state.
- Orchestrates side effects after monitor reports completion (chain rewiring, metadata moves, bitmap handling, cleanup of temporary nodes/bitmaps).

**Risks**
- Many transitions depend on subtle state combinations (`state`, `newstate`, `processPending`, `synchronous`, `jobflagsmissing`).
- Reconnect/refresh path may drop unknown jobs; robust but can hide root causes.
- Cleanup paths are best-effort and often continue after monitor errors; can leave partially updated runtime graph.
- Persistent config rewrite logic requires source-chain identity checks; mismatches intentionally degrade to conservative behavior.

**Study notes**
- Follow one job type deeply (copy or commit) through: creation -> started -> READY/PENDING -> concluded transition -> unregister.
- Compare live-chain mutation and config-chain mutation logic to understand divergence safeguards.
- Track where bitmap operations are injected; they are decoupled from base data movement and can fail independently.

---

## FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_blockjob.h`

**Purpose**
- Type/ABI contract for blockjob subsystem: enums aligned with public libvirt job enums, job payload structs, and APIs for job lifecycle and monitor-status conversion.

**Important symbols/configuration**
- `qemuBlockjobState` and `qemuBlockJobType` with `G_STATIC_ASSERT` alignment to public `virDomainBlockJob*` values.
- `qemuBlockJobData` object layout:
  - identity (`name`), target references (`disk`, `chain`, `mirrorChain`),
  - per-job union payload (`pull/commit/create/copy/backup`),
  - state fields (`state`, `newstate`, `errmsg`, `synchronous`, `processPending`, `invalidData`, `reconnected`).
- Constructors for each job flavor (`...NewPull`, `...NewCommit`, `...NewCreate`, etc.).
- Runtime APIs: register/update/refresh/sync boundaries/status conversion.

**Dependencies**
- Depends on core QEMU driver/domain types from `qemu_conf.h` and shared `internal.h`.
- Consumed by block operation modules and event handlers.

**Integration role**
- Provides canonical in-memory model for block jobs across start, monitoring, event handling, and persistence.

**Risks**
- Enum-value alignment is critical for API/event correctness; accidental reorder breaks compatibility.
- `qemuBlockJobData` carries many cross-module pointers; lifetime bugs here can corrupt both runtime and persisted state.

**Study notes**
- Treat this header as the schema for blockjob state persistence/replay logic.
- Cross-check each flag/field with where it is written and read in `qemu_blockjob.c` to understand failure and reconnect behavior.

