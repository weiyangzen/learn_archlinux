# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu12/topology/thread_siblings_list

Source group: `group-029929-138020eb96c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu12/topology/core_id`
- **Purpose:** Fixture value for Linux sysfs CPU topology in libvirt `vircaps2xml` test data (`linux-hmat` scenario).
- **Important symbol/config:** `core_id = 0` for logical CPU `cpu12`.
- **Dependencies:** Consumed by test code that reads `/sys/devices/system/cpu/cpu*/topology/*`-style files and maps host topology into capabilities XML.
- **Integration role:** Helps define how `cpu12` is grouped at core level relative to package/die/thread data in sibling files.
- **Risks:** If inconsistent with sibling topology values, tests may validate an impossible or unintended topology; parser assumptions about per-package core numbering could be stressed.
- **Study notes:** In Linux, `core_id` is typically local to a package, not globally unique.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu12/topology/die_id`
- **Purpose:** Die-level topology fixture input for the same synthetic `cpu12` sysfs tree.
- **Important symbol/config:** `die_id = 0`.
- **Dependencies:** Used only if libvirt test parser supports/queries die topology fields.
- **Integration role:** Complements `physical_package_id` and `core_id` to model multi-level CPU hierarchy for capability generation.
- **Risks:** If die semantics differ across kernels/architectures, hardcoded value may hide portability edge cases.
- **Study notes:** Presence of `die_id` in fixtures indicates tests likely cover newer kernel topology attributes, not just package/core/thread.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu12/topology/physical_package_id`
- **Purpose:** Socket/package assignment fixture for logical CPU `12`.
- **Important symbol/config:** `physical_package_id = 12`.
- **Dependencies:** Topology parser and expected XML baseline must agree on package numbering model.
- **Integration role:** Strongly influences NUMA/socket layout emitted by capability conversion; this is the highest-level CPU grouping among provided files.
- **Risks:** Unusual mapping (`cpu12` in package `12`) could be intentional stress data; if accidental, it may create unrealistic topology and brittle expectations.
- **Study notes:** Compare with other `cpu*/physical_package_id` files in the same fixture to determine whether this is one-CPU-per-package modeling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu12/topology/thread_siblings_list`
- **Purpose:** SMT sibling mask/list fixture for logical CPU `12`.
- **Important symbol/config:** `thread_siblings_list = 12` (single entry).
- **Dependencies:** Parsed by code that builds thread/core relationships from sysfs topology text format.
- **Integration role:** Indicates no additional SMT sibling for `cpu12` in this dataset (single-threaded core view for this CPU).
- **Risks:** Format is list/range-based in Linux; parsers that mishandle single-value cases could fail here.
- **Study notes:** Cross-check with `core_id` and any `thread_siblings` bitmap files (if present elsewhere) to confirm consistency of SMT modeling.

