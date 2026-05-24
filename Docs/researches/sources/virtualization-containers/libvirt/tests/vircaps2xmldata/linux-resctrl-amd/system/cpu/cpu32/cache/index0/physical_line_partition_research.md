# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index0/physical_line_partition

Source group: `group-030236-add28b4a93bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index0/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size of `cpu32` `index0`.
- **Important config/symbol:** `64` (bytes per cache line).
- **Dependencies/integration:** Consumed by libvirt `vircaps2xml` test parsing of Linux cache metadata.
- **Risks:** Unit ambiguity if parser assumes non-byte units; incorrect line size would skew derived cache geometry checks.
- **Study note:** Pairs with `number_of_sets`, `ways_of_associativity`, and `size` for consistency validation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index0/id`
- **Purpose:** Captures cache instance identifier for this cache index.
- **Important config/symbol:** `0`.
- **Dependencies/integration:** Used as raw sysfs attribute in topology reconstruction; may help distinguish cache objects.
- **Risks:** `id` semantics can vary by kernel/platform; tests may overfit if treated as globally unique.
- **Study note:** Here it aligns with `index0`, suggesting first cache entry in this CPU’s cache list.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index0/level`
- **Purpose:** Declares cache hierarchy level.
- **Important config/symbol:** `1` (L1).
- **Dependencies/integration:** Critical for emitting correct cache level in capability XML.
- **Risks:** Misread level causes wrong topology and may affect feature logic tied to cache tiers.
- **Study note:** Combined with `type=Data` indicates an L1D cache, not unified or instruction cache.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index0/number_of_sets`
- **Purpose:** Provides cache set count for this cache.
- **Important config/symbol:** `64`.
- **Dependencies/integration:** Used with line size and associativity to validate/derive capacity.
- **Risks:** Parsing as string without numeric normalization can break arithmetic checks.
- **Study note:** `64 sets * 8 ways * 64B line = 32KiB`, matching `size=32K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index0/physical_line_partition`
- **Purpose:** Records physical line partitioning attribute from sysfs.
- **Important config/symbol:** `1`.
- **Dependencies/integration:** Part of Linux cache ABI snapshot; parser may surface or ignore it depending on test target.
- **Risks:** Often constant on mainstream systems; code may accidentally hardcode behavior and miss exotic hardware.
- **Study note:** With value `1`, no multi-partition line subdivision is indicated.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index0/shared_cpu_list`
- **Purpose:** Lists logical CPUs sharing this cache.
- **Important config/symbol:** `0,32`.
- **Dependencies/integration:** Important for cache-sharing topology in generated capabilities XML.
- **Risks:** CPU list formatting differences (`ranges`, commas) can break brittle parsers.
- **Study note:** Suggests cache shared by two sibling threads/cores as represented in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing CPU set.
- **Important config/symbol:** `00000001,00000001`.
- **Dependencies/integration:** Alternate representation of `shared_cpu_list`; parser consistency check opportunity.
- **Risks:** Endianness/segment-order interpretation bugs are common with CPU maps.
- **Study note:** Should correspond semantically to CPUs `0` and `32` in this test data layout.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index0/size`
- **Purpose:** Human-readable cache capacity field.
- **Important config/symbol:** `32K`.
- **Dependencies/integration:** Parsed for cache-size reporting in capabilities output.
- **Risks:** `K` may be interpreted as decimal vs binary; parser normalization is important.
- **Study note:** Internally consistent with sets/ways/line-size tuple (32KiB).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index0/type`
- **Purpose:** Identifies cache function type.
- **Important config/symbol:** `Data`.
- **Dependencies/integration:** Influences XML typing (data vs instruction vs unified cache).
- **Risks:** Case-sensitive comparisons may fail if kernel output differs (`Data`/`Instruction`/`Unified`).
- **Study note:** Confirms this entry is the L1 data cache for `cpu32`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index0/uevent`
- **Purpose:** Placeholder for uevent metadata in sysfs snapshot.
- **Important config/symbol:** empty content.
- **Dependencies/integration:** Usually non-essential for cache geometry parsing; present for fixture completeness.
- **Risks:** Code expecting non-empty key/value pairs could mis-handle blank files.
- **Study note:** Empty file is itself a useful edge-case in parser robustness tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu32/cache/index0/ways_of_associativity`
- **Purpose:** Captures cache associativity.
- **Important config/symbol:** `8` (8-way set associative).
- **Dependencies/integration:** Used in cache characterization and consistency checks.
- **Risks:** Some systems report special values (e.g., fully associative markers); parser must handle non-standard numerics.
- **Study note:** Completes the expected L1D geometry for this fixture (`64 sets`, `8 ways`, `64B` lines).

