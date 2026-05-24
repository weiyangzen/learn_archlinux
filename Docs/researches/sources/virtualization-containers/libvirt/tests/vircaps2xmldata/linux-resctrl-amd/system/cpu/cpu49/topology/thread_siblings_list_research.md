# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/thread_siblings_list

Source group: `group-030366-835ff9c16ba0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/cluster_cpus`
- Purpose: Sysfs-style CPU mask fixture for CPUs in `cpu49`’s cluster.
- Important data/config: `00020000,00020000` (hex bitmap form) corresponds to CPUs `17,49`.
- Dependencies & integration role: Consumed with `cluster_cpus_list` by libvirt test parsing logic to validate mask/list topology equivalence.
- Risks: Bitmap parsing/endian/chunk-order mistakes can desync from list form.
- Study notes: In this fixture, cluster membership matches core/thread pairing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/cluster_cpus_list`
- Purpose: Human-readable cluster membership for `cpu49`.
- Important data/config: `17,49`.
- Dependencies & integration role: Cross-check companion mask file (`cluster_cpus`) in topology conversion tests.
- Risks: Parser edge cases around ranges vs comma-separated singleton lists.
- Study notes: Indicates a 2-thread grouping for this topology level.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/cluster_id`
- Purpose: Cluster identifier fixture for `cpu49`.
- Important data/config: `65535` (often used as “no valid cluster/unspecified” sentinel).
- Dependencies & integration role: Parsed by capability/topology detection paths when cluster support is probed.
- Risks: Treating sentinel as real cluster can create bogus topology nodes.
- Study notes: Important negative/edge-case value for AMD topology handling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/core_cpus`
- Purpose: Core-level CPU bitmap for `cpu49`.
- Important data/config: `00020000,00020000` (same pair as thread siblings).
- Dependencies & integration role: Must align with `core_cpus_list` and `thread_siblings*` in parsing tests.
- Risks: Inconsistent core vs thread interpretation may break SMT mapping.
- Study notes: Shows one physical core with two logical CPUs in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/core_cpus_list`
- Purpose: Core-level cpulist representation.
- Important data/config: `17,49`.
- Dependencies & integration role: Used as canonical readable form against bitmap decoding.
- Risks: If parser normalizes ordering differently, test comparisons can fail.
- Study notes: Mirrors `thread_siblings_list`, reinforcing SMT pairing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/core_id`
- Purpose: Numeric core ID for `cpu49`.
- Important data/config: `1`.
- Dependencies & integration role: Combined with package/die IDs to build full CPU topology graph in capability XML.
- Risks: Assuming global uniqueness of core IDs (they are usually package-scoped).
- Study notes: Should be interpreted with `physical_package_id` and `die_id`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/core_siblings`
- Purpose: Bitmap of all CPUs sharing package-level core domain with `cpu49`.
- Important data/config: `ffff0000,ffff0000` => CPUs `16-31,48-63`.
- Dependencies & integration role: Must match `core_siblings_list`; used by topology synthesis for socket/package scope.
- Risks: Large masks across 64 CPUs are sensitive to mask-width and segment-order bugs.
- Study notes: Domain here equals package domain in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/core_siblings_list`
- Purpose: List-form package/core-sibling domain.
- Important data/config: `16-31,48-63`.
- Dependencies & integration role: Read alongside `core_siblings` for consistency checks.
- Risks: Range parsing must preserve inclusive bounds correctly.
- Study notes: Broad domain versus narrow `core_cpus` highlights hierarchy levels.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/die_cpus`
- Purpose: Bitmap for CPUs in the same die as `cpu49`.
- Important data/config: `000f0000,000f0000` => CPUs `16-19,48-51`.
- Dependencies & integration role: Works with `die_cpus_list` and `die_id` to model intermediate topology.
- Risks: Die-level handling may be skipped on older kernels; tests guard this path.
- Study notes: Die domain is narrower than package/core-sibling domain.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/die_cpus_list`
- Purpose: Readable die membership list.
- Important data/config: `16-19,48-51`.
- Dependencies & integration role: Companion to `die_cpus` for parser parity.
- Risks: Incorrect range tokenization can alter die composition.
- Study notes: Symmetric ranges suggest mirrored NUMA/CCD-like layout in fixture data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/die_id`
- Purpose: Die identifier for `cpu49`.
- Important data/config: `4`.
- Dependencies & integration role: Used with package/core info to place CPU in multi-level topology tree.
- Risks: Mis-scoping die IDs across sockets can merge distinct dies.
- Study notes: Non-zero die ID helps exercise non-trivial indexing in tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/package_cpus`
- Purpose: Package-level CPU bitmap for `cpu49`.
- Important data/config: `ffff0000,ffff0000` => `16-31,48-63`.
- Dependencies & integration role: Socket/package membership input to vircaps-to-XML conversion.
- Risks: Package mask equal to core_siblings can be misread if code assumes they differ.
- Study notes: Confirms package scope for this CPU is 32 logical CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/package_cpus_list`
- Purpose: List-form package membership.
- Important data/config: `16-31,48-63`.
- Dependencies & integration role: Sanity pair for `package_cpus` bitmap decode.
- Risks: Off-by-one handling on ranges can skew socket size.
- Study notes: Useful quick check for socket boundaries in fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/physical_package_id`
- Purpose: Socket/package numeric ID for `cpu49`.
- Important data/config: `1`.
- Dependencies & integration role: Primary socket key when grouping CPUs during capability generation.
- Risks: If treated as contiguous-from-zero assumption, sparse IDs can break grouping.
- Study notes: Must be read jointly with `package_cpus*` masks/lists.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/ppin`
- Purpose: Processor Package ID Number fixture.
- Important data/config: `0x2b63d75919c401b` (hex package identifier).
- Dependencies & integration role: Optional hardware identifier that may surface in host capability reporting paths.
- Risks: PPIN availability/permissions vary by platform; parser should tolerate absence or format differences.
- Study notes: Good field for robustness tests around optional sysfs topology metadata.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/thread_siblings`
- Purpose: SMT thread-sibling bitmap for `cpu49`.
- Important data/config: `00020000,00020000` => pair `17,49`.
- Dependencies & integration role: Central input for determining threads-per-core in generated capabilities.
- Risks: Misparsed sibling masks directly corrupt vCPU topology exposure to guests.
- Study notes: Exactly matches `core_cpus`, consistent with Linux topology semantics here.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu49/topology/thread_siblings_list`
- Purpose: Readable SMT sibling list.
- Important data/config: `17,49`.
- Dependencies & integration role: Verification companion to `thread_siblings` mask.
- Risks: Divergence from mask file can hide parser bugs if tests only consume one representation.
- Study notes: Final confirmation that `cpu49` is hyperthread-paired with `cpu17` in this fixture.

