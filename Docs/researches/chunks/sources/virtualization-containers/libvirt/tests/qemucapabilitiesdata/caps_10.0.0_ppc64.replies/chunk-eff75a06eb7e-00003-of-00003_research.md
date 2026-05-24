### CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_ppc64.replies` (chunk 3/3)

- **Purpose**
  - This chunk is a captured QMP reply transcript used as a **golden test fixture** for libvirt capability detection on **QEMU 10.0.0 / ppc64**.
  - It records what properties/commands/devices exist (and their defaults/types), plus expected `DeviceNotFound` failures.

- **Important symbols/configuration surfaced**
  - **Device property probes** via `device-list-properties` for key devices:
    - virtio: `virtio-scsi-pci`, `virtio-gpu-pci`, `virtio-gpu-device`, `virtio-balloon-pci`, `virtio-balloon-device`, `virtio-iommu-pci`
    - passthrough: `vfio-pci`
    - platform/bus: `spapr-pci-host-bridge`, `pcie-root-port`
    - storage/display/usb: `scsi-hd`, `ide-hd`, `VGA`, `usb-redir`, `usb-storage`, `usb-host`, `vhost-user-fs-device`, `nvdimm`
  - **Expected missing devices** (ppc64-relevant): `virtio-*-ccw`, `PIIX4_PM`, `ICH9-LPC`, `kvm-pit`.
  - **QOM probes**: `memory-backend-file`, `memory-backend-memfd`, `pseries-10.0-machine`, `none-machine`.
  - **Machine catalog** (`query-machines`): default is `pseries-10.0` (alias `pseries`), large CPU max on pseries, many deprecated versioned machine types retained.
  - **CPU catalog** (`query-cpu-definitions`): very large PPC model list; includes modern `power10`/`power11` and legacy families.
  - **CLI schema** (`query-command-line-options`): rich option metadata (`machine`, `drive`, `chardev`, `vnc`, etc.) used by capability parsing.

- **Dependencies and integration role**
  - Depends on QEMU’s QMP/QOM schema and libvirt’s capability-probing query sequence (`libvirt-*` IDs).
  - Consumed by libvirt test code that parses replies and maps them to internal capability flags/feature gates for domain XML generation/validation.
  - Acts as regression guard for ppc64-specific behavior (device availability, property defaults/types, machine/cpu exposure).

- **Risks / gotchas in this chunk**
  - **Volatile defaults/types**: many `x-*` debug/experimental properties and migration toggles can change across QEMU updates.
  - **Intentional negative cases**: `DeviceNotFound` entries are expected; treating them as failures would break tests.
  - **Incomplete collection markers**: `scsi-block` / `scsi-generic` return a synthetic “not collected” error, which is distinct from genuine QEMU absence.
  - **Multiple probe contexts in one fixture**: repeated `query-cpu-definitions` / `query-machines` blocks show differing defaults (e.g., host vs explicit power model), implying environment/accelerator-sensitive results captured in one file.

- **Study notes**
  - Focus on **schema shape stability** (property names/types) more than raw list size.
  - Separate analysis buckets: `device-list-properties` vs `qom-list-properties` vs `query-*` catalogs.
  - For future diffs, prioritize:
    - pseries machine defaults/aliases,
    - virtio/vfio migration+iommu-related flags,
    - device-not-found expectations on ppc64,
    - CPU model name/typename mapping changes.
