# Research: sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/migration-out-nbd-bitmaps-out.xml

Source group: `group-029793-329d03aafb7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/backup-pull-in.xml`
- **Purpose**: Input fixture for qemu status XML conversion covering a running VM with an active **pull-mode incremental backup** plus active backup blockjob metadata.
- **Important symbols/config**:  
  `backups/domainbackup mode='pull'`, `<incremental>12345</incremental>`, TCP+TLS backup server (`localhost:10809`), per-disk scratch image with private nodenames, TLS-related private objects (`secret`, `TLSx509`), and a `blockjob type='backup'` linked to bitmap `bitmapname`.
- **Dependencies**: Relies on blockdev-era metadata (`index`, `nodenames`, QOM names), `incremental-backup` and `nbd-server` capabilities, and qemu/libvirt backup object modeling.
- **Integration role**: Validates parser/formatter retention of backup job state and privateData wiring between `<blockjobs>` and `<backups>`.
- **Risks**: Alias reuse (`virtio-disk3` appears twice) and dense privateData can hide serializer regressions; path placeholders (`/path/to/file`) mean logic is structural, not runtime-realistic.
- **Study notes**: Compare with `backup-pull-out.xml` to detect canonicalization changes (this pair appears structurally unchanged).

## `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/backup-pull-out.xml`
- **Purpose**: Expected output fixture for `backup-pull-in.xml` conversion.
- **Important symbols/config**: Same backup constructs: `domainbackup mode='pull'`, incremental marker, TLS server info, disk scratch/private nodenames, blockjob backup entry.
- **Dependencies**: Same capability assumptions as input (`incremental-backup`, block job support, TLS creds objects).
- **Integration role**: Round-trip stability target; ensures no data loss/rewrite for backup pull metadata.
- **Risks**: If converter normalizes fields unexpectedly, backup restart/resume metadata could drift.
- **Study notes**: Treat this pair as a no-op roundtrip baseline for pull backup status XML.

---

## `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/blockjob-blockdev-in.xml`
- **Purpose**: Input fixture stressing many **blockjob types** under blockdev node naming.
- **Important symbols/config**: Mixed jobs: `commit`, `active-commit`, `copy`, `pull`, `create`, `broken`; fields like `base/top/topparent`, `deleteCommittedImages`, `shallownew='yes'`, `mirror='yes'`, per-job `chains`, and secret objects in create sources.
- **Dependencies**: Requires blockdev graph semantics (`index`, `nodenames`), blockjob async state handling, and support for network source protocols (RBD).
- **Integration role**: Regression guard for status import/export of heterogeneous concurrent block jobs, including “orphan” chain-only jobs.
- **Risks**: Complex nested chains and optional fields can break backward compatibility or silently drop job attributes.
- **Study notes**: Good reference for mapping legacy mirror info in `<domain><disk><mirror>` to richer `<blockjobs>` entries.

## `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/blockjob-blockdev-out.xml`
- **Purpose**: Output fixture for blockjob blockdev conversion.
- **Important symbols/config**: Mirrors input’s multi-job matrix and chain metadata.
- **Dependencies**: Same as input; especially parser fidelity for nested `privateData` and secret aliases.
- **Integration role**: Confirms idempotence of serialization for advanced blockjob structures.
- **Risks**: “Broken” synthetic job (`type='broken'`) indicates test includes robustness paths; production code must not assume known enum-only types.
- **Study notes**: Use this pair to verify no unintended normalization of blockjob ordering or chain layout.

---

## `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/blockjob-mirror-in.xml`
- **Purpose**: Input fixture focused on per-disk `<mirror>` state embedded in domain disks.
- **Important symbols/config**: `mirror job='copy'` with `ready='yes'` and `ready='abort'`, both block/file targets, optional backing chain inside mirror, minimal qemuCaps set.
- **Dependencies**: Requires mirror job state parsing independent of explicit `<blockjobs>` entries (`blockjobs active='yes'` but empty list).
- **Integration role**: Tests old/compact mirror-state representation compatibility.
- **Risks**: Ready-state semantics (`yes` vs `abort`) are easy to mis-handle in status transitions.
- **Study notes**: Useful contrast with `blockjob-blockdev-*` where jobs are explicitly enumerated.

## `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/blockjob-mirror-out.xml`
- **Purpose**: Output fixture for mirror-state conversion.
- **Important symbols/config**: Retains mirror nodes and readiness markers; no explicit blockjob expansion.
- **Dependencies**: Same mirror parsing/printing path.
- **Integration role**: Roundtrip guard for mirror metadata preservation.
- **Risks**: Silent coercion of mirror type/format fields would alter block-copy behavior on resume.
- **Study notes**: Pair appears structurally stable; use as serialization invariance check.

---

## `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/memory-backing-dir-in.xml`
- **Purpose**: Input fixture validating explicit persisted `<memoryBackingDir>` handling.
- **Important symbols/config**: `memoryBackingDir path='/some/random/path/1-QEMUGuest1'`, no blockjobs, compact domain definition.
- **Dependencies**: Depends on libvirt runtime state model that stores RAM backing location separately from domain XML `<memoryBacking>`.
- **Integration role**: Ensures status XML retains externally-managed RAM backing path.
- **Risks**: Losing this path can break resume/restart workflows using file-backed or shared memory.
- **Study notes**: Minimal fixture isolates memory-backing-dir behavior from unrelated block/migration complexity.

## `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/memory-backing-dir-out.xml`
- **Purpose**: Expected output for memory backing dir roundtrip.
- **Important symbols/config**: Same explicit `memoryBackingDir` path is preserved.
- **Dependencies**: Same state serialization path.
- **Integration role**: Confirms no normalization/removal of runtime memory backing directory metadata.
- **Risks**: Any default-path rewrite would be a regression.
- **Study notes**: Baseline no-op transformation fixture.

---

## `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/migration-in-params-in.xml`
- **Purpose**: Input fixture for **incoming migration** state including detailed migration parameters.
- **Important symbols/config**: `<job async='migration in' phase='prepare' flags='0x900' asyncStarted='0'>` with `migParams` (compression, CPU throttling, bandwidth, downtime, block-incremental), paused VM state `reason='migration'`.
- **Dependencies**: Requires migration-param feature support, capability-gated qemu flags, and status job parameter mapping.
- **Integration role**: Verifies persistence of migration control-plane parameters during incoming migration setup.
- **Risks**: Mis-typed param values (string/int/bool-like `no`) can break migration resume semantics.
- **Study notes**: Dense `qemuCaps` list acts as capability context for whether parameters are legal.

## `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/migration-in-params-out.xml`
- **Purpose**: Output fixture for incoming migration params conversion.
- **Important symbols/config**: Keeps same `job` and `migParams` payload.
- **Dependencies**: Same migration param schema compatibility.
- **Integration role**: Idempotence check for incoming migration metadata.
- **Risks**: Dropping empty-string params (`tls-creds`, `tls-hostname`) would change behavior.
- **Study notes**: Treat as canonical representation for migration-in param serialization.

---

## `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/migration-out-nbd-bitmaps-in.xml`
- **Purpose**: Input fixture for **outgoing migration over NBD** with temporary dirty bitmaps.
- **Important symbols/config**: `job async='migration out' phase='perform3' flags='0x42'`, per-disk migration source (`protocol='nbd'`), `<tempBlockDirtyBitmaps>` list, and extended `migParams` incl. `xbzrle-cache-size`, `multifd-channels`.
- **Dependencies**: Needs `nbd-server`, `nbd-bitmap`, `incremental-backup`, migration-param capability support, and blockjob state linkage (`drive-virtio-disk0`).
- **Integration role**: Exercises interaction of block-copy/mirror state with migration bitmap bookkeeping.
- **Risks**: Bitmap/nodename mismatch can corrupt incremental migration chains; dual CPU sections (`check='partial'` vs `full` in domain) are subtle.
- **Study notes**: Strong reference for how libvirt encodes temporary migration bitmaps in status XML.

## `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/migration-out-nbd-bitmaps-out.xml`
- **Purpose**: Output fixture for NBD+bitmaps migration state.
- **Important symbols/config**: Preserves migrationSource details, temp bitmap list, and enriched migration params.
- **Dependencies**: Same bitmap/migration feature set.
- **Integration role**: Ensures serializer does not reorder/lose bitmap entries or per-disk migration annotations.
- **Risks**: Ordering-sensitive consumers may break if bitmap order changes.
- **Study notes**: Pair appears semantically stable; use for regression tests around block-bitmap mapping support.

---

## `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/migration-out-nbd-in.xml`
- **Purpose**: Input fixture for outgoing migration status with basic per-disk migrating flags (no explicit migrationSource block for disks).
- **Important symbols/config**: `job async='migration out' phase='perform3'` with only `<disk dev='vdb' migrating='yes'/>`; no `memoryBackingDir`/`nodename` block in status section.
- **Dependencies**: Migration-out job parsing, qemu capability context, and runtime defaults for omitted fields.
- **Integration role**: Tests normalization from sparse migration status into canonical status XML.
- **Risks**: Missing explicit migration source may force inference from domain disk definitions; potential ambiguity.
- **Study notes**: Compare out-file for added canonical fields (`flags`, `asyncStarted`, `memoryBackingDir`, `nodename`, `fdset`, `audio`).

## `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/migration-out-nbd-out.xml`
- **Purpose**: Canonicalized output for migration-out NBD sparse input.
- **Important symbols/config**: Job gains `flags='0x0' asyncStarted='0'`; status gains `memoryBackingDir`, `nodename`, `fdset`; domain gains explicit `<audio id='1' type='spice'/>`.
- **Dependencies**: Depends on converter defaults/normalization logic, not just raw passthrough.
- **Integration role**: Verifies deterministic emission of omitted runtime defaults.
- **Risks**: Canonicalization may hide source incompleteness if downstream expects strict input fidelity.
- **Study notes**: Key fixture for understanding “fill defaults on output” behavior.

---

## `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/migration-out-nbd-tls-in.xml`
- **Purpose**: Input fixture for migration-out NBD with TLS capability context and explicit per-disk migrationSource (mixed compact and nested forms).
- **Important symbols/config**: Two migrating disks (`vdb`, `vdc`), one migrationSource expressed with nested `<source>`, another with attributes on `<migrationSource>`; includes `nbd-tls` and `tls-creds-x509` caps.
- **Dependencies**: NBD migration plumbing, TLS-capable feature set, and parser support for alternate XML shapes.
- **Integration role**: Tests schema normalization for migrationSource representation variants.
- **Risks**: Mixed syntax forms can produce non-idempotent output if not normalized consistently.
- **Study notes**: Important edge case: same semantics encoded in two different structural forms.

## `sources/virtualization-containers/libvirt/tests/qemustatusxml2xmldata/migration-out-nbd-tls-out.xml`
- **Purpose**: Output fixture for TLS/NBD migration normalization.
- **Important symbols/config**: Both migrating disks use canonical nested `<source protocol='nbd' ...>` form; job adds `flags='0x0' asyncStarted='0'`; status adds `memoryBackingDir`, `nodename`, `fdset`; domain includes explicit `<audio .../>`.
- **Dependencies**: Canonical serializer path for migrationSource and status defaults.
- **Integration role**: Confirms consistent canonical output regardless of input migrationSource shape.
- **Risks**: If tooling diff-checks raw XML, expected normalization changes must be accounted for.
- **Study notes**: Best example in this group of structural normalization rather than pure roundtrip preservation.

