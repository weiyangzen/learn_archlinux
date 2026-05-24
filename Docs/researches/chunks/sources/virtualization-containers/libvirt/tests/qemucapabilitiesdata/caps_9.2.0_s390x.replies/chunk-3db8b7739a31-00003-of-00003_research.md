### CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_s390x.replies` (chunk `...00003-of-00003`)

- **Purpose**
  - Captured QMP/QOM reply fixture for libvirt capability detection tests on `s390x` with QEMU `9.2.0`.
  - This chunk covers late-stage capability probes: device properties, memory backend properties, machine/cpu catalogs, command-line option schema, and CPU model expansion outputs.

- **Important symbols / configuration surfaced**
  - QMP command/response IDs: `libvirt-23` through `libvirt-40`, then another probe sequence restarting at `libvirt-1` to `libvirt-5`.
  - Device property dumps for: `virtio-balloon-ccw`, `virtio-balloon-device`, `virtio-gpu-ccw`, `usb-host`, `vhost-user-fs-device`, `virtio-iommu-pci`, `virtio-blk-ccw`.
  - s390x/ccw-specific fields repeatedly appear: `dev_id`, `devno`, `subch_id`, `loadparm`, `max_revision`.
  - Common virtio feature flags/defaults repeated across devices: `indirect_desc=true`, `event_idx=true`, `queue_reset=true`, `packed=false`, `iommu_platform=false`.
  - Explicit missing device dumps are encoded as errors: `scsi-block` and `scsi-generic` return `DeviceNotFound`.
  - `qom-list-properties` includes `memory-backend-file` and `memory-backend-memfd` (memfd adds `hugetlb`, `seal`, `hugetlbsize`).
  - `query-machines` lists many `s390-ccw-virtio-*` versions; `9.2` is default.
  - `query-cpu-definitions` + `query-cpu-model-expansion` expose `host`/`max` behavior, large `unavailable-features` sets, and deprecated CPU props (`bpb`, `te`, `cte`, `csske`).
  - `query-command-line-options` snapshot includes large schemas for `machine`, `drive`, `chardev`, `vnc`, `virtfs`, etc.

- **Dependencies / coupling**
  - Depends on stable QMP/QOM schema names and property keys from the tested QEMU build.
  - Coupled to libvirt parsing logic for device capability matrices, CPU model compatibility, and command-line feature gating.
  - Architecture-specific coupling is strong (`s390-ccw-virtio`, crypto feature names, ccw device metadata).

- **Integration role in libvirt tests**
  - Acts as golden input for unit/integration tests that validate libvirt capability probing without needing live QEMU.
  - Supports regression detection when QEMU changes defaults, adds/removes properties, or shifts CPU model exposure.

- **Risks**
  - High brittleness: huge enumerations (especially CPU unavailable feature lists) can churn between QEMU builds and break fixtures.
  - Probe-session mixing risk: this chunk shows multiple command ID sequences with differing defaults (e.g., machine default CPU type seen as `host-s390x-cpu` in one sequence and `qemu-s390x-cpu` in another), which can be misread if test logic assumes one context.
  - Missing-device entries (`DeviceNotFound`) are intentional fixture content; tests must distinguish expected absence from regressions.

- **Study notes**
  - Treat this file as protocol transcript data, not hand-authored config.
  - For analysis, group by command family (`device-list-properties`, `query-machines`, `query-cpu-*`, `query-command-line-options`) rather than by raw order to reduce noise.
  - For future diffs, focus first on semantic deltas: default values, added/removed properties, and CPU migration-safety/deprecation flags.
