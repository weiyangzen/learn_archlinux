# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/node/node1/distance

Source group: `group-030033-cfe433bd35b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/node/node1/cpulist`

### Purpose
Test-fixture input representing NUMA node CPU membership for `node1` in a mocked Linux sysfs tree used by `vircaps2xml` tests (path strongly matches `/sys/devices/system/node/node*/cpulist` semantics).

### Important symbols / configuration
- File content is empty (no CPU range/list string present).

### Dependencies
- Consumed indirectly by libvirt test code that parses the synthetic `linux-hmat/system/node/...` tree.
- Meaning depends on parser behavior for `cpulist` files (empty vs missing vs malformed).

### Integration role
- Acts as edge-case data for capability-to-XML generation under HMAT/NUMA scenarios.
- Likely paired with sibling node files (`distance`, memory/cache topology files) to build per-node structures.

### Risks
- Ambiguity: empty file may be treated as “no CPUs”, parse failure, or silently ignored depending on parser branch.
- Fragile tests if parser behavior changes around blank-line handling or EOF handling.

### Study notes
- Verify expected XML for this fixture to confirm intended semantics of empty `cpulist`.
- Compare with other fixture nodes that contain populated CPU lists to understand differential behavior.

---

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/node/node1/distance`

### Purpose
Provides NUMA distance data for `node1` in the same mocked sysfs test tree (analogous to `/sys/devices/system/node/node1/distance`).

### Important symbols / configuration
- Content: `20 10`
- Interpretable as node-distance row values (commonly: remote distance higher, local distance baseline 10).

### Dependencies
- Parsed alongside node indexing/order logic and total node count from neighboring fixture files.
- Downstream consumed by libvirt capability model and XML emission validation.

### Integration role
- Supplies topology cost data that influences generated NUMA/HMAT representation in test outputs.
- Complements `cpulist` and other node metadata to validate cross-node relationships.

### Risks
- Interpretation depends on node ordering assumptions; wrong index mapping can invert local/remote meaning.
- If fixture and expected XML drift, subtle regressions may pass/fail unpredictably.

### Study notes
- Check corresponding `node0/distance` for matrix symmetry and consistency.
- Confirm whether test expects strict two-node matrix and local distance fixed at `10`.

