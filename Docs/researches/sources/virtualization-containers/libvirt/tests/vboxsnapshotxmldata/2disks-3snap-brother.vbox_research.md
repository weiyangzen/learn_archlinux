# Research: sources/virtualization-containers/libvirt/tests/vboxsnapshotxmldata/2disks-3snap-brother.vbox

Source group: `group-029836-21f93d23816f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/vboxsnapshotxmldata/2disks-1snap.vbox`
- **Purpose**: Test fixture for libvirt VirtualBox snapshot XML parsing with 2 disks and exactly 1 snapshot.
- **Important symbols/configuration**: `Machine@currentSnapshot={364c...}`, two base disk UUIDs (`{1051...}`, `{f113...}`), one `<Snapshot>` node, and per-context `<StorageControllers>` mappings that switch active image UUIDs between machine state and snapshot state.
- **Dependencies**: VirtualBox settings schema (`xmlns="http://www.innotek.de/VirtualBox-settings"`), UUID-based `<MediaRegistry>/<HardDisks>` graph, and controller attachments via `<AttachedDevice><Image uuid=...>`.
- **Integration role**: Validates that libvirt test logic can resolve one-level snapshot metadata and select correct disk image UUIDs for current state vs snapshot state.
- **Risks**: Hardcoded absolute paths and legacy schema/version (`1.12-linux`) can make fixture brittle if parser assumptions change; repeated hardware blocks may hide subtle diff errors.
- **Study notes**: In this file, top-level active IDE images point to `fakedisk-*` children, while snapshot IDE images point back to base disk UUIDs; this reversal is important for chain interpretation tests.

## `sources/virtualization-containers/libvirt/tests/vboxsnapshotxmldata/2disks-2snap.vbox`
- **Purpose**: Fixture for nested snapshot depth of 2 (root snapshot + child snapshot), still with 2 virtual disks.
- **Important symbols/configuration**: `currentSnapshot={94af...}` (child), nested `<Snapshots><Snapshot .../></Snapshots>` under snapshot `{364c...}`, and two independent disk chains each adding one intermediate snapshot VDI layer.
- **Dependencies**: Correct linkage between `MediaRegistry` hard-disk tree and `StorageControllers` image UUID references at each snapshot level.
- **Integration role**: Exercises parser traversal of multi-level snapshot trees and active-state selection at non-root snapshot depth.
- **Risks**: UUID reuse across contexts can cause mistaken “current leaf” resolution if traversal is order-sensitive instead of parent/child aware.
- **Study notes**: Snapshot `{364c...}` maps IDE to base UUIDs; child snapshot `{94af...}` maps IDE to intermediate UUIDs (`{de55...}`, `{7263...}`), matching one-step differencing per disk.

## `sources/virtualization-containers/libvirt/tests/vboxsnapshotxmldata/2disks-3snap-brother.vbox`
- **Purpose**: Fixture for a branching snapshot topology (“brother” siblings) with 3 snapshot levels and two disks.
- **Important symbols/configuration**: `currentSnapshot={5d8b...}`; sibling snapshots `{574d...}` and `{5d8b...}` under parent `{94af...}`; each disk chain includes branch-specific sibling children plus deeper descendants.
- **Dependencies**: Parser must support non-linear snapshot trees (siblings) and map each snapshot’s `StorageControllers` to the correct branch-specific disk UUIDs.
- **Integration role**: Critical for verifying libvirt logic handles snapshot branching, not only linear ancestry.
- **Risks**: Branch ambiguity if code assumes “latest child” equals active path; this file intentionally stresses branch disambiguation by UUID ancestry.
- **Study notes**: Compared to linear fixtures, this one has multiple children under the same `<Snapshots>` node and differing active leaf mappings (`{f791...}/{7103...}` at machine level). Also includes `RemoteDisplay authTimeout="5000"` (minor config variation).

## `sources/virtualization-containers/libvirt/tests/vboxsnapshotxmldata/2disks-3snap.vbox`
- **Purpose**: Fixture for linear 3-snapshot depth (no sibling branch) with two-disk differencing chains.
- **Important symbols/configuration**: `currentSnapshot={574d...}`; nested snapshot path `{364c...} -> {94af...} -> {574d...}`; media registry chains place additional children under each disk to represent cumulative snapshot deltas.
- **Dependencies**: Consistent UUID wiring between nested `<HardDisk>` elements and per-snapshot controller image UUIDs.
- **Integration role**: Baseline deep-linear snapshot test, complementary to the sibling/branching case above.
- **Risks**: Easy to misread because `<HardDisk>` child order in media registry is not strictly “active-first”; parsers must follow UUID references, not XML position.
- **Study notes**: Machine-level IDE images point to leaf UUIDs (`{64c3...}`, `{ec8c...}`), while older snapshot blocks point to earlier chain nodes, validating historical-state reconstruction.

## `sources/virtualization-containers/libvirt/tests/vboxsnapshotxmldata/2disks-nosnap.vbox`
- **Purpose**: Control fixture with 2 disks and no snapshot metadata.
- **Important symbols/configuration**: No `Machine@currentSnapshot`; no `<Snapshot>` nodes; `MediaRegistry` only has two base `type="Normal"` disks; IDE controller attaches directly to those base UUIDs.
- **Dependencies**: Same VirtualBox schema and controller model, but without snapshot graph traversal.
- **Integration role**: Provides baseline expected behavior for non-snapshot VMs and guards against snapshot-only parsing assumptions.
- **Risks**: If code unconditionally expects snapshot nodes/attributes, this file should trigger that bug.
- **Study notes**: Useful as the first parser sanity case before 1/2/3-snapshot fixtures; hardware/network blocks are largely constant across all files, so snapshot-related differences are isolated.

