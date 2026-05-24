# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu1/cache/index3/shared_cpu_list

Source group: `group-029913-a870acec9e43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cpu1/cache/index3/id`
- **Purpose**: Captures the cache `id` sysfs attribute for CPU1 cache index3 in a libvirt test fixture.
- **Important symbol/config**: Value is `1` (cache identifier used by kernel topology reporting).
- **Dependencies**: Consumed with sibling cache attributes (`level`, `type`, `size`, `shared_cpu_list`) to reconstruct cache topology.
- **Integration role**: Helps `vircaps2xml` test data map this cache instance consistently when generating capability XML.
- **Risks**: `id` semantics can vary by kernel/platform; hardcoded fixtures may drift from real hardware behavior.
- **Study notes**: Treat `id` as a grouping key, not a performance metric.

### `cpu1/cache/index3/level`
- **Purpose**: Stores cache hierarchy level for this cache entry.
- **Important symbol/config**: Value is `3` (L3 cache).
- **Dependencies**: Interpreted alongside `type=Unified` and `size=16384K`.
- **Integration role**: Drives expected XML cache-level labeling in HMAT/topology-related test outputs.
- **Risks**: Assumes Linux sysfs level numbering remains stable; incorrect level would misclassify cache in generated XML.
- **Study notes**: `index3` is not itself the level; `level` file is authoritative.

### `cpu1/cache/index3/shared_cpu_list`
- **Purpose**: Encodes which logical CPUs share this cache.
- **Important symbol/config**: Value is `1` (only CPU1 listed).
- **Dependencies**: Must be consistent with sibling CPU cache entries for topology coherence.
- **Integration role**: Affects whether libvirt models this cache as private vs shared in capabilities.
- **Risks**: Minimal fixture (`1`) may not cover multi-CPU shared-L3 cases; test scope may miss cross-core sharing logic.
- **Study notes**: Useful edge case: L3 marked with single-CPU sharing can validate parser flexibility.

### `cpu1/cache/index3/size`
- **Purpose**: Provides cache capacity for this cache entry.
- **Important symbol/config**: Value is `16384K` (16 MiB, kernel-style unit string).
- **Dependencies**: Parsing depends on size-unit handling (`K` suffix) in capability conversion code.
- **Integration role**: Validates size normalization/serialization into XML output fields.
- **Risks**: Unit parsing bugs (`K` vs KiB assumptions) can produce silent scaling errors.
- **Study notes**: Keep an eye on whether tests assert raw string preservation or normalized numeric bytes.

### `cpu1/cache/index3/type`
- **Purpose**: Declares cache type classification.
- **Important symbol/config**: Value is `Unified` (combined instruction/data cache).
- **Dependencies**: Interacts with `level` and `size` to form complete cache descriptor.
- **Integration role**: Influences XML type tags and downstream topology interpretation.
- **Risks**: Limited enum coverage in fixtures can miss handling for `Instruction`/`Data`-only cache types.
- **Study notes**: Verify parser is case-sensitive/insensitive as Linux sysfs commonly uses capitalized canonical strings.

