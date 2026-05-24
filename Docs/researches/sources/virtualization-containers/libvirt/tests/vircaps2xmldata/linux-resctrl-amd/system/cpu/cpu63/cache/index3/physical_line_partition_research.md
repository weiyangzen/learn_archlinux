# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index3/physical_line_partition

Source group: `group-030477-a2faa3cb80e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index3/coherency_line_size`
- **Purpose:** Fixture for Linux cache sysfs realism (`64` bytes line size) for `cpu63/index3`.
- **Important symbols/config:** Value matches LLC geometry with sibling files (`sets=16384`, `ways=16`, `partition=1`).
- **Dependencies:** Semantically tied to `number_of_sets`, `ways_of_associativity`, `physical_line_partition`, and `size`.
- **Integration role:** In this libvirt test path, this file is present but not read by `virCapabilitiesInitCaches` (which consumes `id/level/type/size/shared_cpu_list`).
- **Risks:** If future parsing starts using this field, malformed/non-numeric data could change cache-size derivation behavior.
- **Study notes:** `64 * 16384 * 16 * 1 = 16 MiB`, consistent with `size=16384K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index3/id`
- **Purpose:** Cache bank identifier (`10`) for this L3 slice.
- **Important symbols/config:** Used as `bank->id`; key for cache-bank identity and resctrl control lookup.
- **Dependencies:** Must align with `level=3`, `size=16384K`, and resctrl fixture data keyed by cache ID.
- **Integration role:** Directly contributes to generated capabilities XML bank `id='10'`.
- **Risks:** Missing `id` causes this cache entry to be skipped; wrong `id` can mis-associate resctrl controls.
- **Study notes:** In expected XML this maps to L3 bank covering `cpus='28-31,60-63'`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index3/level`
- **Purpose:** Cache hierarchy level (`3` = LLC).
- **Important symbols/config:** Read as unsigned int; also filtered by minimum level threshold in cache init.
- **Dependencies:** Combined with `id` and `size` for `virResctrlInfoGetCache(...)`.
- **Integration role:** Drives XML `level='3'` and determines cache-monitor association scope.
- **Risks:** Parse failure here is high-impact (early read path returns error); inconsistent level can alter bank dedup/sorting behavior.
- **Study notes:** This fixture participates in the AMD LLC/resctrl-capable scenario.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index3/number_of_sets`
- **Purpose:** Sysfs cache geometry (`16384` sets).
- **Important symbols/config:** Consistent with 16 MiB LLC when combined with line size/ways/partition.
- **Dependencies:** Geometry-only companion to `coherency_line_size`, `ways_of_associativity`, `physical_line_partition`.
- **Integration role:** Not consumed by current libvirt cache-capability parser in this test path.
- **Risks:** Currently inert for this parser; could become relevant if cache geometry validation is added.
- **Study notes:** Useful for fixture fidelity versus real Linux `/sys/devices/system/cpu/.../cache`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index3/physical_line_partition`
- **Purpose:** Sysfs partition factor (`1`) in cache-size geometry.
- **Important symbols/config:** Indicates no extra physical partition multiplier beyond one line.
- **Dependencies:** Pairs with line size/sets/ways for derived capacity checks.
- **Integration role:** Present for completeness; not read by current libvirt capability extraction here.
- **Risks:** Low immediate risk; latent risk if future code assumes presence/validity.
- **Study notes:** Value `1` keeps computed size aligned with `16384K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index3/shared_cpu_list`
- **Purpose:** CPU-sharing topology string (`28-31,60-63`) for this cache instance.
- **Important symbols/config:** Parsed into bitmap (`bank->cpus`) and emitted into XML `cpus=...`.
- **Dependencies:** Must match core/thread topology fixture and correspond logically to `shared_cpu_map`.
- **Integration role:** One of the key consumed fields; affects cache-bank equality/dedup and final capabilities output.
- **Risks:** Missing field causes cache entry skip; malformed range formatting causes parse failure.
- **Study notes:** This is the canonical affinity representation used by libvirt in XML (not `shared_cpu_map`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPUs (`f0000000,f0000000`).
- **Important symbols/config:** Encodes same CPUs as list form across two 32-bit groups (for 0-63 CPUs).
- **Dependencies:** Should stay consistent with `shared_cpu_list`.
- **Integration role:** Not consumed in this code path; list form is the parsed source.
- **Risks:** Divergence from `shared_cpu_list` can confuse humans and future tooling, even if current parser ignores it.
- **Study notes:** Bits set for 28-31 and 60-63 match the list field exactly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index3/size`
- **Purpose:** Cache capacity (`16384K`).
- **Important symbols/config:** Parsed via scaled-int reader; normalizes to 16 MiB in capabilities XML.
- **Dependencies:** Used with `id`/`level` to query resctrl cache controls (`virResctrlInfoGetCache`).
- **Integration role:** Directly influences XML `size='16' unit='MiB'` and resctrl control association.
- **Risks:** Bad unit or non-numeric value fails parse; wrong size can break resctrl control matching.
- **Study notes:** Consistent with geometry files and expected AMD LLC bank size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index3/type`
- **Purpose:** Cache type (`Unified`).
- **Important symbols/config:** Mapped through kernel-type enum conversion (`virCacheKernelTypeFromString`).
- **Dependencies:** Must be a recognized kernel string; interacts with XML type formatting (`both`).
- **Integration role:** Consumed field; determines cache-bank type in capabilities output.
- **Risks:** Unknown type is fatal for this init path (internal error).
- **Study notes:** `Unified` in sysfs becomes `type='both'` in libvirt capabilities XML.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs `uevent` file (empty in fixture).
- **Important symbols/config:** Empty payload mirrors many static test fixtures.
- **Dependencies:** None in current parsing path.
- **Integration role:** Not used by cache/resctrl capability discovery.
- **Risks:** None for current tests; only realism/compatibility surface.
- **Study notes:** Safe to remain empty unless tests are extended to inspect uevents.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu63/cache/index3/ways_of_associativity`
- **Purpose:** Cache associativity (`16` ways).
- **Important symbols/config:** Part of hardware geometry consistency.
- **Dependencies:** Coherent with `line_size`, `sets`, `partition`, `size`.
- **Integration role:** Not consumed by current `virCapabilitiesInitCaches` path.
- **Risks:** Currently inert; future geometry validation could make this field behaviorally relevant.
- **Study notes:** Confirms this index3 LLC slice models a 16-way associative 16 MiB cache.

