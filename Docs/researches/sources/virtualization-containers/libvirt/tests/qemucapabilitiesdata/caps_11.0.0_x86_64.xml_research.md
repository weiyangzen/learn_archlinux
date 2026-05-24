# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64.xml

Source group: `group-029760-f54bb249c97e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64.xml`

- **Purpose:** Golden capability snapshot for `qemu-system-x86_64` (`package` `v11.0.0`, `version` `11000000`) used by libvirt QEMU capability parsing/regression tests.
- **Important symbols/config:** Very large `<flag>` set covering accel/device/migration/memory/security features (for example `kvm`, `tcg`, `virtio-*`, `iommufd`, `tdx-guest`, `query-*`, `blockdev-*`, `confidential-guest-support`).
- **CPU modeling:** Contains both `hostCPU type='kvm'` and `hostCPU type='tcg'` property maps with `migratable` metadata, plus hundreds of named CPU models with `usable='yes|no'` and explicit `<blocker>` reasons.
- **Host-specific data captured:** KVM host reports `vendor='AuthenticAMD'`, model-id `AMD Ryzen 9 9950X...`, and `microcodeVersion` `43100286`; TCG host reports synthetic model-id `QEMU TCG CPU version 2.5+`.
- **Machine matrix:** Includes broad `pc-i440fx-*`/`pc-q35-*` history, aliases (`pc`, `q35`), deprecation markers, and special machines (`microvm`, `nitro`, `x-remote`) for both KVM and TCG.
- **Integration role:** Feeds tests that verify libvirt’s capability normalization, CPU usability/blocker logic, machine selection behavior, and feature gating across KVM vs TCG.
- **Risks:** Highly brittle to upstream QEMU output churn (new/renamed flags, reordered models, blocker changes); host-derived KVM CPU details can cause fixture refresh noise; typo-like tokens (for example `*-miliseconds`) must be treated as literal protocol surface.
- **Study notes:** Compare KVM vs TCG sections to understand why some models are unavailable; blocker lists are effectively the expected decision trace for libvirt CPU compatibility logic.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_ppc.xml`

- **Purpose:** Golden capability snapshot for `qemu-system-ppc` (`package` `qemu-7.2.0-6.fc37`, `version` `7002000`) used to regression-test PPC capability parsing.
- **Important symbols/config:** Large `<flag>` set focused on generic devices/virtio/storage/display/migration features (for example `virtio-blk-pci.scsi`, `virtio-blk-pci.scsi.default.disabled`, `vhost-user-*`, `query-*`, `display-dbus`).
- **CPU modeling:** TCG-only CPU inventory with extensive PPC naming/alias coverage, mixing `typename`-resolved entries and bare-name entries (useful parser edge cases).
- **Machine matrix:** PPC board definitions (`g3beige` default, `mac99`, `pegasos2`, `ppce500`, `mpc8544ds`, etc.) with board-specific `defaultCPU`, `maxCpus`, and RAM IDs.
- **Integration role:** Validates non-x86 handling in libvirt: PPC model enumeration, alias resolution, machine defaults, and feature exposure without KVM host probing.
- **Risks:** Large alias-heavy CPU list is sensitive to upstream QEMU renames/removals; absence of KVM branch means this fixture won’t catch PPC accelerator-specific regressions; mixed CPU entry shapes can break strict parsers.
- **Study notes:** Treat this file as a parser stress case for legacy architecture breadth and naming normalization rather than modern host-feature negotiation.

