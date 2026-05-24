# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu28/topology/thread_siblings_list

Source group: `group-030680-6922b42b8c43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cluster_cpus`
- **Purpose & role:** Test-fixture snapshot of Linux topology for `cpu28` cluster membership, used by libvirt `vircaps2xml` capability parsing tests.
- **Key data:** `0000,10000010` (cpumap format) indicates CPUs in the same cluster as CPU 28.
- **Dependencies & integration:** Must align with `cluster_cpus_list` and related sibling/core files; parser must support comma-separated hex cpumask strings.
- **Risks / study notes:** Mask/list mismatch is a common regression source; this mask appears to encode CPUs `4` and `28` (validated by companion list file).

### `cluster_cpus_list`
- **Purpose & role:** Human-readable cluster membership for `cpu28`.
- **Key data:** `4,28`.
- **Dependencies & integration:** Should be semantically equivalent to `cluster_cpus`; libvirt tests may compare both representations.
- **Risks / study notes:** Any parser assuming contiguous ranges would fail here (non-contiguous pair).

### `cluster_id`
- **Purpose & role:** Cluster index identifier for `cpu28` in the fixture.
- **Key data:** `8`.
- **Dependencies & integration:** Correlates with cluster grouping files, not with core/package IDs directly.
- **Risks / study notes:** Easy to misinterpret as core/package numbering; keep hierarchy distinctions explicit.

### `core_cpus`
- **Purpose & role:** cpumap of CPUs sharing the same core context as `cpu28`.
- **Key data:** `0000,10000010`.
- **Dependencies & integration:** Must match `core_cpus_list`; in this fixture core and thread sibling sets coincide.
- **Risks / study notes:** If code assumes `core_cpus` differs from thread siblings, this dataset tests that assumption.

### `core_cpus_list`
- **Purpose & role:** Readable core peer list for `cpu28`.
- **Key data:** `4,28`.
- **Dependencies & integration:** Equivalent to `core_cpus` cpumask.
- **Risks / study notes:** Reinforces SMT-pair model in this fixture (CPU 28 paired with CPU 4).

### `core_id`
- **Purpose & role:** Logical core ID for `cpu28`.
- **Key data:** `4`.
- **Dependencies & integration:** Connects sibling lists to a stable per-core identifier.
- **Risks / study notes:** Core ID is not CPU ID; off-by-assumption bugs can appear if treated as global CPU index.

### `core_siblings`
- **Purpose & role:** cpumap of all CPUs in the same physical package domain as `cpu28` (kernel naming can be confusing here).
- **Key data:** `5555,55555555`.
- **Dependencies & integration:** Must align with `core_siblings_list`, `die_cpus`, and `package_cpus` in this fixture.
- **Risks / study notes:** Hex pattern parsing (`5` bit pattern) is parser-sensitive; validates non-dense topology masks.

### `core_siblings_list`
- **Purpose & role:** List form of package-level sibling set.
- **Key data:** `0,2,4,...,46` (even CPUs only).
- **Dependencies & integration:** Equivalent to `core_siblings` mask.
- **Risks / study notes:** Sparse/even-only CPU indexing can expose assumptions that all logical CPUs are present.

### `die_cpus`
- **Purpose & role:** cpumap of CPUs in the same die as `cpu28`.
- **Key data:** `5555,55555555`.
- **Dependencies & integration:** Mirrors `core_siblings` and `package_cpus` in this fixture, implying one die/package domain here.
- **Risks / study notes:** Important test case where die/package/core-sibling domains collapse to identical sets.

### `die_cpus_list`
- **Purpose & role:** Readable die membership list.
- **Key data:** `0,2,4,...,46`.
- **Dependencies & integration:** Should decode from `die_cpus`.
- **Risks / study notes:** Non-contiguous listing is useful for validating list parser/range compaction behavior.

### `die_id`
- **Purpose & role:** Die identifier for `cpu28`.
- **Key data:** `0`.
- **Dependencies & integration:** Ties `die_cpus*` files to a die index.
- **Risks / study notes:** Multi-die assumptions should not be hardcoded from this single-die fixture.

### `package_cpus`
- **Purpose & role:** cpumap for CPUs sharing physical package with `cpu28`.
- **Key data:** `5555,55555555`.
- **Dependencies & integration:** Consistent with `package_cpus_list`, and here also equal to die/core_sibling domain.
- **Risks / study notes:** Good fixture for checking cross-file consistency of topology scope files.

### `package_cpus_list`
- **Purpose & role:** List representation of package membership.
- **Key data:** `0,2,4,...,46`.
- **Dependencies & integration:** Must decode to `package_cpus` bitmask.
- **Risks / study notes:** If code expects all package CPUs contiguous or full parity, this fixture breaks that assumption.

### `physical_package_id`
- **Purpose & role:** Socket/package ID for `cpu28`.
- **Key data:** `0`.
- **Dependencies & integration:** Aligns with package CPU set files.
- **Risks / study notes:** Single-socket fixture; cannot validate multi-socket logic alone.

### `thread_siblings`
- **Purpose & role:** cpumap of SMT thread siblings for `cpu28`.
- **Key data:** `0000,10000010`.
- **Dependencies & integration:** Must match `thread_siblings_list`; also equal to `core_cpus` in this fixture.
- **Risks / study notes:** Confirms SMT pairing behavior; parser must correctly decode high-order mask segments.

### `thread_siblings_list`
- **Purpose & role:** Human-readable SMT sibling pair list.
- **Key data:** `4,28`.
- **Dependencies & integration:** Equivalent to `thread_siblings`.
- **Risks / study notes:** Useful as a canonical check when validating bitmask decoding logic against explicit CPU IDs.

