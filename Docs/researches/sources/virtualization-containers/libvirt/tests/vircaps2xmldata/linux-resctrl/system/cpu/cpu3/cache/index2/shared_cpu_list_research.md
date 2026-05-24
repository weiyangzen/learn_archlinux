# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index2/shared_cpu_list

Source group: `group-030928-694ab63da1c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index2/id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index2/id)
- **Purpose:** Fixture value for cache instance identifier in a fake/sysfs-like CPU cache tree used by `vircaps2xmldata` tests.
- **Important symbol/config:** `3` (cache ID).
- **Dependencies:** Interpreted together with sibling `index2/*` files (`level`, `type`, `size`, sharing metadata).
- **Integration role:** Helps libvirt test logic map cache topology entries deterministically when converting host capabilities to XML.
- **Risks:** If `id` conflicts with other cache entries in the fixture, tests may model impossible topology or hide parser bugs.
- **Study notes:** Check whether other CPUs reuse this cache `id` when sharing is expected.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index2/level](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index2/level)
- **Purpose:** Declares cache hierarchy depth for this cache node.
- **Important symbol/config:** `2` (L2).
- **Dependencies:** Must align with `size` and `type` realism and with other `index*` levels under `cpu3/cache`.
- **Integration role:** Drives capability XML fields that describe cache levels (L1/L2/L3 distinction).
- **Risks:** Wrong level can invalidate topology assumptions in tests, especially scheduling/resource-control logic.
- **Study notes:** Compare `index0/index1/index2` level progression for consistency.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index2/shared_cpu_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index2/shared_cpu_list)
- **Purpose:** Human-readable CPU list that shares this cache.
- **Important symbol/config:** `3` (only CPU3 shares this cache).
- **Dependencies:** Must match `shared_cpu_map` bitmask semantics.
- **Integration role:** Used by test parsing paths that normalize cpulists into topology relationships.
- **Risks:** List/map mismatch can produce ambiguous expected outputs and brittle tests.
- **Study notes:** Verify parser handling for single CPU vs ranges (e.g., `0-3`) elsewhere in fixture data.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index2/shared_cpu_map](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index2/shared_cpu_map)
- **Purpose:** Bitmask form of cache-sharing CPUs.
- **Important symbol/config:** `008` (hex-style mask selecting CPU3).
- **Dependencies:** Must be semantically equivalent to `shared_cpu_list=3`; depends on parser expectations for width/format.
- **Integration role:** Exercises libvirt code paths that parse cpumaps rather than cpulists.
- **Risks:** Formatting edge cases (`008` vs `8`, comma-separated masks on larger systems) can cause parse divergence.
- **Study notes:** Confirm whether tests intentionally include leading zeros to validate normalization.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index2/size](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index2/size)
- **Purpose:** Reports cache capacity for this level.
- **Important symbol/config:** `256K`.
- **Dependencies:** Interacts with `level=2` and `type=Unified` to represent plausible per-core L2 cache.
- **Integration role:** Validates size-unit parsing and XML emission of cache capacity.
- **Risks:** Unit parsing bugs (`K`/`M`) or integer conversion issues could surface if fixture values vary.
- **Study notes:** Compare with other cache sizes in dataset to ensure scaling logic is covered.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index2/type](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu3/cache/index2/type)
- **Purpose:** Identifies cache function class.
- **Important symbol/config:** `Unified` (combined instruction/data cache).
- **Dependencies:** Should be interpreted alongside `level` and possibly sibling indexes that may be `Data`/`Instruction`.
- **Integration role:** Feeds capability classification in generated XML and affects topology semantics.
- **Risks:** Unexpected capitalization or alternate strings could break strict enum parsing in tests/code.
- **Study notes:** Check whether fixture set includes multiple `type` variants to cover parser branches.

