# Research: sources/virtualization-containers/libvirt/tests/qemublocktestdata/backupmerge/snapshots-intermediate-out.json

Source group: `group-029742-f13fda925aa3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/backupmerge/basic-deep-out.json`
- **Purpose**: Expected QMP action list for a “basic/deep” backup-bitmap merge scenario in libvirt block-layer tests.
- **Important symbols/config**:
  - `block-dirty-bitmap-add` creates `target-bitmap-name` on `target_node`.
  - `persistent: false`, `disabled: true`, `granularity: 65536` define temporary, initially inactive bitmap behavior.
  - `block-dirty-bitmap-merge` merges from source bitmap `{ node: "libvirt-1-format", name: "a" }`.
- **Dependencies**: QEMU QMP bitmap commands and prior test graph node naming (`target_node`, `libvirt-1-format`).
- **Integration role**: Golden output used to verify libvirt emits correct merge plan for “deep” chain selection.
- **Risks**: Hard-coded node/bitmap names make tests brittle if naming conventions change.
- **Study notes**: “deep” here maps to bitmap name `a` from one format node, indicating oldest/full-chain-style source selection.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/backupmerge/basic-flat-out.json`
- **Purpose**: Expected output for “basic/flat” merge mode.
- **Important symbols/config**:
  - Same add step (`target-bitmap-name`, disabled temp bitmap, 64 KiB granularity).
  - Merge source is `{ node: "libvirt-1-format", name: "current" }`.
- **Dependencies**: Same QMP command set; relies on bitmap `current` existing on the selected node.
- **Integration role**: Confirms flat mode chooses only the current bitmap rather than deep/intermediate markers.
- **Risks**: Semantic coupling to bitmap naming (`current`) across test fixtures.
- **Study notes**: Contrasts with deep/intermediate by changing only source bitmap name, not command structure.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/backupmerge/basic-intermediate-out.json`
- **Purpose**: Expected output for “basic/intermediate” merge mode.
- **Important symbols/config**:
  - Standard add step unchanged.
  - Merge source is `{ node: "libvirt-1-format", name: "d" }`.
- **Dependencies**: Requires intermediate bitmap label `d` to be prepared in input test state.
- **Integration role**: Verifies mode-specific source bitmap selection logic for intermediate backups.
- **Risks**: If backup naming schema changes (`d` removed/renamed), expected output becomes stale.
- **Study notes**: Same two-command workflow; only `bitmaps[]` payload varies by strategy.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/backupmerge/empty-out.json`
- **Purpose**: Expected no-op output case.
- **Important symbols/config**: Empty JSON array `[]` (no QMP actions).
- **Dependencies**: Test harness must accept empty command plans as valid.
- **Integration role**: Guards behavior where merge is unnecessary/unresolvable and should emit nothing.
- **Risks**: Easy to regress by emitting redundant add/merge operations.
- **Study notes**: Useful baseline for validating conditional command generation paths.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/backupmerge/snapshots-deep-out.json`
- **Purpose**: Expected output for snapshot chain + deep merge mode.
- **Important symbols/config**:
  - Standard target bitmap add step.
  - Merge aggregates five sources: `libvirt-1-format` … `libvirt-5-format`, all bitmap name `a`.
- **Dependencies**: Multi-node snapshot chain must be modeled and each node must expose bitmap `a`.
- **Integration role**: Validates deep merge across full snapshot stack, not just a single node.
- **Risks**: Ordering sensitivity in `bitmaps[]`; chain length assumptions can break fixture validity.
- **Study notes**: Demonstrates cross-node merge fan-in behavior in deep mode.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/backupmerge/snapshots-flat-out.json`
- **Purpose**: Expected output for snapshot chain + flat mode.
- **Important symbols/config**:
  - Standard add command.
  - Single merge source `{ node: "libvirt-1-format", name: "current" }`.
- **Dependencies**: Snapshot setup still exists, but flat policy selects only one current bitmap.
- **Integration role**: Confirms flat mode does not traverse all snapshots even when chain is present.
- **Risks**: Node selection policy ambiguity (`libvirt-1-format` assumed authoritative).
- **Study notes**: Key comparison point against `snapshots-deep-out.json` (single-source vs multi-source merge).

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/backupmerge/snapshots-intermediate-out.json`
- **Purpose**: Expected output for snapshot chain + intermediate mode.
- **Important symbols/config**:
  - Standard add step.
  - Merge sources are two nodes: `libvirt-1-format` and `libvirt-2-format`, bitmap name `d`.
- **Dependencies**: Intermediate bitmap `d` must exist on the selected subset of snapshot nodes.
- **Integration role**: Verifies partial-chain merge behavior (broader than flat, narrower than deep).
- **Risks**: Off-by-one chain slicing bugs could alter node count/order.
- **Study notes**: Encodes the “middle” policy clearly: subset merge depth expressed via `bitmaps[]` cardinality.

