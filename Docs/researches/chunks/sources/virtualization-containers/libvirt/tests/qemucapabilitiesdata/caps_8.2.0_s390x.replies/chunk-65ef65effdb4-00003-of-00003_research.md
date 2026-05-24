### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_s390x.replies` (chunk `00003/00003`)

- **Purpose**
  - Test fixture data for libvirt’s QEMU capability detection on `s390x` (QEMU `8.2.0`), recording QMP command/reply payloads as deterministic input for parser/feature tests.

- **Important symbols / configuration seen in this chunk**
  - QMP transaction IDs: `libvirt-29` to `libvirt-38`, then a new sequence from `libvirt-1` onward (multiple probe phases in one file).
  - Device/property schema fragments:
    - Virtio/block-style properties (`werror`, `rerror`, `write-cache`, `discard`, `queue_reset`, `packed`, `iothread`, `drive`, etc.).
    - Memory backend QOM types: `memory-backend-file`, `memory-backend-memfd` with NUMA/policy/prealloc/hugetlb knobs.
  - Machine inventory (`query-machines`):
    - Default machine: `s390-ccw-virtio-8.2` alias `s390-ccw-virtio`.
    - `cpu-max: 248`, `hotpluggable-cpus: true`, `numa-mem-supported: false`, `acpi: false`.
  - CPU model surfaces:
    - Large `query-cpu-definitions` sets with `static`, `migration-safe`, and extensive `unavailable-features`.
    - `host`/`max` marked `migration-safe: false`.
    - `query-cpu-model-expansion` returns normalized model (`gen15a-base`) plus boolean feature props.
  - CLI schema (`query-command-line-options`) includes dense option maps for `machine`, `drive`, `chardev`, `vnc`, `fsdev`, `virtfs`, etc.

- **Dependencies**
  - Depends on QEMU QMP schema/types (`OnOffAuto`, `BlockdevOnError`, `HostMemPolicy`, link/child QOM types) and libvirt’s qemuCaps parsing logic.
  - Tied to s390x machine/cpu naming conventions (`z*`, `gen*`, `s390-ccw-virtio-*`).

- **Integration role**
  - Acts as golden input for unit/integration tests that validate:
    - Capability extraction from QMP replies,
    - CPU model/migration behavior handling,
    - Machine-default resolution,
    - Command-line option support mapping.

- **Risks / edge cases visible**
  - Explicit `DeviceNotFound` for `scsi-block`/`scsi-generic` indicates intentional incomplete device dumps; parsers must treat these as expected, not hard failures.
  - Repeated/very long option and feature lists raise brittleness risk when QEMU schema changes.
  - Two machine listings show different `default-cpu-type` (`host-s390x-cpu` vs `qemu-s390x-cpu`) across probe phases; tests must account for context-sensitive outputs.
  - Duplicate-looking parameter names (e.g., `werror` in `drive`) can expose dedup/ordering assumptions.

- **Study notes**
  - This chunk is primarily about **capability surface breadth**, not behavior execution.
  - For maintenance, track regressions in:
    - s390 machine defaults/aliasing,
    - `migration-safe` semantics for `host`/`max`,
    - CPU feature availability explosion across generations,
    - memory backend property evolution (`memfd` vs file-backed).
