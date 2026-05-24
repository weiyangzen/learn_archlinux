# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu8/cache/index3/shared_cpu_list

Source group: `group-030018-3e3574487754`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu8/cache/index3/id`
- **Purpose**: Provides cache identifier for `cpu8` cache `index3` in a Linux HMAT test fixture.
- **Important symbol/config**: Value `8` (cache ID).
- **Dependencies**: Interpreted together with sibling cache attributes (`level`, `type`, `size`, `shared_cpu_list`) by libvirt test parsing logic.
- **Integration role**: Helps build expected cache topology/capabilities during `vircaps2xml` test conversion.
- **Risks**: If ID uniqueness/consistency assumptions differ from kernel behavior, tests may become brittle.
- **Study notes**: In sysfs-style cache metadata, `id` is a numeric label, not size/level semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu8/cache/index3/level`
- **Purpose**: Declares cache hierarchy level for this cache entry.
- **Important symbol/config**: Value `3` (L3).
- **Dependencies**: Must align with `type=Unified`, `size=16384K`, and CPU sharing metadata for realistic topology modeling.
- **Integration role**: Used by test inputs to verify libvirt emits correct cache-level information in capabilities XML.
- **Risks**: Wrong level causes semantic mismatch (e.g., L2 vs L3), producing misleading regression signals.
- **Study notes**: `index3` naming is kernel index; `level` is authoritative for hierarchy meaning.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu8/cache/index3/shared_cpu_list`
- **Purpose**: Defines which logical CPUs share this cache.
- **Important symbol/config**: Value `8` (only CPU 8 listed).
- **Dependencies**: Correlates with per-CPU cache layout and parser handling of Linux CPU-list syntax.
- **Integration role**: Influences how cache sharing/topology is represented in generated capabilities data.
- **Risks**: Single-CPU sharing for an L3 cache is atypical on many systems; could be intentional fixture minimalism or synthetic edge case.
- **Study notes**: Linux CPU list format can include ranges/commas; this fixture uses simplest scalar form.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu8/cache/index3/size`
- **Purpose**: Supplies cache capacity for this cache object.
- **Important symbol/config**: Value `16384K` (16 MiB).
- **Dependencies**: Parsed with unit suffix handling; tied to `level=3` and `type=Unified`.
- **Integration role**: Validates size parsing/serialization in test path converting Linux capabilities data to XML.
- **Risks**: Unit parsing bugs (`K` vs KiB assumptions) can cause off-by-factor errors in expected output.
- **Study notes**: Keep an eye on whether libvirt normalizes to bytes/kibibytes internally.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu8/cache/index3/type`
- **Purpose**: Specifies functional cache type.
- **Important symbol/config**: Value `Unified`.
- **Dependencies**: Interpreted with `level` and `size`; expected to map to libvirt’s cache type enum/string output.
- **Integration role**: Ensures generated capabilities reflect correct cache classification (not instruction/data-only).
- **Risks**: Enum/string mapping drift between kernel terms and libvirt representation can break test expectations.
- **Study notes**: For cache fixtures, `Unified` at L3 is common; confirms mixed I/D behavior at this level.

