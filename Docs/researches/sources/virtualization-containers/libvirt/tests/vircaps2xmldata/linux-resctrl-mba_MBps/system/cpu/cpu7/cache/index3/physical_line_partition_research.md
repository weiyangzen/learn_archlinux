# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu7/cache/index3/physical_line_partition

Source group: `group-030847-f2352205d8ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu7/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache attribute used by libvirt `vircaps2xml` tests.
- **Key config/symbol:** `64` bytes cache line size for CPU7 L3 cache.
- **Dependencies & integration:** Interpreted together with `number_of_sets`, `ways_of_associativity`, and `size` to validate cache geometry parsing.
- **Risks/study notes:** If line size mismatches other geometry fields, capability XML generation could diverge from expected test output.

### FILE: `.../cpu7/cache/index3/id`
- **Purpose:** Cache instance identifier in the synthetic sysfs tree.
- **Key config/symbol:** `1` (cache ID, typically shared cache slice/group identifier).
- **Dependencies & integration:** Should align with `shared_cpu_list`/`shared_cpu_map` semantics for which CPUs share this cache.
- **Risks/study notes:** Ambiguity across architectures; parser should treat ID as topology metadata, not a globally unique CPU cache index.

### FILE: `.../cpu7/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Key config/symbol:** `3` => L3 cache.
- **Dependencies & integration:** Drives XML cache-level reporting and how resctrl-related capabilities are contextualized.
- **Risks/study notes:** Wrong level would misclassify cache in capabilities output and break topology-sensitive tests.

### FILE: `.../cpu7/cache/index3/number_of_sets`
- **Purpose:** Cache geometry component for this index.
- **Key config/symbol:** `32768` sets.
- **Dependencies & integration:** Multiplies with line size and associativity to validate `size`.
- **Risks/study notes:** Geometry consistency check: `32768 * 15 * 64 = 31,457,280 bytes` (~`30720K`), so this fixture is internally coherent.

### FILE: `.../cpu7/cache/index3/physical_line_partition`
- **Purpose:** Sysfs field for physical partitioning factor per cache line.
- **Key config/symbol:** `1` (no extra partition multiplier).
- **Dependencies & integration:** Included in cache size/shape interpretation on kernels exposing this attribute.
- **Risks/study notes:** Often constant, easy to ignore; parser regressions can happen if code assumes file absent/present behavior differently.

### FILE: `.../cpu7/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Key config/symbol:** Odd CPUs `1..47` (step 2), indicating a shared LLC domain spanning many logical CPUs.
- **Dependencies & integration:** Must correspond to `shared_cpu_map`; used by topology/capability code for cache sharing relationships.
- **Risks/study notes:** List parsing edge cases (ranges vs explicit lists) are important; here explicit enumeration stresses parser robustness.

### FILE: `.../cpu7/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Key config/symbol:** `aaaa,aaaaaaaa` (hex cpumask chunks).
- **Dependencies & integration:** Should encode the same CPU set as `shared_cpu_list`; low-level parsers may prefer this field.
- **Risks/study notes:** Cpumask chunk ordering/endianness is a common bug source; tests like this help catch formatting/interpretation mistakes.

### FILE: `.../cpu7/cache/index3/size`
- **Purpose:** Total cache capacity string as exposed by sysfs.
- **Key config/symbol:** `30720K` (~30 MiB).
- **Dependencies & integration:** Cross-validates with sets/ways/line size; emitted into host capabilities XML.
- **Risks/study notes:** Unit parsing (`K` vs KiB assumptions) can introduce off-by-factor errors if conversion logic is inconsistent.

### FILE: `.../cpu7/cache/index3/type`
- **Purpose:** Cache usage classification.
- **Key config/symbol:** `Unified` (instruction+data).
- **Dependencies & integration:** Affects cache type reporting in generated capabilities.
- **Risks/study notes:** Type normalization differences (`Unified`/`Data`/`Instruction`) can cause expected-XML mismatches.

### FILE: `.../cpu7/cache/index3/uevent`
- **Purpose:** Placeholder sysfs uevent file in fixture.
- **Key config/symbol:** Empty content.
- **Dependencies & integration:** Usually irrelevant for cache geometry parsing; included for filesystem realism.
- **Risks/study notes:** Parsers must tolerate empty/non-informative files and avoid treating this as missing-data failure.

### FILE: `.../cpu7/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity metadata.
- **Key config/symbol:** `15` ways.
- **Dependencies & integration:** Combined with `number_of_sets` and `coherency_line_size` to derive `size`.
- **Risks/study notes:** Non-power-of-two associativity (15) is realistic on some platforms and useful for catching assumptions in parser/math logic.

