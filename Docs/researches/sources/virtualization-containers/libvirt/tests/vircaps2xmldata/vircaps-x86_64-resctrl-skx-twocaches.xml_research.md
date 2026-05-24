# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/vircaps-x86_64-resctrl-skx-twocaches.xml

Source group: `group-029838-084e142eca8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `vircaps-aarch64-basic-clusters.xml`
- **Purpose:** Fixture for AArch64 host capabilities with explicit `cluster_id` and SMT-style sibling pairs, likely validating cluster-aware topology serialization/parsing.
- **Important symbols/configuration:** `arch=aarch64`; 2 NUMA `cell`s; per-cell hugepage inventories (`4 KiB`, `2 MiB`, `1 GiB`); CPUs grouped as sibling pairs (`0-1`, `2-3`, etc.); nontrivial `socket_id` values (`36`, `3180`) and high `cluster_id` values (`256+`) in cell 1.
- **Dependencies:** Consumed by libvirt capability XML parsing/formatting tests (`vircaps2xml` path); depends on topology parser supporting `socket_id`/`die_id`/`cluster_id`/`core_id` and siblings range syntax.
- **Integration role:** Regression coverage for ARM cluster topology normalization and preservation of large/non-sequential topology identifiers.
- **Risks:** Assumptions that IDs are dense or small can break this case; sibling parsing must accept hyphen ranges; cluster/core equivalence assumptions may fail.
- **Study notes:** Compare against `vircaps-aarch64-basic.xml` to isolate cluster-specific behavior from generic NUMA/cell behavior.

### `vircaps-aarch64-basic.xml`
- **Purpose:** Baseline AArch64 capabilities fixture with multi-cell NUMA and simple one-thread-per-core layout.
- **Important symbols/configuration:** `arch=aarch64`; `migration_features` present but empty; 4 cells with increasing memory/page counts; CPUs map one-to-one (`siblings='N'`) and `cluster_id='0'` throughout.
- **Dependencies:** Same topology/page/cell parsing stack as other fixtures; requires parser to handle empty container elements (`<migration_features></migration_features>`).
- **Integration role:** “Happy path” ARM baseline used to validate canonical output for common fields without caches/resctrl/HMAT complexity.
- **Risks:** Empty `migration_features` can be mishandled (dropped vs preserved); simplistic cluster values may hide cluster-related bugs unless paired with cluster-specific fixtures.
- **Study notes:** Useful control fixture when diagnosing failures in ARM-specific advanced tests.

### `vircaps-x86_64-basic-dies.xml`
- **Purpose:** x86_64 topology fixture focused on multi-die-per-socket representation.
- **Important symbols/configuration:** Single NUMA cell, 12 CPUs, 2 sockets; each socket has dies `0/1/2`; `core_id` reused across dies (expected in die-local numbering).
- **Dependencies:** Parser must support die hierarchy semantics and not require globally unique `core_id`.
- **Integration role:** Ensures die metadata survives conversion and that socket/die/core relationships are preserved.
- **Risks:** Code that keys cores only by `core_id` may collide across dies; sched/topology flattening may lose die boundaries.
- **Study notes:** Pair with `vircaps-x86_64-basic.xml` to distinguish die handling from plain multi-socket handling.

### `vircaps-x86_64-basic.xml`
- **Purpose:** Baseline x86_64 capabilities with 4 NUMA cells and no cache/resctrl extras.
- **Important symbols/configuration:** `arch=x86_64`; 4 cells, each with 4 CPUs; `siblings='N'` (no HT pairing); monotonic socket IDs 0..3.
- **Dependencies:** Core host topology and page-size capability parsing.
- **Integration role:** Reference fixture for standard x86 host output, used as low-complexity comparison point.
- **Risks:** Minimal feature set may not catch regressions in optional sections (`migration_features`, cache, resctrl).
- **Study notes:** Good baseline diff target for any x86 capability output changes.

### `vircaps-x86_64-caches.xml`
- **Purpose:** Tests cache-bank reporting with SMT siblings and shared LLC.
- **Important symbols/configuration:** `migration_features/live`; 8 CPUs with sibling pairs (`0,4` etc.); L2 banks split per CPU pairs; single L3 bank shared by `0-7`.
- **Dependencies:** Cache section parser (`<cache><bank .../></cache>`), CPU-list/range parsing, HT sibling mapping.
- **Integration role:** Verifies cache-to-CPU affinity encoding and live migration feature coexistence.
- **Risks:** Duplicate bank IDs across levels (`id='0'` at L2 and L3) can break code assuming global bank-id uniqueness.
- **Study notes:** Important fixture for validating level-scoped cache identity vs globally unique assumptions.

### `vircaps-x86_64-hmat.xml`
- **Purpose:** HMAT/NUMA performance fixture covering per-cell caches plus interconnect latency/bandwidth.
- **Important symbols/configuration:** 2 cells; cell 0 has 24 CPUs, cell 1 has `cpus num='0'`; `<interconnects>` with `latency`/`bandwidth` for read/write and local/remote paths; cell-level L1/L2 descriptors; host-level L3 banks per CPU.
- **Dependencies:** HMAT/topology interconnect parsing, zero-CPU cell handling, mixed cache declarations (cell-level + host-level).
- **Integration role:** Exercises advanced memory-topology capability export used for NUMA-aware placement logic.
- **Risks:** Zero-CPU memory node may be dropped accidentally; unit handling (`KiB` vs `B`) and type-specific metrics can be misparsed.
- **Study notes:** Critical when debugging NUMA distance/performance exposure and XML schema evolution.

### `vircaps-x86_64-resctrl-amd.xml`
- **Purpose:** Large AMD-style resctrl fixture with CAT/MBM controls and monitoring across many cores/threads/dies.
- **Important symbols/configuration:** 2 cells, 64 logical CPUs (0–63) via sibling pairs; `cluster_id='65535'` sentinel-like value; many L2 banks; L3 banks with `<control granularity='1' unit='MiB' ...>`; cache monitor (`llc_occupancy`); memory bandwidth controls/monitors with config features.
- **Dependencies:** resctrl capability parser for CAT/CMT/MBM, CPU set parser for mixed ranges/lists, support for nonstandard/sentinel topology IDs.
- **Integration role:** Stress fixture for large-topology resctrl exposure and AMD CCD/CCX-like partitioning patterns.
- **Risks:** Parser/index structures may assume contiguous CPU IDs per cell or small topology values; monitor feature handling may regress when optional config features appear.
- **Study notes:** High-value regression target for scalability and vendor-specific mapping logic.

### `vircaps-x86_64-resctrl-cdp.xml`
- **Purpose:** Validates Code/Data Prioritization (CDP) support in L3 cache controls.
- **Important symbols/configuration:** 2 sockets/cells with 12 CPUs total; L3 banks include two `<control>` entries per bank (`type='code'` and `type='data'`) instead of `type='both'`.
- **Dependencies:** resctrl parser must accept multiple controls per bank and distinguish control types.
- **Integration role:** Ensures CDP capability is represented and not collapsed into generic CAT.
- **Risks:** Implementations expecting single control entry per bank may overwrite one type; scheduling/policy layers may ignore code/data split.
- **Study notes:** Compare with `vircaps-x86_64-resctrl.xml` for non-CDP baseline semantics.

### `vircaps-x86_64-resctrl-cmt.xml`
- **Purpose:** CMT-focused fixture (monitoring without CAT control entries on L3).
- **Important symbols/configuration:** L3 banks without `<control>`; `<monitor level='3' ...><feature name='llc_occupancy'/></monitor>`.
- **Dependencies:** Monitor-only resctrl path must work independently of allocation control path.
- **Integration role:** Guards feature-detection logic where monitoring exists but cache allocation may not.
- **Risks:** Code coupling monitor support to control support can misreport capabilities.
- **Study notes:** Useful to validate conditional UI/API exposure for read-only resctrl monitoring.

### `vircaps-x86_64-resctrl-fake-feature.xml`
- **Purpose:** Negative/forward-compat fixture for unknown resctrl monitor feature names.
- **Important symbols/configuration:** Standard CAT + MB controls, but monitor blocks include known and unknown entries (`llc_new_feature`, `llc_unknown_feature`, `mbm_new_feature`, `mbm_unknown_feature`).
- **Dependencies:** Feature-name parsing and filtering logic; robust handling of unrecognized tokens.
- **Integration role:** Confirms parser tolerance and deterministic behavior with future/vendor extensions.
- **Risks:** Strict enum parsing may fail hard; silently accepting unknowns without tracking could mislead callers.
- **Study notes:** Check whether expected behavior is “ignore unknown” vs “preserve opaque string” in downstream outputs.

### `vircaps-x86_64-resctrl-mba_MBps.xml`
- **Purpose:** Complex fixture for MBA controls in MBps-style configuration with large asymmetric CPU ordering.
- **Important symbols/configuration:** 48 logical CPUs across two sockets; non-monotonic CPU listing and varied `cluster_id`; many per-pair L2 banks with controls; two large L3 banks (`size=30 MiB`, `granularity=2 MiB`, `maxAllocs=15`); memory bandwidth nodes with `granularity='10' min='10'`.
- **Dependencies:** Robust cpuset parser for long explicit lists, resctrl CAT+MBA support, handling of odd/even CPU partitioning.
- **Integration role:** Stress test for real-world heterogeneous ordering and MBA capability export.
- **Risks:** Algorithms assuming sorted/contiguous CPU enumeration may produce wrong masks; per-node MB controls can desync from cache-domain masks.
- **Study notes:** Good fixture for validating normalization logic and policy mapping under irregular topology ordering.

### `vircaps-x86_64-resctrl-skx-twocaches.xml`
- **Purpose:** Edge-case SKX fixture with two L3 cache banks mapped to the same single CPU.
- **Important symbols/configuration:** Single-cell, single-CPU host; two identical L3 `<bank>` entries except `id`.
- **Dependencies:** Cache bank handling must support multiple banks targeting same CPU set.
- **Integration role:** Catches assumptions that one CPU domain maps to exactly one LLC bank.
- **Risks:** Deduplication-by-CPU-set may drop a bank; ID collisions/ordering logic can destabilize output.
- **Study notes:** Compare with `vircaps-x86_64-resctrl-skx.xml` to isolate behavior when bank multiplicity > 1.

### `vircaps-x86_64-resctrl-skx.xml`
- **Purpose:** Minimal SKX resctrl fixture with a single L3 bank and CAT control.
- **Important symbols/configuration:** Single CPU, one L3 bank (`33 MiB`, `granularity=3 MiB`, `maxAllocs=16`).
- **Dependencies:** Basic resctrl cache-control parsing without NUMA or monitor complexity.
- **Integration role:** Smallest reproducible fixture for SKX CAT-capability path.
- **Risks:** Minimal topology can mask cross-domain bugs; still useful for unit isolation.
- **Study notes:** Use as canonical “tiny resctrl enabled” fixture for fast sanity checks.

### `vircaps-x86_64-resctrl.xml`
- **Purpose:** Baseline full resctrl fixture combining CAT (L3 control), CMT (LLC occupancy), and MBM controls.
- **Important symbols/configuration:** 2 NUMA cells/12 CPUs; per-core L2 banks; per-socket L3 banks with `type='both'` control; cache monitor with `llc_occupancy`; memory_bandwidth nodes plus `mbm_total_bytes` and `mbm_local_bytes`.
- **Dependencies:** End-to-end resctrl capability parser across cache and memory bandwidth sections.
- **Integration role:** Primary reference fixture for generic x86 resctrl support in vircaps conversion tests.
- **Risks:** Cross-section consistency (same CPU domains across cache and memory_bandwidth) is easy to break; monitor/control capability gating can drift.
- **Study notes:** Treat as core comparator for specialized variants (`cdp`, `cmt`, `fake-feature`, `amd`, `mba_MBps`).

