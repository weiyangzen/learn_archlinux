# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index2/shared_cpu_list

Source group: `group-029864-e47b8f331f60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index2/id`
- **Purpose**: Test-fixture value for Linux sysfs cache `id` at `cpu0/cache/index2`.
- **Important symbol/config**: `0` (cache identifier exposed by kernel).
- **Dependencies**: Consumed with sibling cache attributes (`level`, `type`, `size`, sharing fields) by libvirt test input parsing.
- **Integration role**: Helps represent one concrete cache instance in `vircaps2xml` cache-topology conversion tests.
- **Risks**: `id` semantics can vary by kernel/arch; overfitting tests to fixed numeric IDs may reduce portability.
- **Study notes**: Treat `id` as fixture data, not globally stable identity across hosts.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index2/level`
- **Purpose**: Encodes cache hierarchy level for this fixture entry.
- **Important symbol/config**: `2` (L2 cache).
- **Dependencies**: Interpreted alongside `type=Unified` and `size=256K` to form cache capability XML.
- **Integration role**: Verifies libvirt maps sysfs `level` into correct XML cache level output.
- **Risks**: Different CPUs may expose different index ordering; tests assuming `index2 => L2` can be host-model specific.
- **Study notes**: In this fixture, `index2` corresponds to L2 for `cpu0`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index2/shared_cpu_list`
- **Purpose**: Human-readable CPU-sharing set for this cache.
- **Important symbol/config**: `0-1` (cache shared by logical CPUs 0 and 1).
- **Dependencies**: Should align with `shared_cpu_map` bitmask and overall CPU topology fixture.
- **Integration role**: Tests parser behavior for range-style CPU list formatting.
- **Risks**: Parser bugs around ranges/comma lists; mismatch with map value can create ambiguous expected output.
- **Study notes**: Useful cross-check: list `0-1` should equal map `03` in sibling file.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index2/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Important symbol/config**: `03` (hex mask for CPUs 0 and 1).
- **Dependencies**: Kernel sysfs formatting conventions (hex string width/order) and consistency with `shared_cpu_list`.
- **Integration role**: Ensures libvirt handles map-form topology data, not only list-form.
- **Risks**: Endianness/bit-order interpretation mistakes; width/padding differences across kernels can break strict expectations.
- **Study notes**: Here it matches `shared_cpu_list=0-1`, indicating a two-thread shared cache slice.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index2/size`
- **Purpose**: Cache capacity fixture input.
- **Important symbol/config**: `256K`.
- **Dependencies**: Unit parsing logic (`K`, `M`, etc.) in libvirt’s sysfs ingestion path.
- **Integration role**: Validates conversion of textual sysfs size into normalized capability representation.
- **Risks**: Unit parsing edge cases (`KiB` vs `K`, spacing, lowercase) and integer conversion boundaries.
- **Study notes**: Keep fixture comparison strict on normalized value, not only raw string.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index2/type`
- **Purpose**: Declares cache function class.
- **Important symbol/config**: `Unified` (combined instruction+data cache).
- **Dependencies**: Enum/string mapping logic in libvirt capability generation.
- **Integration role**: Confirms correct XML emission for unified cache type versus instruction/data-only variants.
- **Risks**: Case-sensitivity and unexpected kernel strings could cause mapping failures.
- **Study notes**: Combined with `level=2`, this fixture models a shared unified L2 cache for CPUs `0-1`.

