## CHUNK Research Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64+inteltdx.replies` (bytes 524288–786432)

- **Purpose**
  - This chunk is a captured QMP reply transcript used by libvirt tests to model QEMU 10.1.0 capability probing on `x86_64` with an `inteltdx`-named fixture.
  - It records expected outputs for commands like `device-list-properties`, `qom-list-properties`, `query-machines`, `query-cpu-definitions`, `query-command-line-options`, `query-sgx-capabilities`, and `query-cpu-model-expansion`.

- **Important symbols/configuration in this chunk**
  - **Device/property probes**: IDs `libvirt-13`..`libvirt-36` include storage (`scsi-hd`, `ide-hd`, `usb-storage`), chipset (`PIIX4_PM`, `ICH9-LPC`, `mch`), graphics (`VGA`, `vmware-svga`, `virtio-gpu-pci`, `virtio-gpu-device`), memory (`nvdimm`, `virtio-mem-pci`), IOMMU (`intel-iommu`, `amd-iommu`, `virtio-iommu-pci`), PCIe topology (`pcie-root-port`), balloon (`virtio-balloon-pci/device`), and fs (`vhost-user-fs-device`).
  - **Negative capability signals**: explicit `DeviceNotFound` / missing tuple errors for `virtio-balloon-ccw`, `usb-host`, `scsi-block`, `scsi-generic`.
  - **Machine inventory** (`libvirt-40`): broad `pc-i440fx-*` and `pc-q35-*` version matrix, default machine marked as `pc-i440fx-10.1`, `q35` alias on `pc-q35-10.1`.
  - **Machine/QOM property surfaces** (`libvirt-41`, `libvirt-42`): generic machine options plus PC-specific toggles (`smm`, `acpi`, `pit`, `pic`, `sata`, `vmport`, `max-ram-below-4g`, SMBIOS knobs, etc.).
  - **CPU model catalog** (`libvirt-43`): large list of named Intel/AMD generations and aliases with `migration-safe` flags and `unavailable-features`.
  - **CPU expansion snapshots** (`libvirt-47`..`50`): concrete host model property maps, including deltas when `migratable=false` and `hv-passthrough=true` (notably Hyper-V feature flags turning on).
  - **Security capability probes**: `query-sev-capabilities` returns error “SEV is not enabled in KVM”; `query-sgx-capabilities` returns SGX/SGX1/SGX2/FLC true with EPC sections across NUMA nodes.

- **Dependencies implied by the data**
  - Depends on QEMU QMP schema and runtime device registry for this build.
  - Depends on host/KVM state (e.g., SGX enabled, SEV disabled) and CPU feature exposure.
  - Consumed by libvirt capability parsing logic and its regression tests; IDs and payload shapes are part of expected fixture semantics.

- **Integration role in libvirt tests**
  - Acts as a golden input for libvirt’s QEMU capability detection pipeline.
  - Validates that libvirt correctly interprets available devices/properties, handles missing devices gracefully, maps machine types/defaults, and derives CPU/security feature support from QMP replies.
  - Supports migration/compat decisions via machine deprecation flags and CPU model `migration-safe` metadata.

- **Risks / fragility**
  - Extremely version-sensitive: any QEMU property rename/default change can break fixture-based tests.
  - Host-dependent probes in captured data (SGX sections, CPU props) may drift from other environments; replay logic must treat this as fixture truth, not universal runtime truth.
  - Duplicate/near-duplicate CPU feature aliases (`sse4.1`/`sse4-1`/`sse4_1`, etc.) increase parser edge-case risk.
  - Presence of expected error responses means tests must assert both positive and negative capability paths.

- **Study notes**
  - This chunk starts mid-object (truncated head) and later wraps from IDs `47`..`50` back to `1`..`2`, so ordering is file-chunk order, not strict chronological session order.
  - For understanding behavior, focus on transitions:
    - `query-cpu-definitions` vs `query-cpu-model-expansion` (`static` vs `full`).
    - host model with default vs `migratable=false` vs `hv-passthrough=true`.
    - capability presence vs explicit `DeviceNotFound`/`GenericError`.
