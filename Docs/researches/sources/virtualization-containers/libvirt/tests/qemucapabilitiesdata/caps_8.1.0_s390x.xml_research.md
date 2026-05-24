# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_s390x.xml

Source group: `group-029764-2e29490946b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_s390x.xml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_s390x.xml)

- **Purpose**: Static libvirt test fixture representing QEMU `v8.1.0` capabilities on `s390x` (`/usr/bin/qemu-system-s390x`) for both `kvm` and `tcg` accel modes. It is used to validate capability parsing and feature-gating logic without probing a real host.
- **Important symbols/configuration**:
  - Root metadata: `version=8001000`, `package=v8.1.0`, `arch=s390x`, `microcodeVersion=39100245`.
  - Dense `<flag>` set covers device/features across storage, net, migration, memory backends, virtio variants, confidential guest support (`s390-pv-guest`), stats/dirty-rate APIs, and JSON/QMP-related toggles.
  - Two host CPU baselines: `<hostCPU type='kvm' ...>` and `<hostCPU type='tcg' ...>`, each with per-feature boolean properties.
  - Large CPU model catalog for both `type='kvm'` and `type='tcg'`; each model has `usable='yes|no'` plus `<blocker>` entries identifying missing features.
  - Machine catalog for both KVM/TCG: `s390-ccw-virtio-*` versions, defaulting to `s390-ccw-virtio-8.1`, `maxCpus='248'`, `acpi='no'`, and accel-specific default CPU (`host-s390x-cpu` for KVM, `qemu-s390x-cpu` for TCG).
- **Dependencies**:
  - Consumed by libvirt’s qemu capability test harness under `tests/qemucapabilitiesdata`.
  - Semantics depend on libvirt parsers for flags, CPU blockers, machine defaults, and accel separation.
  - Encodes expected QEMU feature surface for this exact arch/version tuple.
- **Integration role**:
  - Regression anchor for libvirt behavior such as CPU model usability decisions, machine-type selection, migration/feature checks, and architecture-specific defaults on s390x.
  - Helps ensure KVM vs TCG capability paths diverge correctly.
- **Risks**:
  - Fixture drift when upstream QEMU changes flags/blockers/model names can cause false test failures or stale coverage.
  - Extremely long blocker lists are brittle and easy to desynchronize during updates.
  - Architecture-specific defaults (`acpi='no'`, ccw machine family, 248 CPU cap) can be misinterpreted if reused outside s390x context.
- **Study notes**:
  - Treat this as expected-output data, not source-of-truth behavior docs.
  - For maintenance, diff against adjacent `caps_*_s390x.xml` versions to isolate real capability deltas.
  - Pay special attention to `usable='no'` reasons in blocker lists; they are key to libvirt CPU compatibility logic.

