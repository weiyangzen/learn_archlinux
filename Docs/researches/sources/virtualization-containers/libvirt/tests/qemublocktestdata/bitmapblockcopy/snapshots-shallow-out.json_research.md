# Research: sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcopy/snapshots-shallow-out.json

Source group: `group-029745-f7719076f103`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcopy/basic-deep-out.json`
- **Purpose:** Expected QMP action list for a “basic + deep” bitmap block-copy case; builds destination bitmaps (`a`, `b`, `c`, `d`, `current`) then merges source coverage plus in-flight writes.
- **Important symbols/config:** Repeated `block-dirty-bitmap-add` with `persistent: true`, `disabled: false`, `granularity: 65536` on `mirror-format-node`; `block-dirty-bitmap-merge` targets same bitmap name using two inputs: `libvirt-1-format/<name>` and `mirror-format-node/libvirt-tmp-activewrite`; final `block-dirty-bitmap-remove` removes temp bitmap.
- **Dependencies:** QEMU QMP bitmap commands and libvirt node naming conventions (`mirror-format-node`, `libvirt-1-format`).
- **Integration role:** Golden output fixture validating libvirt’s generated merge plan for deep copy in a simple single-layer source chain scenario.
- **Risks:** Sensitive to command ordering and exact node names; any planner change in merge ordering or temp bitmap lifecycle will fail tests even if semantics stay valid.
- **Study notes:** Content is structurally identical to `basic-shallow-out.json`, suggesting deep vs shallow is not behaviorally distinct for this “basic” topology.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcopy/basic-shallow-out.json`
- **Purpose:** Expected QMP sequence for “basic + shallow” bitmap block-copy.
- **Important symbols/config:** Same bitmap set and per-bitmap config as basic-deep (`a`, `b`, `c`, `d`, `current`; `granularity: 65536`; persistent enabled); each merge combines `libvirt-1-format` bitmap with `libvirt-tmp-activewrite`; temp bitmap removed at end.
- **Dependencies:** Same QMP bitmap APIs and libvirt-generated block node graph names.
- **Integration role:** Regression fixture ensuring shallow mode emits the same operations as deep mode for this specific baseline case.
- **Risks:** Duplication with deep fixture can mask intended mode-specific behavior if tests only compare static JSON and not scenario setup.
- **Study notes:** Useful control sample: identical output indicates scenario does not exercise chain-depth differences.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcopy/empty-deep-out.json`
- **Purpose:** Expected output when there are no user bitmaps to reconstruct in deep mode.
- **Important symbols/config:** Single command: `block-dirty-bitmap-remove` for `mirror-format-node/libvirt-tmp-activewrite`.
- **Dependencies:** Assumes temp active-write bitmap exists and must always be cleaned up.
- **Integration role:** Verifies cleanup-only path and avoids unnecessary bitmap-add/merge operations in empty input conditions.
- **Risks:** If temp bitmap creation becomes conditional, unconditional remove expectation could become stale.
- **Study notes:** Minimal fixture clarifies that cleanup is mandatory even when no persistent bitmap transfer occurs.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcopy/empty-shallow-out.json`
- **Purpose:** Empty-case expected output for shallow mode.
- **Important symbols/config:** Same single removal of `libvirt-tmp-activewrite` on `mirror-format-node`.
- **Dependencies:** Same temp bitmap lifecycle assumption as empty-deep.
- **Integration role:** Confirms shallow mode uses identical cleanup-only behavior for empty bitmap sets.
- **Risks:** Same brittleness around lifecycle assumptions; duplicates deep fixture behavior.
- **Study notes:** Another equivalence case between deep/shallow outputs under non-populated inputs.

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcopy/snapshots-deep-out.json`
- **Purpose:** Expected deep-copy bitmap reconstruction across snapshot chains with varying bitmap presence per name.
- **Important symbols/config:** Adds and merges `current`, `c`, `b`, `a`, `d` on `mirror-format-node`; merges include multiple source nodes for deep traversal (`libvirt-1-format`..`libvirt-5-format` depending on bitmap), always plus `libvirt-tmp-activewrite`; uniform bitmap config (`persistent`, enabled, `granularity: 65536`); final temp bitmap removal.
- **Dependencies:** Deep chain node availability and deterministic ordering of merge inputs from multiple backing layers.
- **Integration role:** Core golden fixture validating that deep mode accumulates bitmap dirtiness from all relevant snapshot layers, not only the top layer.
- **Risks:** High coupling to chain depth and node numbering; reordering of discovered layers or pruning logic causes fixture churn; partial bitmap presence across layers may be easy to regress.
- **Study notes:** Key differentiator vs shallow output: deep mode expands `bitmaps[]` per target according to how far each named bitmap exists in the chain (`a` deepest, `d` shallower).

### FILE: `sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcopy/snapshots-shallow-out.json`
- **Purpose:** Expected shallow-copy bitmap merge plan for snapshot scenario.
- **Important symbols/config:** Same target bitmap names as deep fixture, but each merge only references `libvirt-1-format/<name>` plus `libvirt-tmp-activewrite`; no multi-layer (`libvirt-2+`) inputs; same add config and final remove.
- **Dependencies:** Assumes shallow semantics restrict source to top active layer while still folding active writes.
- **Integration role:** Companion fixture to deep variant, ensuring planner correctly limits merge scope in shallow mode.
- **Risks:** If shallow semantics evolve (for example, selective extra-layer inclusion), this fixture will break broadly; order remains brittle.
- **Study notes:** Strong contrast fixture: same high-level targets as deep case, but deliberately reduced merge source set demonstrates shallow/deep behavioral boundary.

