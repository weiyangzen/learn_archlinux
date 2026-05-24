# Research: sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.1.0.x86_64+inteltdx.xml

Source group: `group-029707-5872c1d4018c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.1.0.s390x.xml`
- **Purpose:** Test fixture for libvirt domain capabilities on `s390x` (`kvm`, machine `s390-ccw-virtio-10.1`) with QEMU 10.1.0.
- **Important symbols/config:** `vcpu max=248`, `s390-pv` enabled, `launchSecurity` supports only `s390-pv`; `tpm=no`, `tdx/sev/sgx=no`; host-model CPU is `gen17a-base` with a very large required feature set.
- **CPU model matrix:** `custom` mode lists many IBM generations; many older z* models are `usable='no'` with `csske` blockers, which is key for negative-path testing.
- **Devices surface:** s390-oriented mix (`panic model=s390`, `console` includes `qemu-vdagent`/`dbus`), `crypto` supports `builtin` and `lkcf`, `interface` includes `passt`, `hostdev` includes `vfio` + `iommufd`.
- **Dependencies/integration role:** Consumed by libvirt test code that parses domaincaps XML and validates arch-specific feature exposure, especially confidential guest support and CPU compatibility decisions.
- **Risks/study notes:** Large feature/blocker sets are brittle to QEMU CPU-model churn; fake firmware paths imply parser-only testing (not runtime validation).

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.1.0.x86_64+inteltdx.xml`
- **Purpose:** Fixture for x86_64+i440fx capabilities in an Intel/TDX-oriented environment.
- **Important symbols/config:** Host-model `GraniteRapids` (Intel), `tdx=yes`, `launchSecurity sectype=tdx`, `sgx=yes` with explicit EPC section layout and size, `vcpu max=255`.
- **Security/firmware profile:** Firmware enum has `bios/efi`, but `secureBoot` and `enrolledKeys` enumerate only `no`; `varstore=no`.
- **CPU matrix behavior:** Huge custom model table with many non-usable models and blocker features; strongly encodes Intel-host expectations and incompatibilities for AMD/Hygon/Zhaoxin families.
- **Device profile:** No `spice`/`sdl`, no `redirdev`; `tpm=yes`; `crypto` backend only `builtin`; Hyper-V includes `evmcs` in feature enum.
- **Risks/study notes:** Dense blocker lists are likely used to verify exact migration/CPU selection logic; small enum changes can break tests unexpectedly.

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.1.0.x86_64.xml`
- **Purpose:** Baseline x86_64+i440fx QEMU 10.1.0 fixture (non-`+inteltdx` variant).
- **Important symbols/config:** Host-model is AMD `EPYC-Rome`; `tdx=yes` advertised, `sgx=no`, `sev=no`; `vcpu max=255`.
- **CPU characteristics:** Host-model requires AMD virtualization/security flags and explicitly disables `xsaves`; custom matrix marks many Intel server/client models unusable due missing Intel-centric features.
- **Device/profile richness:** Includes `sdl`, `spice`, `spicevmc`, `spiceport`, `qemu-vdagent`, `qxl`, and `redirdev=yes`, making it a fuller desktop/remote-graphics capability surface than the `+inteltdx` file.
- **Dependencies/integration role:** Acts as comparison baseline versus `+inteltdx` fixture to validate feature deltas (SGX availability, graphics/channel options, CPU compatibility map).
- **Risks/study notes:** Mixed signals (`tdx=yes` while AMD host-model) are likely deliberate test coverage and should not be interpreted as host hardware truth without surrounding test context.

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.2.0-q35.x86_64+mshv.xml`
- **Purpose:** q35/QEMU 10.2.0 fixture for an `mshv`-flavored environment with constrained CPU modeling.
- **Important symbols/config:** `machine=pc-q35-10.2`; `host-model=no`, `custom=no`; only `host-passthrough`/`maximum` available. `varstore=yes`, firmware secure settings support both `yes/no`.
- **Feature profile:** `tdx=yes`, `launchSecurity=tdx`; Hyper-V enum is minimal (`spinlocks`, `vendor_id`) compared with full KVM-style Hyper-V sets.
- **Device surface:** No `ide` bus (q35 pattern), no `spice`/`spicevmc`; otherwise standard modern set (`tpm`, `virtiofs`, `vfio`, `iommufd`, `passt`).
- **Dependencies/integration role:** Useful negative/edge fixture for parser and capability negotiation when CPU model introspection is unavailable/disabled.
- **Risks/study notes:** Absence of `vcpu max` and disabled CPU modes can expose assumptions in test code that expect richer CPU metadata.

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.2.0-q35.x86_64.xml`
- **Purpose:** Baseline q35 x86_64 QEMU 10.2.0 fixture with full CPU modeling enabled.
- **Important symbols/config:** `vcpu max=4096` (notably higher than 10.1 fixtures), host-model `EPYC-Turin` (AMD), firmware/loader security toggles allow `yes/no`, `varstore=yes`.
- **CPU behavior:** Host-model requires modern mitigation flags (`spec-ctrl`, `flush-l1d`, `tsa-*`) and disables `pcid`, `rdseed`, `la57`; custom matrix heavily marks newer models unusable via blockers centered on those missing/disabled features.
- **Device/features:** q35-like buses (no `ide`), rich graphics/channel stack includes `spice`, `spicevmc`, `qemu-vdagent`; `tdx=yes`, `sgx=no`, full Hyper-V feature/default block.
- **Dependencies/integration role:** Main 10.2 q35 reference fixture for validating capability evolution from 10.1 (firmware security/varstore changes, higher vCPU ceiling, updated CPU host-model).
- **Risks/study notes:** Very large blocker catalog is high-maintenance; any upstream CPU feature renaming or mitigation policy change can cause broad fixture drift.

