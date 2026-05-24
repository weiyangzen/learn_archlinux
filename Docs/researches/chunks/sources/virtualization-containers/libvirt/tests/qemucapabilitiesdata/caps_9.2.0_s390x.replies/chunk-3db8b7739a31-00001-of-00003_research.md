## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_s390x.replies` (chunk `00001/00003`)

- **Purpose**
  - Test fixture capturing QMP request/response flow for a QEMU `9.2.0` instance on `s390x`.
  - Used by libvirt capability-detection tests to validate parsing of `query-version`, `query-target`, and especially `query-qmp-schema`.

- **Important symbols/configuration in this chunk**
  - Handshake sequence: `qmp_capabilities` -> `{}` success.
  - Version identity: `major: 9`, `minor: 2`, `micro: 0`, `package: "v9.2.0"`.
  - Target identity: `"arch": "s390x"`.
  - Large `query-qmp-schema` payload with:
    - `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin` meta-types.
    - Extensive block/migration/device/network/QOM command surface.
    - Feature annotations like `"deprecated"` and `"unstable"`.
    - s390x-relevant entries already visible (for example `query-s390x-cpu-polarization`, `CPU_POLARIZATION_CHANGE`, `s390-pv-guest` in object-add variants).

- **Dependencies**
  - Depends on QEMU QMP schema shape and naming for `9.2.0`.
  - Consumed by libvirt test code that parses `.replies` fixtures and infers capability flags.
  - Internal schema references are index-based type IDs (`"arg-type": "N"`, `"ret-type": "N"`), so parser correctness depends on full object table consistency across chunks.

- **Integration role**
  - Acts as a golden input for regression testing libvirt’s QEMU capability probing path for a specific architecture/version combination.
  - Helps ensure libvirt behavior matches real QMP exposure, including deprecated/unstable feature visibility.

- **Risks**
  - High brittleness: even minor upstream QEMU schema reorderings or feature-tag changes can break expected outputs.
  - Numeric type IDs are not semantically stable by themselves; any partial/truncated read can mislead analysis.
  - This chunk is incomplete (ends mid-definition), so capability conclusions must wait for chunks `00002` and `00003`.

- **Study notes**
  - In remaining chunks, verify:
    - Completion of type table and final schema closure.
    - Presence/absence of s390x-specific CPU, PV, migration, and machine-model details.
    - Whether libvirt test expectations rely on unstable/deprecated commands that may change between QEMU minors.
  - Track command families most likely mapped to libvirt feature flags: block jobs, migration caps/params, CPU model queries, hotplug/QOM/device ops.
