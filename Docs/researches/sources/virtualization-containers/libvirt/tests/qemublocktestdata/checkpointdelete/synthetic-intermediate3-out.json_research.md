# Research: sources/virtualization-containers/libvirt/tests/qemublocktestdata/checkpointdelete/synthetic-intermediate3-out.json

Source group: `group-029746-562f90e7e861`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `basic-current-out.json`
- **Purpose:** Expected QMP operations when deleting the `current` checkpoint in the basic (single-node) topology.
- **Important symbols/config:** One `block-dirty-bitmap-remove` command targeting `node=libvirt-1-format`, `name=current`.
- **Dependencies/integration:** Consumed by libvirt qemublock test harness that compares generated deletion plan vs this golden output.
- **Risks/study notes:** Confirms no cascade/reopen behavior for a current leaf bitmap on one node.

### `basic-intermediate1-out.json`
- **Purpose:** Golden output for deleting intermediate checkpoint `b` in basic topology.
- **Important symbols/config:** Single bitmap removal on `libvirt-1-format` for `name=b`.
- **Dependencies/integration:** Validates checkpoint graph handling when deleting non-leaf/non-root labels in a single-layer image graph.
- **Risks/study notes:** Ensures deletion remains local to one node; useful baseline vs multi-node snapshot/synthetic cases.

### `basic-intermediate2-out.json`
- **Purpose:** Expected delete plan for checkpoint `c` in basic topology.
- **Important symbols/config:** One `block-dirty-bitmap-remove` for `node=libvirt-1-format`, `name=c`.
- **Dependencies/integration:** Same golden-test mechanism; isolates name/position differences from topology complexity.
- **Risks/study notes:** Reinforces that intermediate index (`c` vs `b`) does not alter command shape in this scenario.

### `basic-intermediate3-out.json`
- **Purpose:** Expected output when deleting checkpoint `d` in basic topology.
- **Important symbols/config:** Single remove command on `libvirt-1-format`, bitmap `d`.
- **Dependencies/integration:** Part of sequence coverage (`b/c/d`) for basic chain behavior.
- **Risks/study notes:** Guards against off-by-one or ordering bugs in checkpoint name mapping.

### `basic-noparent-out.json`
- **Purpose:** Golden output for deleting root/no-parent checkpoint `a` in basic topology.
- **Important symbols/config:** One remove command: `node=libvirt-1-format`, `name=a`.
- **Dependencies/integration:** Verifies no-parent path still emits direct bitmap delete.
- **Risks/study notes:** Baseline for contrast with snapshot/synthetic no-parent cases where fan-out differs.

### `empty-out.json`
- **Purpose:** Represents a no-op deletion result.
- **Important symbols/config:** Literal `NULL` sentinel (not an empty JSON array).
- **Dependencies/integration:** Test parser must treat this as “no commands expected.”
- **Risks/study notes:** Parser/fixture fragility risk if code assumes valid JSON array only.

### `snapshots-current-out.json`
- **Purpose:** Expected commands for deleting `current` checkpoint in snapshot-based topology.
- **Important symbols/config:** Single bitmap removal on `libvirt-1-format`, `name=current`.
- **Dependencies/integration:** Shows current checkpoint may exist only on active/top node even in snapshot mode.
- **Risks/study notes:** If implementation broadens removal to all layers, this fixture should fail.

### `snapshots-intermediate1-out.json`
- **Purpose:** Golden plan for deleting checkpoint `b` across snapshot layers.
- **Important symbols/config:** Removes bitmap `b` on `libvirt-1-format`, `libvirt-2-format`, `libvirt-3-format`; then `reopen nodes` lists `libvirt-3-format`, `libvirt-2-format`.
- **Dependencies/integration:** Couples QMP delete commands with post-delete reopen requirements in test oracle.
- **Risks/study notes:** Reopen ordering appears intentional (deeper-to-shallower affected nodes); ordering bugs are likely failure points.

### `snapshots-intermediate2-out.json`
- **Purpose:** Expected multi-layer delete behavior for checkpoint `c`.
- **Important symbols/config:** Three removals (`libvirt-1/2/3-format`, `name=c`) plus reopen nodes `libvirt-3-format`, `libvirt-2-format`.
- **Dependencies/integration:** Confirms consistency of `b` and `c` intermediate handling in snapshot graphs.
- **Risks/study notes:** Helps detect regressions where one layer is skipped or reopen set is incomplete.

### `snapshots-intermediate3-out.json`
- **Purpose:** Golden output for deleting checkpoint `d` near the top of snapshot lineage.
- **Important symbols/config:** Removes on `libvirt-1-format` and `libvirt-2-format`; reopen only `libvirt-2-format`.
- **Dependencies/integration:** Demonstrates depth-sensitive impact: fewer lower layers touched than `b/c`.
- **Risks/study notes:** Useful to validate pruning logic for affected-node computation.

### `snapshots-noparent-out.json`
- **Purpose:** Expected plan for deleting root checkpoint `a` in deep snapshot chain.
- **Important symbols/config:** Removes `a` from `libvirt-1` through `libvirt-5-format`; reopen nodes `libvirt-5`, `4`, `3`, `2`.
- **Dependencies/integration:** Exercises maximal fan-out plus reopen cascade in snapshot scenario.
- **Risks/study notes:** High-sensitivity fixture for chain traversal correctness and reopen ordering stability.

### `synthetic-current-out.json`
- **Purpose:** Expected deletion of `current` checkpoint in synthetic bitmap topology.
- **Important symbols/config:** Single remove on `libvirt-1-format`, `name=current`.
- **Dependencies/integration:** Confirms synthetic mode still has simple current-leaf behavior.
- **Risks/study notes:** Baseline for comparing synthetic intermediate/noparent’s non-uniform node placement.

### `synthetic-intermediate1-out.json`
- **Purpose:** Golden output for deleting synthetic intermediate checkpoint `b`.
- **Important symbols/config:** Removes only on `libvirt-3-format`; reopen nodes includes `libvirt-3-format`.
- **Dependencies/integration:** Encodes synthetic mapping where bitmap ownership is not top-node-centric.
- **Risks/study notes:** Critical for detecting wrong-node targeting in synthetic checkpoint reconstruction logic.

### `synthetic-intermediate2-out.json`
- **Purpose:** Expected plan for synthetic checkpoint `c` deletion.
- **Important symbols/config:** Single removal on `libvirt-3-format`, with reopen of same node.
- **Dependencies/integration:** Mirrors `b` behavior, asserting stable ownership for adjacent synthetic checkpoints.
- **Risks/study notes:** Validates consistency of synthetic bitmap placement across checkpoint labels.

### `synthetic-intermediate3-out.json`
- **Purpose:** Expected behavior for deleting synthetic checkpoint `d` spanning multiple nodes.
- **Important symbols/config:** Removes on `libvirt-2-format` and `libvirt-3-format`; reopen nodes `libvirt-3-format`, `libvirt-2-format`.
- **Dependencies/integration:** Tests mixed ownership in synthetic lineage and associated reopen set.
- **Risks/study notes:** Good probe for traversal/merge logic when synthetic bitmaps are split across layers.

### `synthetic-noparent-out.json`
- **Purpose:** Golden output for deleting root/no-parent synthetic checkpoint `a`.
- **Important symbols/config:** Single remove on `libvirt-5-format`; reopen `libvirt-5-format`.
- **Dependencies/integration:** Contrasts sharply with snapshot no-parent fan-out; indicates synthetic root bitmap is localized.
- **Risks/study notes:** High risk of false assumptions if implementation reuses snapshot rules for synthetic topology.

