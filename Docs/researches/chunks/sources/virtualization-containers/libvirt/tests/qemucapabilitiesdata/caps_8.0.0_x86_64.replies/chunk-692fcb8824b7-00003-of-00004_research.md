### CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.0.0_x86_64.replies` (bytes 524288–786432)

- **Purpose**
  - This chunk is a captured QMP reply fixture for libvirt capability probing against QEMU 8.0.0 on x86_64.
  - It records command/result pairs (`device-list-properties`, `qom-list-properties`, `query-machines`, `query-cpu-definitions`, `query-command-line-options`, `query-cpu-model-expansion`) that libvirt tests use to validate capability parsing and feature gating.

- **Important symbols/configuration in this chunk**
  - **Device property snapshots**: `nvdimm`, `pcie-root-port`, `usb-host`, `vhost-user-fs-device`, `virtio-mem-pci`, `virtio-iommu-pci`.
  - **Negative probes / expected errors**: `amd-iommu`, `scsi-block`, `scsi-generic` returning `DeviceNotFound`-style errors.
  - **QOM property inventories**: `memory-backend-file`, `memory-backend-memfd`, `none-machine`, `generic-pc-machine`, and large `max-x86_64-cpu` feature surface.
  - **Machine catalog**: many `pc-i440fx-*` and `pc-q35-*`; shows default aliases (`pc`, `q35`) and `is-default` machine.
  - **CPU model metadata**: large `query-cpu-definitions` list with aliases, migration-safety, and unavailable feature sets.
  - **CPU expansion variants**:
    - `host` static expansion.
    - `host` with `migratable=false` (notably changes like `invtsc` handling).
    - `host` full expansion with `hv-passthrough=true` (adds extensive Hyper-V/KVM-related props).
    - `max` static expansion (TCG-like profile appears later).
  - **Capability failure markers**:
    - `query-sev-capabilities` fails with missing `/dev/sev`.
    - `query-sgx-capabilities` fails with “SGX is not enabled in KVM”.

- **Dependencies / assumptions exposed**
  - Depends on QMP schema stability, exact property names/types, and precise error text.
  - Encodes host/accelerator-specific behavior (KVM/Hyper-V flags, CPU vendor/model string, SEV/SGX availability).
  - Ties to machine type/version lifecycle (`deprecated`, `is-default`, aliases).

- **Integration role in libvirt**
  - Acts as golden input for qemu capability detection tests.
  - Lets libvirt map:
    - device support and tunables,
    - machine-type defaults/deprecation,
    - CPU model/feature compatibility and migration behavior,
    - command-line option availability.
  - Error replies are part of expected behavior coverage (unsupported/missing features).

- **Risks / maintenance concerns**
  - **High brittleness**: huge enumerations make fixtures sensitive to upstream QEMU churn.
  - **Host leakage risk**: host CPU identity/features in captured replies can reduce portability.
  - **Duplicate/alias noise**: repeated feature names in `unavailable-features` lists can complicate normalization logic.
  - **Ordering sensitivity**: if tests compare raw JSON order, non-semantic ordering changes may fail tests.
  - **Chunk limits**: this view starts/ends mid-stream; full command sequence context is incomplete here.

- **Study notes**
  - Validate whether parsers normalize duplicated feature entries and alias chains correctly.
  - Check logic differences between `static` vs `full` CPU model expansion and impact of `migratable=false`.
  - Confirm error-path matching tolerates expected unsupported-feature replies (SEV/SGX/device probes) without overfitting exact wording.
  - Compare this chunk with neighboring chunks for session boundaries (IDs reset from `libvirt-51` back to `libvirt-1`).
