# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/thread_siblings_list

Source group: `group-030533-145af46d544b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/cluster_cpus`
- Purpose: Hex CPU mask for CPUs in `cpu0`’s cluster.
- Important symbols/configuration: `0000,01000001` (same mask as `core_cpus` and `thread_siblings` in this fixture).
- Dependencies: Must stay consistent with `cluster_cpus_list` (`0,24`).
- Integration role: Input fixture for libvirt capability parsing from sysfs-like topology data.
- Risks: Mask/list mismatch or parser bugs around comma-separated hex masks.
- Study notes: This indicates a 2-CPU relationship for `cpu0` at cluster granularity.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/cluster_cpus_list`
- Purpose: Human-readable cpulist equivalent of `cluster_cpus`.
- Important symbols/configuration: `0,24`.
- Dependencies: Should decode from `cluster_cpus` exactly.
- Integration role: Validates cpulist parsing path independent of hex-mask parsing.
- Risks: Off-by-one or ordering assumptions in list parsers.
- Study notes: Sparse pairing (`0` and `24`) is useful for non-adjacent sibling tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/cluster_id`
- Purpose: Numeric cluster identifier for `cpu0`.
- Important symbols/configuration: `0`.
- Dependencies: Logically tied to cluster membership files.
- Integration role: Lets tests verify ID extraction alongside mask/list extraction.
- Risks: Kernels/platforms may differ in cluster semantics or availability.
- Study notes: In this fixture, cluster ID is simple and single-valued.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/core_cpus`
- Purpose: Hex CPU mask for CPUs in the same core as `cpu0`.
- Important symbols/configuration: `0000,01000001`.
- Dependencies: Must align with `core_cpus_list` (`0,24`) and `thread_siblings`.
- Integration role: Exercises core-level topology parsing.
- Risks: Confusion between core-level and thread-level files if parser conflates them.
- Study notes: Here, core membership mirrors thread siblings exactly.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/core_cpus_list`
- Purpose: Cpulist form of `core_cpus`.
- Important symbols/configuration: `0,24`.
- Dependencies: Consistency with `core_cpus` mask is required.
- Integration role: Secondary representation used to cross-check parser behavior.
- Risks: Range/list parsing regressions.
- Study notes: Confirms `cpu0` core has two logical CPUs in fixture data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/core_id`
- Purpose: Core ID for `cpu0`.
- Important symbols/configuration: `0`.
- Dependencies: Interpreted alongside `core_cpus(_list)`.
- Integration role: Provides scalar topology metadata in addition to masks.
- Risks: ID collisions or remapping behavior across architectures.
- Study notes: Basic baseline value for parser correctness.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/core_siblings`
- Purpose: Hex mask of CPUs in same physical package domain (kernel naming: “core siblings”).
- Important symbols/configuration: `5555,55555555`.
- Dependencies: Must match `core_siblings_list`.
- Integration role: Tests broader-scope sibling mask ingestion.
- Risks: Nontrivial bit pattern can expose endianness/bit-order decode bugs.
- Study notes: Pattern maps to even CPU IDs only in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/core_siblings_list`
- Purpose: List form of `core_siblings`.
- Important symbols/configuration: `0,2,4,...,46` (even IDs).
- Dependencies: Should be equivalent to `core_siblings` hex mask.
- Integration role: Verifies parser supports long, sparse, comma-separated lists.
- Risks: Assumptions that sibling sets are contiguous.
- Study notes: Good synthetic case for sparse package membership.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/die_cpus`
- Purpose: Hex mask of CPUs in same die as `cpu0`.
- Important symbols/configuration: `5555,55555555`.
- Dependencies: Must align with `die_cpus_list`.
- Integration role: Adds die-level topology dimension in fixture.
- Risks: Some environments may not expose die info consistently.
- Study notes: In this dataset, die membership equals package/core-sibling set.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/die_cpus_list`
- Purpose: Cpulist form of `die_cpus`.
- Important symbols/configuration: `0,2,4,...,46`.
- Dependencies: Should decode from `die_cpus`.
- Integration role: Ensures die-level list parsing path is exercised.
- Risks: Parser may mishandle large lists or repeated topology equivalence.
- Study notes: Mirrors `package_cpus_list` in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/die_id`
- Purpose: Die ID for `cpu0`.
- Important symbols/configuration: `0`.
- Dependencies: Used with `die_cpus(_list)` context.
- Integration role: Scalar die metadata for capability XML generation tests.
- Risks: Missing/unsupported die IDs on some kernels can require fallback logic.
- Study notes: Single-die baseline case.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/package_cpus`
- Purpose: Hex mask of CPUs in same physical package as `cpu0`.
- Important symbols/configuration: `5555,55555555`.
- Dependencies: Must match `package_cpus_list`.
- Integration role: Feeds package-scope topology into vircaps conversion tests.
- Risks: Package mask semantics can be platform-specific; parser must stay format-robust.
- Study notes: Same membership as `die_cpus` and `core_siblings` here.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/package_cpus_list`
- Purpose: List representation of package CPU membership.
- Important symbols/configuration: `0,2,4,...,46`.
- Dependencies: Should correspond exactly to `package_cpus`.
- Integration role: Validates package-level cpulist handling.
- Risks: Silent drift if mask and list are edited independently.
- Study notes: Even-only set suggests synthetic/filtered topology data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/physical_package_id`
- Purpose: Physical socket/package ID for `cpu0`.
- Important symbols/configuration: `0`.
- Dependencies: Interpreted with package membership files.
- Integration role: Socket ID field used in topology/capabilities output.
- Risks: Multi-socket cases are not covered by this single-value sample.
- Study notes: Minimal baseline for package ID parsing.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/thread_siblings`
- Purpose: Hex mask of SMT/thread siblings for `cpu0`.
- Important symbols/configuration: `0000,01000001`.
- Dependencies: Must align with `thread_siblings_list` (`0,24`); also matches `core_cpus`.
- Integration role: Critical for detecting thread topology in capabilities.
- Risks: Bitmask decode errors directly affect hyperthread topology reporting.
- Study notes: Non-adjacent sibling ID pairing is useful for robustness tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu0/topology/thread_siblings_list`
- Purpose: List form of thread sibling set.
- Important symbols/configuration: `0,24`.
- Dependencies: Equivalent representation of `thread_siblings`.
- Integration role: Confirms cpulist parser produces same topology as mask parser.
- Risks: Parsing code that assumes local/adjacent sibling numbering.
- Study notes: This file is a key cross-check for SMT relationship handling.

