# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu8/topology/thread_siblings_list

Source group: `group-029854-7ec8ab73f36a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu8/topology/core_id`

- **Purpose**: Test fixture value for Linux sysfs CPU topology field `core_id` for logical CPU `cpu8`.
- **Important symbol/config**: Value is `8`, representing the core index reported for this logical CPU.
- **Dependencies**: Consumed by libvirt test input readers that emulate `/sys/devices/system/cpu/.../topology/*`.
- **Integration role**: Helps `vircaps2xml` tests verify CPU topology parsing and XML capability generation from sysfs-like data.
- **Risks**: If inconsistent with sibling/package files, tests may validate an unrealistic topology and hide parser assumptions.
- **Study notes**: Compare with `thread_siblings_list` (`8`) to confirm single-threaded core representation in this fixture.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu8/topology/core_siblings_list`

- **Purpose**: Fixture for shared-core-group mask/list (`core_siblings_list`) for `cpu8`.
- **Important symbol/config**: Value `8-11` indicates CPUs in the same higher-level sibling domain (typically package-level siblings).
- **Dependencies**: Parsed by topology code expecting Linux list/range syntax.
- **Integration role**: Supports validation that libvirt correctly interprets sibling CPU ranges when building capabilities.
- **Risks**: Range formatting (`8-11`) is syntax-sensitive; parser edge cases around ranges can cause subtle topology errors.
- **Study notes**: Cross-check with `physical_package_id=2`; range likely models CPUs belonging to socket/package 2 in this synthetic dataset.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu8/topology/physical_package_id`

- **Purpose**: Fixture value for socket/package mapping of `cpu8`.
- **Important symbol/config**: Value `2`, indicating logical CPU 8 belongs to physical package/socket 2.
- **Dependencies**: Used by capability generation logic that groups CPUs by package.
- **Integration role**: Ensures tests cover multi-package topology reporting in generated libvirt host capabilities.
- **Risks**: Mismatch with sibling lists can create contradictory topology in fixtures, reducing test fidelity.
- **Study notes**: Verify other CPUs in `8-11` share package id `2` for internal consistency.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu8/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT thread sibling list of `cpu8`.
- **Important symbol/config**: Value `8` only, implying no hyperthread sibling (single hardware thread per core in this test case).
- **Dependencies**: Parsed by logic distinguishing core-level SMT relationships.
- **Integration role**: Provides a non-SMT (or SMT-disabled) scenario for topology-to-XML conversion tests.
- **Risks**: If test expectations assume SMT presence elsewhere, this singleton list can expose or mask branch behavior.
- **Study notes**: Together with `core_id=8`, this models one logical CPU per core; useful baseline against SMT-enabled fixtures.

