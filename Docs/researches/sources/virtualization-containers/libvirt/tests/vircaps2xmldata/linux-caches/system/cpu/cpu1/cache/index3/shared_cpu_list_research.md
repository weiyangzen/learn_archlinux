# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index3/shared_cpu_list

Source group: `group-029870-419add3261c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index3/id`
- **Purpose**: Provides cache instance identifier (`0`) for `cpu1/cache/index3` in a Linux sysfs fixture used by libvirt tests.
- **Important symbol/value**: `id=0` (string in file, parsed as numeric ID).
- **Dependencies**: Interpreted together with sibling cache attributes (`level`, `type`, `size`, sharing files) by libvirt capability parsing logic.
- **Integration role**: Helps test deterministic cache topology export in `vircaps2xml` conversion.
- **Risks**: ID semantics can vary by kernel/arch; tests relying on exact IDs may be brittle across real hosts.
- **Study notes**: Treat as fixture truth, not universal hardware behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index3/level`
- **Purpose**: Encodes cache hierarchy level for this cache entry.
- **Important symbol/value**: `level=3` (L3 / last-level cache in many topologies).
- **Dependencies**: Combined with `type` and `size` to form cache descriptors in generated capabilities XML.
- **Integration role**: Validates that parser maps sysfs level to expected XML cache level.
- **Risks**: Assumptions like “L3 == shared LLC” are common but not guaranteed on all CPUs.
- **Study notes**: Cross-check with `shared_cpu_list` here (`0-7`) to confirm shared-LLC interpretation in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index3/shared_cpu_list`
- **Purpose**: Human-readable CPU sharing mask for this cache.
- **Important symbol/value**: `shared_cpu_list=0-7`.
- **Dependencies**: Should align with `shared_cpu_map` (`ff`) and CPU topology assumptions in test fixture.
- **Integration role**: Ensures libvirt can parse and emit cache sharing groups correctly.
- **Risks**: Parser bugs may arise from range parsing (`0-7`) or non-contiguous lists on other fixtures.
- **Study notes**: Useful anchor for verifying socket/cluster-level cache sharing behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index3/shared_cpu_map`
- **Purpose**: Hex bitmask form of CPUs sharing this cache.
- **Important symbol/value**: `shared_cpu_map=ff` (bits 0–7 set).
- **Dependencies**: Must be consistent with `shared_cpu_list`; parsing may choose one representation or reconcile both.
- **Integration role**: Exercises bitmask parsing path in capability discovery tests.
- **Risks**: Endianness/bit-order misunderstandings are a common source of mask parsing defects.
- **Study notes**: In this fixture, `ff` directly corresponds to `0-7`, making it a clean validation case.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index3/size`
- **Purpose**: Declares cache capacity for this entry.
- **Important symbol/value**: `size=8192K` (8 MiB if interpreted in KiB units).
- **Dependencies**: Unit parsing (`K`) is required before XML normalization/output.
- **Integration role**: Tests size parsing and formatting in capability XML generation.
- **Risks**: Unit normalization bugs (`K` vs `KB`/KiB) can cause silent size mismatches.
- **Study notes**: Keep raw fixture value and normalized internal value distinct during analysis.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index3/type`
- **Purpose**: Specifies cache data/instruction policy category.
- **Important symbol/value**: `type=Unified`.
- **Dependencies**: Interacts with `level` and `size` in constructing complete cache descriptors.
- **Integration role**: Verifies mapping of Linux sysfs cache type strings into libvirt capability model/XML.
- **Risks**: Enum mapping regressions if parser expects exact casing/spelling.
- **Study notes**: “Unified” at level 3 is consistent with common LLC modeling in virtualization capability reporting.

