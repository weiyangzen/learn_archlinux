# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu6/cache/index2/physical_line_partition

Source group: `group-030448-0cfba20348ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `.../cpu6/cache/index2/coherency_line_size`
- **Purpose:** Captures cache line size for CPU6 cache `index2`.
- **Important value:** `64` bytes.
- **Dependencies:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `size`.
- **Integration role:** Input to libvirt test fixture for cache topology serialization.
- **Risks:** Unit assumptions (bytes) must stay consistent in parser logic.
- **Study notes:** With this fixture, line size aligns with typical x86 cache modeling.

## `.../cpu6/cache/index2/id`
- **Purpose:** Kernel/sysfs cache identifier for this cache instance.
- **Important value:** `18`.
- **Dependencies:** Correlates this entry among sibling cache descriptors.
- **Integration role:** Helps preserve stable cache-node identity in generated capability XML.
- **Risks:** IDs can be platform/kernel-specific; tests should avoid over-generalizing semantics.
- **Study notes:** Treat as opaque identifier, not architectural level/type.

## `.../cpu6/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `2` (L2).
- **Dependencies:** Must align with `type`, `size`, and sharing fields.
- **Integration role:** Drives `<cache level='2'>`-style output expectations in capability conversion tests.
- **Risks:** Misread level mapping causes wrong topology in emitted XML.
- **Study notes:** This fixture models an L2 shared by SMT siblings.

## `.../cpu6/cache/index2/number_of_sets`
- **Purpose:** Number of cache sets.
- **Important value:** `2048`.
- **Dependencies:** Used with line size and associativity for capacity validation.
- **Integration role:** Enables structural cache math checks in parser/test expectations.
- **Risks:** String-to-int parsing errors can silently skew computed cache capacity.
- **Study notes:** `2048 * 64 * 8 * 1 = 1,048,576` bytes (matches `1024K`).

## `.../cpu6/cache/index2/physical_line_partition`
- **Purpose:** Physical partitions per line.
- **Important value:** `1`.
- **Dependencies:** Participates in effective cache-size computation.
- **Integration role:** Completes sysfs cache geometry fields for realistic fixture fidelity.
- **Risks:** Ignoring this field is usually harmless here (`1`) but can break other architectures.
- **Study notes:** Neutral factor in this dataset.

## `.../cpu6/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `6,38`.
- **Dependencies:** Should match `shared_cpu_map`.
- **Integration role:** Used to model cache sharing/topology in capability output.
- **Risks:** Inconsistency vs bitmap can indicate fixture corruption or parser bug.
- **Study notes:** Suggests two logical CPUs share this L2 (likely SMT pair).

## `.../cpu6/cache/index2/shared_cpu_map`
- **Purpose:** Bitmap form of CPUs sharing this cache.
- **Important value:** `00000040,00000040`.
- **Dependencies:** Must represent same CPUs as `shared_cpu_list`.
- **Integration role:** Validates parser handling of cpumap encoding formats.
- **Risks:** Endianness/word-order mistakes are common when decoding kernel CPU maps.
- **Study notes:** Consistent with CPUs `6` and `38` set in two 32-bit segments.

## `.../cpu6/cache/index2/size`
- **Purpose:** Advertised cache capacity.
- **Important value:** `1024K`.
- **Dependencies:** Should agree with sets/ways/line/partition geometry.
- **Integration role:** Primary size field reflected in libvirt capabilities test output.
- **Risks:** `K` unit parsing (KiB vs KB) can produce off-by-factor issues if mishandled.
- **Study notes:** Geometry cross-check indicates 1 MiB exact.

## `.../cpu6/cache/index2/type`
- **Purpose:** Cache type classification.
- **Important value:** `Unified`.
- **Dependencies:** Interpreted alongside `level`.
- **Integration role:** Influences emitted cache-type metadata in capabilities XML.
- **Risks:** Incorrect enum mapping (`Unified` vs instruction/data split) alters guest capability view.
- **Study notes:** L2 unified is typical on modern AMD/x86 cores.

## `.../cpu6/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata.
- **Important value:** empty.
- **Dependencies:** Usually none for cache topology parsing.
- **Integration role:** Presence mirrors real sysfs tree completeness in fixture snapshots.
- **Risks:** Parsers assuming non-empty content could fail unexpectedly.
- **Study notes:** Empty file should be treated as valid/no-op input.

## `.../cpu6/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity count.
- **Important value:** `8`.
- **Dependencies:** Combines with sets and line size for capacity checks.
- **Integration role:** Supports accurate cache geometry representation in tests.
- **Risks:** Parsing as signed/invalid numeric type can break derived computations.
- **Study notes:** Confirms an 8-way L2; consistent with the `1024K` fixture.

