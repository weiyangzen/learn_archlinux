# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/cache/index2/physical_line_partition

Source group: `group-030734-3efb7228a7b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `.../cpu35/cache/index2/coherency_line_size`
- **Purpose:** Captures cache line size for CPU35 cache `index2` in fixture sysfs.
- **Important symbols/config:** `64` (bytes), typically used in cache geometry calculations.
- **Dependencies:** Consumed with `number_of_sets`, `ways_of_associativity`, and `size` for consistency checks.
- **Integration role:** Helps libvirt test code emulate host cache topology when generating capabilities XML.
- **Risks:** Unit assumptions (bytes vs other units) can break derived-size validation.
- **Study notes:** Cross-check: `sets * ways * line_size` should match `size` (it does: `2048*16*64 = 2 MiB`).

## FILE: `.../cpu35/cache/index2/id`
- **Purpose:** Provides kernel cache ID for this cache instance.
- **Important symbols/config:** `74` (opaque identifier, kernel-assigned).
- **Dependencies:** Paired with `level`/`type`/sharing fields to distinguish cache objects.
- **Integration role:** Supports stable cache-node identity in parser output/tests.
- **Risks:** ID values are platform-specific; tests must treat as fixture data, not universal meaning.
- **Study notes:** Useful mainly for uniqueness, not for capacity or policy semantics.

## FILE: `.../cpu35/cache/index2/level`
- **Purpose:** Defines cache hierarchy level.
- **Important symbols/config:** `2` => L2 cache.
- **Dependencies:** Interpreted alongside `type=Unified` and `size=2048K`.
- **Integration role:** Drives XML hierarchy placement (L1/L2/L3 modeling).
- **Risks:** Mislabeling level causes incorrect topology representation.
- **Study notes:** Confirms `index2` here maps to L2 for this CPU fixture.

## FILE: `.../cpu35/cache/index2/number_of_sets`
- **Purpose:** Supplies set count for cache geometry.
- **Important symbols/config:** `2048` sets.
- **Dependencies:** Combined with line size and associativity for derived capacity.
- **Integration role:** Enables geometry-based validation in tests/parsers.
- **Risks:** Parsing as string without numeric normalization can hide arithmetic mismatch.
- **Study notes:** Works cleanly with provided `ways` and `line_size` to yield 2 MiB.

## FILE: `.../cpu35/cache/index2/physical_line_partition`
- **Purpose:** Exposes physical line partitioning factor from sysfs.
- **Important symbols/config:** `1` (no extra partition multiplier effect).
- **Dependencies:** Part of kernel cache schema; may affect effective geometry formulas.
- **Integration role:** Completeness of cache metadata in fixture.
- **Risks:** Some codepaths ignore this field; divergence across kernels possible.
- **Study notes:** With value `1`, it is neutral in capacity computations.

## FILE: `.../cpu35/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPUs sharing this cache.
- **Important symbols/config:** `11,35`.
- **Dependencies:** Should match `shared_cpu_map` bitmask representation.
- **Integration role:** Critical for thread/core cache-sharing topology in capabilities XML.
- **Risks:** List/map mismatch can create inconsistent NUMA/cache sharing output.
- **Study notes:** Indicates this L2 is shared by two logical CPUs in the fixture.

## FILE: `.../cpu35/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing cache.
- **Important symbols/config:** `0008,00000800`.
- **Dependencies:** Alternate encoding of `shared_cpu_list`; parser must handle grouped hex masks.
- **Integration role:** Tests robustness of CPU mask parsing/normalization.
- **Risks:** Endianness/chunk-order interpretation bugs are common in mask parsing.
- **Study notes:** Should decode to the same CPUs as list (`11` and `35`) in this fixture.

## FILE: `.../cpu35/cache/index2/size`
- **Purpose:** Declares cache capacity.
- **Important symbols/config:** `2048K` (2 MiB).
- **Dependencies:** Should agree with geometry fields (`sets`, `ways`, `line_size`).
- **Integration role:** Primary capacity value emitted/validated in capabilities output.
- **Risks:** Unit parsing (`K` vs KiB) must be consistent across codepaths.
- **Study notes:** Geometry check aligns exactly with declared size.

## FILE: `.../cpu35/cache/index2/type`
- **Purpose:** Describes cache data/instruction behavior.
- **Important symbols/config:** `Unified`.
- **Dependencies:** Interacts with `level` to classify cache node semantics.
- **Integration role:** Affects XML attributes for cache type and scheduler/placement interpretation.
- **Risks:** Enum/string mapping errors can misreport cache as data/instruction-only.
- **Study notes:** Unified L2 is typical and consistent with shared multi-CPU entry.

## FILE: `.../cpu35/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs snapshot.
- **Important symbols/config:** Empty content.
- **Dependencies:** Usually optional for this parsing context.
- **Integration role:** Ensures fixture mirrors real directory shape even when file has no useful payload.
- **Risks:** Parsers that assume non-empty text may fail on valid empty files.
- **Study notes:** Treat as ignorable/optional input in research and test logic.

## FILE: `.../cpu35/cache/index2/ways_of_associativity`
- **Purpose:** Provides associativity (ways) for cache geometry.
- **Important symbols/config:** `16` ways.
- **Dependencies:** Used with sets and line size for derived capacity.
- **Integration role:** Important for complete cache topology fidelity in generated XML.
- **Risks:** Wrong integer handling can silently skew computed cache properties.
- **Study notes:** Confirms a 16-way, 2 MiB L2 when combined with other fields.

