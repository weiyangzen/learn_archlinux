# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu7/topology/thread_siblings_list

Source group: `group-032219-6dd7c8a2d8de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu7/topology/book_id`
- **Purpose:** Fixture value for CPU7 `topology/book_id` in libvirt host CPU data tests.
- **Important value:** `1` (CPU7 is assigned to book 1).
- **Dependencies:** Linux sysfs topology ABI and libvirt test parser for `virhostcpudata`.
- **Integration role:** Helps validate that hierarchical topology IDs are read and preserved.
- **Risks:** Book IDs are architecture/platform-specific; assumptions may break on non-supporting kernels.
- **Study notes:** Compare with `book_siblings*` to verify ID-to-mask/list consistency.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu7/topology/book_siblings`
- **Purpose:** Bitmap fixture of CPUs sharing CPU7’s book.
- **Important value:** `...000000ff` (low 8 CPUs included).
- **Dependencies:** Kernel cpumask string formatting conventions.
- **Integration role:** Exercises libvirt parsing of hexadecimal cpumask topology fields.
- **Risks:** Parser bugs around comma-separated 32-bit chunks or endianness interpretation.
- **Study notes:** Cross-check against `book_siblings_list` (`0-7`) for semantic equivalence.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu7/topology/book_siblings_list`
- **Purpose:** Range-list form of book siblings for CPU7.
- **Important value:** `0-7`.
- **Dependencies:** Kernel list-format cpuset representation.
- **Integration role:** Validates list parser path vs bitmap parser path.
- **Risks:** Off-by-one/range parsing regressions.
- **Study notes:** Should match `book_siblings` mask exactly.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu7/topology/core_id`
- **Purpose:** Fixture core identifier for CPU7.
- **Important value:** `3`.
- **Dependencies:** Sysfs `core_id` semantics.
- **Integration role:** Used in topology normalization and CPU grouping logic tests.
- **Risks:** `core_id` uniqueness is package-scoped, not global; misuse can mis-group CPUs.
- **Study notes:** Pair with `thread_siblings_list` to infer SMT relationships.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu7/topology/core_siblings_list`
- **Purpose:** CPUs sharing package-level core-sibling domain with CPU7.
- **Important value:** `0-7`.
- **Dependencies:** Kernel topology domain definitions.
- **Integration role:** Ensures libvirt reads broad sibling domains correctly.
- **Risks:** Confusion between core siblings vs thread siblings can cause topology misreporting.
- **Study notes:** Here it equals book/drawer sibling ranges, indicating a small single-domain fixture.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu7/topology/drawer_id`
- **Purpose:** Fixture value for CPU7 `drawer_id`.
- **Important value:** `4`.
- **Dependencies:** Platform-specific sysfs topology field availability.
- **Integration role:** Tests handling of deeper hardware hierarchy levels beyond package/core/thread.
- **Risks:** Missing field behavior may differ across kernels/platforms.
- **Study notes:** Validate with `drawer_siblings*` for consistency.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu7/topology/drawer_siblings`
- **Purpose:** Bitmap of CPUs in the same drawer as CPU7.
- **Important value:** `...000000ff`.
- **Dependencies:** cpumask bitmap parser.
- **Integration role:** Another mask-based topology input to harden parser coverage.
- **Risks:** Shared parsing code paths can hide domain-specific mapping mistakes.
- **Study notes:** Equivalent domain coverage to `drawer_siblings_list` in this fixture.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu7/topology/drawer_siblings_list`
- **Purpose:** List-form drawer sibling membership.
- **Important value:** `0-7`.
- **Dependencies:** cpulist parser.
- **Integration role:** Confirms list/mask agreement for drawer domain.
- **Risks:** If parser precedence differs, conflicting representations could be mishandled.
- **Study notes:** Good candidate for negative tests with intentionally mismatched list vs mask.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu7/topology/physical_package_id`
- **Purpose:** Package/socket ID fixture for CPU7.
- **Important value:** `2`.
- **Dependencies:** Sysfs package ID semantics.
- **Integration role:** Feeds higher-level socket/package topology reporting in libvirt.
- **Risks:** Package numbering may be sparse/non-zero-based on real systems.
- **Study notes:** Distinct from `book_id`/`drawer_id`; hierarchy levels should not be conflated.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-frequency/cpu/cpu7/topology/thread_siblings_list`
- **Purpose:** SMT thread sibling list for CPU7.
- **Important value:** `6-7` (CPU7 paired with CPU6).
- **Dependencies:** Kernel thread topology exposure (`thread_siblings_list`).
- **Integration role:** Critical for validating core/thread mapping and vCPU pinning-related logic.
- **Risks:** Incorrect SMT parsing can impact scheduling/placement decisions in consumers.
- **Study notes:** Combined with `core_id=3`, this suggests one core with two threads (6 and 7).

