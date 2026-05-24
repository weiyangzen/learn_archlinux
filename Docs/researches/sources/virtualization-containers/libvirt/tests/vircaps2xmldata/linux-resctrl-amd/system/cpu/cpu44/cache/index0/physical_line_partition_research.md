# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index0/physical_line_partition

Source group: `group-030327-bb79ed70a89b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index0/coherency_line_size`
- Purpose: Fixture value for sysfs cache attribute `coherency_line_size` of `cpu44/cache/index0` (L1D entry).
- Important value: `64` bytes.
- Dependencies: Consumed indirectly by libvirt cache-scanning test flow (`vircaps2xmltest` sysfs prefix wrapper), though cache detail parsing in this path mainly relies on `level/type/size/shared_cpu_list`.
- Integration role: Keeps fixture realistic and internally coherent with other cache geometry fields.
- Risks: If changed inconsistently with `size/sets/ways`, fixture may represent impossible geometry and mislead future parser changes.
- Study note: `64 * 64 sets * 8 ways * 1 partition = 32KiB`, matching `size=32K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index0/id`
- Purpose: Cache ID fixture for this cache index.
- Important value: `8`.
- Dependencies: Cache IDs are central to resctrl/CAT bookkeeping in libvirt (`virresctrl` uses sysfs cache IDs as indices).
- Integration role: Aligns this L1D entry with sibling entries (`index1/index2` also `id=8` in this fixture), modeling shared logical grouping.
- Risks: ID collisions or mismatches across related entries can break expected cache grouping semantics in capability/resctrl logic.
- Study note: Even when some low-level caches are not exported in capabilities, ID consistency across fixture files is still important for future tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index0/level`
- Purpose: Declares cache hierarchy level for this index.
- Important value: `1` (L1).
- Dependencies: `virCapabilitiesInitCaches()` reads `level` first and filters by `cache_min_level = 2`.
- Integration role: Causes this `index0` entry to be skipped for host capabilities export in current libvirt logic (by design), while still present in raw sysfs fixture.
- Risks: If set to `2+`, this entry would start participating in capabilities/resctrl mapping and could alter expected XML output.
- Study note: This file is pivotal for understanding why L1 fixture data exists but is not surfaced.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index0/number_of_sets`
- Purpose: Cache geometry fixture (`number_of_sets`).
- Important value: `64`.
- Dependencies: Not a primary field in current capabilities import path, but part of realistic sysfs cache metadata.
- Integration role: Supports coherent emulation of Linux cache sysfs.
- Risks: Incoherent geometry versus `size/ways/line_size` weakens fixture trust and can hide parser bugs.
- Study note: Works with other fields to compute `32KiB`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index0/physical_line_partition`
- Purpose: Fixture for physical line partition count.
- Important value: `1`.
- Dependencies: Mostly passive in this test slice; included for sysfs completeness.
- Integration role: Keeps cache-geometry tuple complete.
- Risks: Non-`1` values would require cross-checking geometry math and could imply different hardware behavior.
- Study note: Combined with sets/ways/line size, value `1` keeps standard 32KiB L1D math.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index0/shared_cpu_list`
- Purpose: Declares CPUs sharing this cache instance.
- Important value: `12,44`.
- Dependencies: This is directly read by `virCapabilitiesInitCaches()` for cache bank CPU bitmap.
- Integration role: Models cache sharing domain for this index; matches paired CPU fixture content (`cpu12` has same list).
- Risks: If list/map disagree or peer CPU fixtures diverge, grouping in capabilities can become inconsistent.
- Study note: This field is one of the key required attributes in libvirt cache import (missing can cause entry skip).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index0/shared_cpu_map`
- Purpose: Bitmap-form equivalent of cache-sharing CPUs.
- Important value: `00001000,00001000`.
- Dependencies: Current capabilities path prefers `shared_cpu_list`; this map is supplementary compatibility data.
- Integration role: Maintains realistic Linux sysfs dual representation (`*_list` and `*_map`).
- Risks: Drift from `shared_cpu_list` introduces ambiguity for any code/tests that later consume bitmap form.
- Study note: In this fixture it is consistent with the two-CPU sharing list.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index0/size`
- Purpose: Cache capacity attribute.
- Important value: `32K`.
- Dependencies: `virCapabilitiesInitCaches()` reads and scales this value for cache-bank size.
- Integration role: Even though `level=1` causes skip in current export path, value remains part of realistic raw data and potential future coverage.
- Risks: Malformed size suffix/value would trigger parse failures in paths that do read this entry.
- Study note: Matches computed geometry from sets/ways/line size.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index0/type`
- Purpose: Cache type descriptor.
- Important value: `Data`.
- Dependencies: Parsed via cache-type mapping (`virCacheKernelTypeFromString`) when entry is eligible.
- Integration role: Identifies this as L1 data cache (`index1` is instruction in same fixture), preserving realistic cache taxonomy.
- Risks: Unknown/typoed type string would fail mapping and can error out if the entry is processed.
- Study note: Useful contrast with sibling index entries for split L1I/L1D modeling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index0/uevent`
- Purpose: Placeholder sysfs `uevent` file for directory completeness.
- Important value: empty content.
- Dependencies: Not used by the observed libvirt cache capability import path.
- Integration role: Helps mimic real sysfs layout structure.
- Risks: Minimal for current tests; only relevant if future code starts parsing cache `uevent`.
- Study note: Empty `uevent` in fixtures is common when tests focus on other attributes.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu44/cache/index0/ways_of_associativity`
- Purpose: Cache associativity metadata.
- Important value: `8`.
- Dependencies: Not primary in the current capability extraction branch, but part of full cache geometry context.
- Integration role: Completes realistic hardware profile for this cache index.
- Risks: Geometry inconsistency if changed alone; can mislead future logic/tests that begin consuming associativity.
- Study note: With `64` sets and `64B` lines, this exactly matches `32K` L1D size.

