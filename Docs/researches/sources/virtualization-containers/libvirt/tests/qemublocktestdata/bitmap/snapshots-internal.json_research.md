# Research: sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmap/snapshots-internal.json

Source group: `group-029743-3c4a8449e879`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmap/basic.json`
- Purpose: Baseline fixture for a qcow2 node with multiple active persistent dirty bitmaps plus its raw storage node.
- Important symbols/configuration: `node-name` split (`libvirt-1-format`/`libvirt-1-storage`), `dirty-bitmaps` entries (`current`, `d`, `c`, `b`, `a`), `granularity=65536`, `recording=true`, `persistent=true`, `busy=false`, `count=0`.
- Dependencies: QEMU block stats/metadata JSON shape (`query-block`-style fields), qcow2 metadata (`format-specific.data`).
- Integration role: Input fixture that should produce bitmap lines only for the format layer, none for file storage layer.
- Risks: Ordering-sensitive expectations (bitmap order is significant in golden outputs); test can fail on formatter changes, not only logic changes.
- Study notes: Good reference for mapping JSON fields to text (`recording->record`, `persistent->persist`, `count->dirty`).

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmap/basic.out`
- Purpose: Golden expected render for `basic.json`.
- Important symbols/configuration: Per-bitmap line format includes `record`, `busy`, `persist`, `inconsist`, `gran`, `dirty`.
- Dependencies: Consumer formatter that converts parsed block JSON to deterministic text.
- Integration role: Regression oracle for bitmap reporting and omission on storage node.
- Risks: Whitespace/indentation and line order are strict; brittle to cosmetic formatter updates.
- Study notes: Confirms five bitmaps appear under `libvirt-1-format`; `libvirt-1-storage` intentionally empty.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmap/empty.json`
- Purpose: Fixture for “no dirty bitmap” case on qcow2+file node pair.
- Important symbols/configuration: Same structural fields as `basic.json` but no `dirty-bitmaps` array.
- Dependencies: Same block JSON parser path as bitmap-positive cases.
- Integration role: Negative control ensuring formatter does not emit bitmap lines when absent.
- Risks: Could hide parser regressions if only presence/absence is checked without validating other fields.
- Study notes: Use alongside `basic.*` to isolate bitmap detection logic from general node parsing.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmap/empty.out`
- Purpose: Golden output for empty bitmap input.
- Important symbols/configuration: Only node headers printed; no child lines.
- Dependencies: Text renderer’s branch for empty bitmap/snapshot content.
- Integration role: Ensures quiet output behavior for nodes lacking relevant metadata.
- Risks: Easy to break by adding default placeholder text in formatter.
- Study notes: Minimal snapshot for asserting “no extra noise.”

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmap/snapshots-internal.json`
- Purpose: Fixture for internal snapshot reporting across mixed disk types (main qcow2, ISO file, pflash qcow2/file).
- Important symbols/configuration: `image.snapshots[]` with `name`, `id`, `vm-state-size`; two snapshot-bearing qcow2 nodes (`libvirt-1-format`, `libvirt-pflash1-format`), other nodes without snapshot list.
- Dependencies: Snapshot extraction logic from `image.snapshots` and VM-state inference from `vm-state-size`.
- Integration role: Validates selective emission of “internal snapshots” per node and differentiation of VM-stateful vs metadata-only snapshots.
- Risks: Mixed `ro` combinations and heterogeneous node set can mask assumptions (not every qcow2/file pair behaves the same).
- Study notes: The `(*)` marker in output aligns with nonzero `vm-state-size` in main disk snapshots; absent for pflash VARS snapshots (`vm-state-size=0`).

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmap/snapshots-internal.out`
- Purpose: Golden expected render of internal snapshot names per node.
- Important symbols/configuration: `internal snapshots: 'name'(*) ...` syntax, with optional `(*)`.
- Dependencies: Formatter for snapshot lists and VM-state marker logic.
- Integration role: Regression check that only snapshot-bearing nodes emit lines.
- Risks: Node-order sensitivity with many devices; output may break if traversal order changes.
- Study notes: `libvirt-1-format` and `libvirt-pflash1-format` are the only emitters; storage/ISO/code nodes remain header-only.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmap/snapshots.json`
- Purpose: Multi-layer backing-chain fixture testing dirty bitmap reporting and qcow2 on-disk bitmap metadata across snapshots/layers.
- Important symbols/configuration: Five qcow2 format nodes (`libvirt-1-format`…`libvirt-5-format`) each paired with file storage node; `backing_file` chain; `dirty-bitmaps` (runtime view) plus `format-specific.data.bitmaps` (qcow2 metadata view with flags like `in-use`, `auto`).
- Dependencies: Parser paths for both runtime bitmap state and qcow2 metadata bitmaps.
- Integration role: Verifies combined reporting: per-bitmap status lines and separate `qcow2 bitmaps:` summary line, including ordering differences between layers.
- Risks: Subtle mismatch potential between runtime and metadata arrays; order and flags may vary by producer version.
- Study notes: Useful to study relationship between `dirty-bitmaps` vs `format-specific.data.bitmaps` and how both are surfaced.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmap/snapshots.out`
- Purpose: Golden output for layered bitmap/snapshot fixture.
- Important symbols/configuration: For each format node: detailed bitmap lines + `qcow2 bitmaps: ...`; storage nodes remain empty.
- Dependencies: Stable node traversal and deterministic list emission.
- Integration role: High-coverage regression target for layered qcow2 bitmap presentation.
- Risks: Highly order-sensitive; minor parser/iteration changes can cause broad diff noise.
- Study notes: Demonstrates that qcow2 bitmap summary order can differ from detailed dirty-bitmap line order.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmap/synthetic.json`
- Purpose: Edge-case synthetic fixture for bitmap state combinations not always seen in real images.
- Important symbols/configuration: Top layer has `compat: "0.10"` (rendered as qcow2 v2), `data-file-raw: true`, inconsistent bitmap (`inconsistent: true`), inactive/transient combinations (`recording=false`, `persistent=false` variants), plus lower layers with partial bitmap metadata.
- Dependencies: Formatter branches for qcow2 compatibility/version labels, `data-file-raw`, inconsistency flag, and mixed persistence/recording states.
- Integration role: Stress test for rendering unusual but valid state combinations and divergence between runtime dirty-bitmaps and qcow2 metadata bitmaps.
- Risks: Synthetic states may drift from real QEMU behavior; tests can enforce behavior that no longer matches upstream semantics.
- Study notes: Best file for understanding field-to-text mapping of `inconsist`, transient persistence, and qcow2 metadata summary vs runtime entries.

### `sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmap/synthetic.out`
- Purpose: Golden render for synthetic edge-case fixture.
- Important symbols/configuration: Extra headers `qcow2 v2` and `data-file-raw`; bitmap lines include mixed `record`/`persist` values and `inconsist:1`.
- Dependencies: Specialized formatter outputs beyond standard bitmap lines.
- Integration role: Guards non-default rendering branches and rare-state coverage.
- Risks: Fragile if text labels (`qcow2 v2`, `data-file-raw`) or semantic mapping rules are renamed.
- Study notes: Confirms formatter emits both runtime bitmap states and qcow2 metadata list even when they only partially overlap.

