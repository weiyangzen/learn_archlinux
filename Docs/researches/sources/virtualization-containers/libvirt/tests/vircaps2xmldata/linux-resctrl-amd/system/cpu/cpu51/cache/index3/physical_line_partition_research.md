# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu51/cache/index3/physical_line_partition

Source group: `group-030386-d1f4b26fdf4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size` (`.../cpu51/cache/index3/coherency_line_size`)
- Purpose: Fixture value for sysfs cache line size of `cpu51` cache `index3`.
- Important value: `64` bytes.
- Dependencies: Parsed with other cache geometry fields (`number_of_sets`, `ways_of_associativity`, `physical_line_partition`) to validate/cache model.
- Integration role: Helps libvirt test conversion build accurate cache descriptors in `vircaps2xml`.
- Risks: Treating as non-bytes or string-only can break derived size checks.
- Study note: `64` aligns with common x86 L3 line size assumptions.

### `id` (`.../cpu51/cache/index3/id`)
- Purpose: Cache instance identifier in sysfs fixture.
- Important value: `8`.
- Dependencies: Interpreted with `shared_cpu_list/map` to group CPUs sharing the same cache.
- Integration role: Distinguishes cache objects when generating topology/capabilities XML.
- Risks: Assuming ID uniqueness scope incorrectly (global vs package-local) can mis-group caches.
- Study note: Keep parsing numeric and stable across sibling CPU directories in the fixture set.

### `level` (`.../cpu51/cache/index3/level`)
- Purpose: Cache hierarchy level marker.
- Important value: `3` (L3).
- Dependencies: Combined with `type` and size/geometry fields for cache classification.
- Integration role: Critical to map this entry to last-level cache in capability output.
- Risks: Off-by-one or string parsing errors can mislabel cache level in XML.
- Study note: `index3` is not the same thing as `level=3`; parser must trust file content.

### `number_of_sets` (`.../cpu51/cache/index3/number_of_sets`)
- Purpose: Cache set count for geometry.
- Important value: `16384`.
- Dependencies: Used with ways/line size/partition to derive total capacity.
- Integration role: Enables consistency checks and accurate cache metadata emission.
- Risks: Integer overflow/width issues in smaller types.
- Study note: With other fields, computes 16 MiB total (matches `size`).

### `physical_line_partition` (`.../cpu51/cache/index3/physical_line_partition`)
- Purpose: Sysfs cache geometry multiplier.
- Important value: `1`.
- Dependencies: Part of formula `sets * ways * line_size * partition`.
- Integration role: Needed for faithful reproduction of kernel-reported cache geometry.
- Risks: Ignoring this field works here (`1`) but may fail on systems where it differs.
- Study note: Even when `1`, keep it in model to avoid hardcoded assumptions.

### `shared_cpu_list` (`.../cpu51/cache/index3/shared_cpu_list`)
- Purpose: Human-readable CPU sharing mask for this cache.
- Important value: `16-19,48-51`.
- Dependencies: Should align with `shared_cpu_map`.
- Integration role: Drives cache-sharing topology in generated capabilities.
- Risks: Range parsing bugs or CPU index ordering assumptions.
- Study note: Indicates this cache is shared by 8 logical CPUs.

### `shared_cpu_map` (`.../cpu51/cache/index3/shared_cpu_map`)
- Purpose: Bitmask form of CPUs sharing this cache.
- Important value: `000f0000,000f0000`.
- Dependencies: Cross-validates `shared_cpu_list`; depends on kernel mask formatting rules.
- Integration role: Alternate machine-parsable topology source for tests.
- Risks: Comma-separated chunk width/endian interpretation mistakes.
- Study note: Map appears consistent with list (`16-19` and `48-51`).

### `size` (`.../cpu51/cache/index3/size`)
- Purpose: Reported cache capacity string.
- Important value: `16384K`.
- Dependencies: Must be interpreted with unit suffix and potentially validated against geometry fields.
- Integration role: User-visible cache size in capability XML.
- Risks: Unit parsing (`K` vs KiB assumptions) and string-to-number conversion errors.
- Study note: Geometry-derived size equals 16,777,216 bytes, matching `16384K` conventionally.

### `type` (`.../cpu51/cache/index3/type`)
- Purpose: Cache usage class.
- Important value: `Unified`.
- Dependencies: Interacts with `level` to characterize L3 behavior.
- Integration role: Affects XML cache type classification and guest capability reporting.
- Risks: Case-sensitive parsing or enum mismatch in conversion code.
- Study note: Unified L3 implies shared instruction/data cache at this level.

### `uevent` (`.../cpu51/cache/index3/uevent`)
- Purpose: Placeholder for sysfs uevent metadata.
- Important value: empty content.
- Dependencies: Parser must tolerate empty files.
- Integration role: Confirms test handling of optional/blank sysfs entries.
- Risks: Treating empty as missing/error could fail fixture ingestion.
- Study note: Good edge case for robust file-read logic.

### `ways_of_associativity` (`.../cpu51/cache/index3/ways_of_associativity`)
- Purpose: Cache associativity degree.
- Important value: `16`.
- Dependencies: Used with sets/line size/partition for size and topology reasoning.
- Integration role: Part of detailed cache description in test-generated capabilities.
- Risks: Special values (e.g., fully associative markers on other systems) must be handled generically.
- Study note: Here it is a regular numeric value and matches the reported 16 MiB L3 geometry.

