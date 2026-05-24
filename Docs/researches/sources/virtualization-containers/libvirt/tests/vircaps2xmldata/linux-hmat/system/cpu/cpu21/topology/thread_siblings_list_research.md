# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu21/topology/thread_siblings_list

Source group: `group-029979-e37c15a668d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu21/topology/core_id`
- **Purpose:** Mock sysfs topology input for CPU 21 in a libvirt `vircaps2xml` test fixture (`linux-hmat` dataset).
- **Important value/config:** `0` indicates this logical CPU is assigned core ID 0 (within its package/die namespace).
- **Dependencies:** Read by libvirt test code that parses Linux-like CPU topology files under the fixture tree.
- **Integration role:** Helps build per-CPU topology metadata used when generating capability XML for comparison in tests.
- **Risks:** Core ID semantics are local to package/die; if other CPUs in this fixture don’t align, tests can produce misleading topology interpretations.
- **Study notes:** Verify consistency with sibling topology files (`die_id`, `physical_package_id`, `thread_siblings_list`) and peer CPUs in the same package.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu21/topology/die_id`
- **Purpose:** Provides mocked die-level topology for CPU 21.
- **Important value/config:** `0` sets CPU 21 to die 0.
- **Dependencies:** Consumed by topology parsing paths in libvirt tests emulating Linux sysfs.
- **Integration role:** Contributes die grouping for capability discovery output, especially relevant in complex socket/die layouts.
- **Risks:** If die IDs across CPUs are inconsistent with package/core layout, generated XML may still parse but represent invalid hardware structure.
- **Study notes:** Cross-check die assignment for all CPUs with `physical_package_id=21` in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu21/topology/physical_package_id`
- **Purpose:** Declares the physical package/socket ID for CPU 21 in the mock environment.
- **Important value/config:** `21` maps this logical CPU to package 21.
- **Dependencies:** Used with core/die/thread sibling data during synthetic host capability construction.
- **Integration role:** Drives socket/package grouping in generated capabilities XML; key for validating multi-package topology handling.
- **Risks:** High package index (`21`) implies broad fixture topology; any mismatch with other CPU directories can skew socket counts and relationships.
- **Study notes:** Confirm package ID distribution across `system/cpu/cpu*/topology/physical_package_id` for intended test pattern.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu21/topology/thread_siblings_list`
- **Purpose:** Encodes SMT/thread sibling relationship for CPU 21 in list form.
- **Important value/config:** `21` means CPU 21 has no other listed sibling (appears single-threaded in this fixture view).
- **Dependencies:** Parsed alongside topology IDs to infer thread/core relationships.
- **Integration role:** Affects whether libvirt treats this CPU as having SMT siblings when composing host capabilities.
- **Risks:** If sibling lists are not symmetric across CPUs, parser behavior or resulting topology may be inconsistent with real kernel conventions.
- **Study notes:** Check reciprocal sibling entries in other CPUs and ensure format/ordering matches expectations used by the test harness.

