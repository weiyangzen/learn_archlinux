# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index2/physical_line_partition

Source group: `group-030189-1e849d2ddc5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache line size of `cpu26` `index2`.
- **Important config:** `64` bytes per cache line.
- **Dependencies:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `size`.
- **Integration role:** Helps libvirt test logic reconstruct cache geometry for capabilities XML.
- **Risks:** If mismatched with other geometry files, tests can validate an impossible cache.
- **Study note:** Works consistently with `sets=2048`, `ways=8`, `partition=1` to reach `1024K`.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index2/id`
- **Purpose:** Cache identifier in the synthetic sysfs tree.
- **Important config:** `58`.
- **Dependencies:** Related to shared-cache topology files (`shared_cpu_list/map`) rather than capacity math.
- **Integration role:** Lets parser distinguish/cache-correlate this cache instance across CPUs.
- **Risks:** Non-unique or inconsistent IDs across sibling CPU fixtures can break topology grouping.
- **Study note:** Value suggests a shared cache object keyed independently from CPU index.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important config:** `2` (L2).
- **Dependencies:** Should align with `size/type` expectations for this platform fixture.
- **Integration role:** Drives XML emission for cache level placement.
- **Risks:** Wrong level causes semantic mislabeling (e.g., L3 shown as L2).
- **Study note:** `index2` naming is sysfs index, not necessarily cache level.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index2/number_of_sets`
- **Purpose:** Cache geometry component.
- **Important config:** `2048` sets.
- **Dependencies:** Must be coherent with `line_size`, `ways`, `partition`, and `size`.
- **Integration role:** Used by test parser to validate/compute cache capacity.
- **Risks:** Arithmetic inconsistency can produce parser/test failures or silent topology drift.
- **Study note:** `2048 * 64 * 8 * 1 = 1,048,576` bytes (`1024K`), consistent.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index2/physical_line_partition`
- **Purpose:** Cache partitioning factor in capacity formula.
- **Important config:** `1`.
- **Dependencies:** Multiplies with sets/ways/line size for total size.
- **Integration role:** Keeps geometry complete for sysfs-compatible parsing.
- **Risks:** Non-1 values require careful consistency checks; stale values skew computed size.
- **Study note:** Here it indicates no extra physical partition multiplier effect.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Important config:** `26,58`.
- **Dependencies:** Must match `shared_cpu_map` bitmask representation.
- **Integration role:** Critical for building cache-sharing topology in capability output.
- **Risks:** Divergence between list and map can expose parser edge cases or bad fixture quality.
- **Study note:** Indicates this L2/unified cache is shared by two logical CPUs in fixture.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask-form CPU sharing set for this cache.
- **Important config:** `04000000,04000000`.
- **Dependencies:** Should represent the same CPUs as `shared_cpu_list`.
- **Integration role:** Exercises parser handling of kernel cpumap encoding format.
- **Risks:** Encoding/order mistakes are easy in cpumasks and can silently mis-map topology.
- **Study note:** Appears consistent with two CPUs (`26` and `58`) across mask segments.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index2/size`
- **Purpose:** Declared cache capacity string.
- **Important config:** `1024K`.
- **Dependencies:** Should match computed capacity from sets/ways/line size/partition.
- **Integration role:** Used directly in emitted capabilities and cross-checked by tests.
- **Risks:** Unit-format differences (`K` vs KiB assumptions) can affect strict comparisons.
- **Study note:** Geometry files support this value exactly (1 MiB).

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index2/type`
- **Purpose:** Cache functional type indicator.
- **Important config:** `Unified`.
- **Dependencies:** Interpreted with level and sharing information.
- **Integration role:** Affects XML attributes describing instruction/data behavior.
- **Risks:** Mis-typed value (Data/Instruction/Unified) changes topology semantics.
- **Study note:** Unified at L2 is common in many AMD layouts.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file in sysfs layout.
- **Important config:** Empty content.
- **Dependencies:** Typically optional for cache parsing; mostly presence/path compatibility.
- **Integration role:** Ensures fixture mirrors real sysfs tree shape, even with no payload.
- **Risks:** Parsers that incorrectly require non-empty content could fail on valid-empty fixtures.
- **Study note:** Empty here likely intentional for minimal deterministic test data.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu26/cache/index2/ways_of_associativity`
- **Purpose:** Associativity parameter for cache geometry.
- **Important config:** `8` ways.
- **Dependencies:** Combines with sets, line size, and partition to define total size.
- **Integration role:** Supports parser’s geometry reconstruction and consistency checks.
- **Risks:** Wrong associativity distorts computed capacity and can mask fixture errors.
- **Study note:** `8-way` plus other parameters matches declared `1024K` size.

