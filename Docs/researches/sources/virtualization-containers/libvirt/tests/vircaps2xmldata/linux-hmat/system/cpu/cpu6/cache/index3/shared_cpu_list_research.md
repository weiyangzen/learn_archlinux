# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu6/cache/index3/shared_cpu_list

Source group: `group-030008-0415352c6cf4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu6/cache/index3/id`
- **Purpose:** Fixture value for cache identifier of `cpu6` cache `index3` in libvirt’s `vircaps2xml` HMAT test dataset.
- **Important symbol/config:** Raw numeric ID `6`.
- **Dependencies:** Interpreted together with sibling cache attributes (`level`, `type`, `size`, `shared_cpu_list`) under the same `index3` directory.
- **Integration role:** Helps test cache object identity/mapping when libvirt parses sysfs-like CPU cache topology into capabilities XML.
- **Risks:** If `id` is inconsistent with other CPUs or cache-sharing data, tests may encode an invalid topology and hide parser issues.
- **Study notes:** Compare with other `cpu*/cache/index*/id` fixtures to verify numbering scheme (per-CPU vs globally reused IDs).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu6/cache/index3/level`
- **Purpose:** Encodes cache hierarchy level for this fixture cache entry.
- **Important symbol/config:** `3` (L3 cache).
- **Dependencies:** Must align with `type=Unified`, large `size`, and sharing scope to represent plausible LLC behavior.
- **Integration role:** Drives XML fields related to cache level during capability generation.
- **Risks:** Wrong level can distort topology semantics (e.g., L2 vs L3) and invalidate HMAT/cache-distance expectations.
- **Study notes:** Check whether other CPUs expose the same `index3/level=3` for shared LLC consistency.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu6/cache/index3/shared_cpu_list`
- **Purpose:** Declares which logical CPUs share this cache.
- **Important symbol/config:** `6` (only CPU 6 listed).
- **Dependencies:** Should be consistent with cache `id`, and corresponding entries for other CPUs if cache is actually shared.
- **Integration role:** Used by parser logic that builds cache-sharing groups in capabilities XML.
- **Risks:** Single-CPU list on an L3 cache may be intentional for fixture minimalism, but can also indicate unrealistic topology; mismatch across CPUs is a common fixture error source.
- **Study notes:** Validate reciprocal sharing in other CPU directories (if CPU 6 cache is shared, peers should reference same cache identity/list).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu6/cache/index3/size`
- **Purpose:** Provides cache capacity for this cache level fixture.
- **Important symbol/config:** `16384K` (16 MiB).
- **Dependencies:** Parsed along with `level/type`; unit suffix (`K`) depends on parser handling of Linux sysfs-style cache size strings.
- **Integration role:** Feeds numeric cache size fields in generated capabilities XML.
- **Risks:** Unit parsing bugs (`K` handling, KiB vs KB assumptions) can produce silent size misreporting.
- **Study notes:** Confirm test expectations include normalized byte/KiB value and compare with sibling cache sizes for realism.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu6/cache/index3/type`
- **Purpose:** Specifies cache kind for this fixture cache entry.
- **Important symbol/config:** `Unified` (combined instruction+data cache).
- **Dependencies:** Should align with level/size and parsing rules for sysfs cache `type` tokens.
- **Integration role:** Influences XML cache-type classification produced by `vircaps2xml` tests.
- **Risks:** Token mismatch/case-sensitivity issues (`Unified` vs expected enum strings) can cause parser divergence.
- **Study notes:** Cross-check accepted cache type vocabulary in libvirt parsing code/tests (`Data`, `Instruction`, `Unified`) to ensure fixture-token compatibility.

