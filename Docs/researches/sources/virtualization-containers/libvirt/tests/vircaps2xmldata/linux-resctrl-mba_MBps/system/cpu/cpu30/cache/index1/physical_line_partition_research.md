# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/cache/index1/physical_line_partition

Source group: `group-030698-67a89f3ac357`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size`  
- **Purpose:** Fixture value for sysfs cache line size of `cpu30/cache/index1`.  
- **Key value:** `64` (bytes).  
- **Integration role:** Used with `number_of_sets`, `ways_of_associativity`, and `physical_line_partition` to validate cache-capacity math in capability parsing.  
- **Risk/study note:** Unit is implicit in sysfs; parser/tests must treat it as bytes, not bits.

### `id`  
- **Purpose:** Cache instance identifier for this cache index entry.  
- **Key value:** `10`.  
- **Integration role:** Distinguishes this cache object from other per-CPU cache objects during topology/caps conversion.  
- **Risk/study note:** `id` is not the same as `index1`; code must not conflate directory index with cache ID.

### `level`  
- **Purpose:** Declares cache hierarchy level.  
- **Key value:** `1` (L1).  
- **Integration role:** Helps libvirt test logic map cache characteristics into structured CPU capability XML.  
- **Risk/study note:** Level alone does not imply data vs instruction; must combine with `type`.

### `number_of_sets`  
- **Purpose:** Defines cache set count.  
- **Key value:** `64`.  
- **Integration role:** Participates in size derivation checks for fixture consistency.  
- **Risk/study note:** Parsing as integer is straightforward, but wrong unit assumptions elsewhere can break computed size.

### `physical_line_partition`  
- **Purpose:** Partition factor in cache size characteristics.  
- **Key value:** `1`.  
- **Integration role:** Used in full cache-size equation from sysfs fields.  
- **Risk/study note:** Often `1`; parsers should still keep it as a multiplicative term, not ignore it.

### `shared_cpu_list`  
- **Purpose:** Human-readable CPU sharing topology for this cache.  
- **Key value:** `6,30`.  
- **Integration role:** Indicates L1I cache is shared by CPUs 6 and 30 in this fixture topology.  
- **Risk/study note:** List-format parsing must support comma-separated CPU IDs/ranges across fixtures.

### `shared_cpu_map`  
- **Purpose:** Bitmask form of cache-sharing CPU topology.  
- **Key value:** `0000,40000040`.  
- **Integration role:** Machine-readable counterpart to `shared_cpu_list`; useful for cross-checking parser behavior.  
- **Risk/study note:** Hex group/endian interpretation is error-prone; keep parsing consistent with kernel sysfs conventions.

### `size`  
- **Purpose:** Reported cache capacity string.  
- **Key value:** `32K`.  
- **Integration role:** Expected to match derived size from other numeric fields (`64 sets * 64 line * 8 ways * 1 = 32768 bytes`).  
- **Risk/study note:** Contains unit suffix; parser must handle `K` properly and avoid decimal/binary confusion in tests.

### `type`  
- **Purpose:** Cache functional type marker.  
- **Key value:** `Instruction`.  
- **Integration role:** Combined with `level=1` identifies this as L1 instruction cache (L1I) in capability output.  
- **Risk/study note:** String matching should be robust to exact kernel-provided tokens/casing in fixtures.

### `uevent`  
- **Purpose:** Placeholder for sysfs uevent metadata in this fixture.  
- **Key value:** empty content.  
- **Integration role:** Verifies parser/test path handles absent optional metadata without failure.  
- **Risk/study note:** Empty file handling must not be treated as missing-file error.

### `ways_of_associativity`  
- **Purpose:** Cache associativity descriptor.  
- **Key value:** `8`.  
- **Integration role:** Part of cache geometry and size consistency checks in `vircaps2xmldata` test data.  
- **Risk/study note:** Must be parsed numerically; special kernel values seen elsewhere (e.g., fully associative markers) should be handled in general parser logic.

