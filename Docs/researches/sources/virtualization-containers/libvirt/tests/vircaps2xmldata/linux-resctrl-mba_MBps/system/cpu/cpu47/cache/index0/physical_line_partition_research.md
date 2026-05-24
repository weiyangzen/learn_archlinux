# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/physical_line_partition

Source group: `group-030823-e150e278419c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/coherency_line_size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/coherency_line_size)
- Purpose: Captures the sysfs L1 cache line size for CPU47 in this libvirt test fixture.
- Important symbol/value: `64` (bytes per cache line).
- Dependencies: Interpreted alongside `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` for cache geometry checks.
- Integration role: Supports deterministic host-capability parsing in `vircaps2xml` test data.
- Risks: If changed without matching other geometry files, derived cache size consistency breaks.
- Study note: `64 * 64 * 12 * 1 = 49152 B`, which matches `48K` in `size`.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/id)
- Purpose: Stores kernel cache-instance identifier for this cache index.
- Important symbol/value: `70` (cache ID).
- Dependencies: Used with `level`/`type`/sharing fields to distinguish cache instances.
- Integration role: Helps emulate realistic sysfs topology for capability extraction tests.
- Risks: ID semantics are platform-specific; tests should not over-assume stable numbering across machines.
- Study note: Treat as opaque identity, not an ordering guarantee.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/level](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/level)
- Purpose: Declares cache hierarchy level for `index0`.
- Important symbol/value: `1` (L1 cache).
- Dependencies: Interpreted with `type=Data` to indicate L1D.
- Integration role: Enables libvirt test logic to map per-level cache traits.
- Risks: Wrong level distorts topology modeling and can mislead scheduling/capability output.
- Study note: `index0` commonly maps to L1 data in Linux sysfs layouts.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/number_of_sets](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/number_of_sets)
- Purpose: Provides set count for cache geometry.
- Important symbol/value: `64` sets.
- Dependencies: Combined with line size, associativity, partition for total capacity.
- Integration role: Part of sysfs-backed cache characterization in test input.
- Risks: Mismatch with `size` can expose parser or fixture integrity issues.
- Study note: With current values, geometry correctly resolves to `48K`.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/physical_line_partition](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/physical_line_partition)
- Purpose: Encodes physical line partition factor in cache size equation.
- Important symbol/value: `1`.
- Dependencies: Multiplies into capacity formula with sets/ways/line size.
- Integration role: Preserves faithful sysfs structure expected by capability readers.
- Risks: Non-1 values are uncommon; careless edits can create unrealistic geometry.
- Study note: `1` means no additional partition scaling.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/shared_cpu_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/shared_cpu_list)
- Purpose: Lists logical CPUs sharing this cache.
- Important symbol/value: `23,47`.
- Dependencies: Must align with `shared_cpu_map` bitmask.
- Integration role: Drives topology/sharing inference in libvirt capability tests.
- Risks: Inconsistency with map or sibling topology causes incorrect cache-sharing representation.
- Study note: Two-CPU sharing is typical for SMT sibling L1 cache entries.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/shared_cpu_map](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/shared_cpu_map)
- Purpose: Bitmask form of CPUs sharing the cache.
- Important symbol/value: `8000,00800000`.
- Dependencies: Encodes same relationship as `shared_cpu_list` in kernel cpumap format.
- Integration role: Validates parser handling of cpumask text representation.
- Risks: cpumap formatting/parsing bugs are easy if endian/grouping assumptions are wrong.
- Study note: Should resolve to CPUs `23` and `47`, matching list form.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/size)
- Purpose: Human-readable cache capacity from sysfs.
- Important symbol/value: `48K`.
- Dependencies: Should equal computed geometry from other cache-parameter files.
- Integration role: Direct input for reported cache size in converted capabilities XML.
- Risks: If parser expects numeric bytes only, unit-suffixed strings can be mishandled.
- Study note: Consistent with `64B * 64 sets * 12 ways`.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/type](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/type)
- Purpose: Indicates cache function category.
- Important symbol/value: `Data`.
- Dependencies: Interpreted with `level=1` to classify as L1D.
- Integration role: Affects how libvirt models split I/D caches in host capabilities.
- Risks: Mislabeling (`Instruction`/`Unified`) would change topology semantics.
- Study note: This is a key discriminator for per-level cache reporting.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/uevent](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/uevent)
- Purpose: Placeholder for kernel uevent metadata file in sysfs tree.
- Important symbol/value: empty content.
- Dependencies: None evident in this fixture beyond path presence.
- Integration role: Keeps fixture directory shape close to real sysfs.
- Risks: Code that assumes non-empty `uevent` could fail; empty handling should be tested.
- Study note: Empty file is plausible in synthetic fixtures and should be treated as optional metadata.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/ways_of_associativity](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu47/cache/index0/ways_of_associativity)
- Purpose: Declares set-associativity for this cache.
- Important symbol/value: `12` ways.
- Dependencies: Core input to cache-size derivation with sets and line size.
- Integration role: Contributes to realistic L1D geometry for capability conversion tests.
- Risks: Unusual associativity values may expose assumptions in downstream tooling.
- Study note: Together with other parameters it exactly yields `48K`, indicating internally coherent fixture data.

