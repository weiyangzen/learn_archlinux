# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/cache/index3/physical_line_partition

Source group: `group-030595-13e6a0f20d0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu17/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for sysfs L3 cache line size (`coherency_line_size`) used by libvirt `vircaps2xml` test input.
- **Important config/symbols:** `64` (bytes per cache line).
- **Dependencies:** Interpreted alongside `number_of_sets`, `ways_of_associativity`, and `size` for cache geometry consistency.
- **Integration role:** Helps libvirt derive/cache-report CPU cache characteristics in generated capabilities XML.
- **Risks:** Unit assumptions (bytes vs bits) can break derived size checks.
- **Study notes:** Value is typical for x86_64 LLC lines.

### FILE: `.../cpu17/cache/index3/id`
- **Purpose:** Cache instance identifier for this cache index entry.
- **Important config/symbols:** `1` (`id` value).
- **Dependencies:** Meaningful only in combination with `level`/`type` and sibling cache entries.
- **Integration role:** Distinguishes shared cache objects when mapping topology.
- **Risks:** Parsers may over-assume global uniqueness of `id`.
- **Study notes:** In sysfs, `id` can repeat across CPUs sharing the same LLC.

### FILE: `.../cpu17/cache/index3/level`
- **Purpose:** Declares cache hierarchy level for this entry.
- **Important config/symbols:** `3` (L3 / last-level cache in this fixture).
- **Dependencies:** Must align with `type=Unified` and shared CPU mask/list fields.
- **Integration role:** Drives how libvirt classifies and emits cache tiers.
- **Risks:** Misread as zero-based index instead of architectural level.
- **Study notes:** `index3` path name is not itself the cache level; this file is authoritative.

### FILE: `.../cpu17/cache/index3/number_of_sets`
- **Purpose:** Defines set count for cache geometry.
- **Important config/symbols:** `32768` sets.
- **Dependencies:** Combined with line size, partition, and associativity to validate total cache size.
- **Integration role:** Used for detailed cache parameter reporting/verification in tests.
- **Risks:** Integer parsing/overflow bugs in tooling that computes bytes.
- **Study notes:** `32768 * 64 * 1 * 15` matches the provided `30720K` size.

### FILE: `.../cpu17/cache/index3/physical_line_partition`
- **Purpose:** Partition factor in cache size geometry equation.
- **Important config/symbols:** `1` partition.
- **Dependencies:** Multiplies with sets, line size, and ways for total size.
- **Integration role:** Keeps fixture faithful to Linux sysfs cache schema.
- **Risks:** Some consumers ignore this field; future non-`1` fixtures could expose bugs.
- **Study notes:** Here it is neutral but still structurally important.

### FILE: `.../cpu17/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important config/symbols:** `1,3,5,...,47` (odd-numbered logical CPUs).
- **Dependencies:** Should correspond to `shared_cpu_map` bitmask.
- **Integration role:** Validates libvirt’s parsing of shared-cache topology sets.
- **Risks:** Range/list parsing edge cases; assumptions about contiguous CPU IDs fail here.
- **Study notes:** Pattern suggests one SMT/thread class or one NUMA/socket slice.

### FILE: `.../cpu17/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important config/symbols:** `aaaa,aaaaaaaa` (hex cpumask chunks).
- **Dependencies:** Must be semantically equivalent to `shared_cpu_list`.
- **Integration role:** Exercises mask parser path distinct from list parser.
- **Risks:** Endianness/chunk-order mistakes and comma-chunk width handling bugs.
- **Study notes:** Hex `a` pattern corresponds to alternating bits, consistent with odd CPU IDs.

### FILE: `.../cpu17/cache/index3/size`
- **Purpose:** Reported total cache capacity.
- **Important config/symbols:** `30720K` (KiB-style sysfs suffix form).
- **Dependencies:** Should match computed geometry fields.
- **Integration role:** User-visible cache size value likely propagated to capabilities output.
- **Risks:** `K` suffix parsing ambiguity (KB vs KiB) across code paths.
- **Study notes:** Numerically consistent with geometry-derived ~30 MiB LLC.

### FILE: `.../cpu17/cache/index3/type`
- **Purpose:** Cache type classification.
- **Important config/symbols:** `Unified`.
- **Dependencies:** Interacts with `level=3` and topology sharing info.
- **Integration role:** Affects XML attributes describing instruction/data sharing model.
- **Risks:** String-enum mapping issues if parser expects exact case/known set.
- **Study notes:** Unified LLC is common; still useful for enum coverage in tests.

### FILE: `.../cpu17/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent content in fixture tree.
- **Important config/symbols:** Empty content.
- **Dependencies:** None functionally for cache geometry; presence may matter for directory completeness.
- **Integration role:** Ensures test input mirrors real sysfs layout, including empty nodes.
- **Risks:** Consumers that assume non-empty files may mis-handle this.
- **Study notes:** Empty-file handling is a worthwhile parser robustness check.

### FILE: `.../cpu17/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity (ways) in geometry.
- **Important config/symbols:** `15` ways.
- **Dependencies:** Multiplies with sets/line/partition and should match `size`.
- **Integration role:** Contributes to detailed cache characteristic extraction in `vircaps2xml` tests.
- **Risks:** Non-power-of-two associativity may expose assumptions in downstream logic.
- **Study notes:** With other fields, confirms internally consistent 30 MiB LLC fixture.

