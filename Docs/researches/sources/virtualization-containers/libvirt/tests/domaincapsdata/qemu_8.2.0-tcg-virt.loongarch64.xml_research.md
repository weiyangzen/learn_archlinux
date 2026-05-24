# Research: sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.2.0-tcg-virt.loongarch64.xml

Source group: `group-029713-946ab5701682`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.1.0-tcg.x86_64.xml`
- **Purpose:** Golden test fixture for libvirt domain capabilities on `x86_64` with QEMU `8.1.0` in `tcg` mode (`domain=qemu`, no KVM acceleration).
- **Important symbols/config:** `machine=pc-i440fx-8.1`, `vcpu max=255`, `host-passthrough supported=no`, `host-model=EPYC` with many required/disabled CPU flags, extensive `<mode name='custom'>` model/blocker matrix.
- **Dependencies:** QEMU capabilities probing output schema (`domcapabilities`), x86 CPU model catalog, libvirt capability parser/validation logic.
- **Integration role:** Baseline for tests that verify libvirt correctly handles software-emulated x86 capabilities, especially CPU model usability/blockers and feature exposure.
- **Risks:** Very large CPU blocker list is brittle to upstream QEMU CPU database changes; small flag churn can break tests even if behavior is acceptable.
- **Study notes:** Contrast against KVM x86 fixtures to understand acceleration impact; note security/firmware limits (`secureBoot=no`, `enrolledKeys=no`, `launchSecurity=no`).

### FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.1.0.s390x.xml`
- **Purpose:** Golden fixture for `s390x` capabilities on QEMU `8.1.0` with `domain=kvm`.
- **Important symbols/config:** `machine=s390-ccw-virtio-8.1`, `vcpu max=248`, `host-passthrough supported=yes` (migratable `off` only), `host-model=gen15a-base`, large IBM Z generation model list and blockers.
- **Dependencies:** s390x-specific QEMU machine/CPU model support, libvirt s390 capability parsing, KVM-on-s390 feature exposure.
- **Integration role:** Validates architecture-specific handling (s390 CPU generations, `s390-pv`, launch security `sectype=s390-pv`, different device/feature availability).
- **Risks:** s390 model naming and blocker sets evolve across QEMU releases; assumptions from x86 tests do not transfer.
- **Study notes:** Key asymmetries vs x86: `tpm=no`, `redirdev=no`, `ps2=no`, `vmcoreinfo=no`, but `s390-pv=yes` and launch security enabled.

### FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.1.0.x86_64.xml`
- **Purpose:** Golden fixture for `x86_64` on QEMU `8.1.0` with `domain=kvm`.
- **Important symbols/config:** `host-passthrough supported=yes` (`on/off` migratable), `host-model=EPYC-Rome` with `maxphysaddr passthrough`, richer mitigation flags (`mds-no`, `skip-l1dfl-vmentry`, etc.), extensive custom model/blockers list.
- **Dependencies:** Host CPU/KVM feature passthrough semantics, QEMU x86 CPU model DB, libvirt CPU compatibility logic.
- **Integration role:** Reference for accelerated x86 capabilities, migration-related knobs, and modern mitigation flag propagation in parser tests.
- **Risks:** Host-model details are sensitive to QEMU/host feature evolution; tests may fail on intended upstream improvements.
- **Study notes:** Compare directly with `qemu_8.1.0-tcg.x86_64.xml` to isolate KVM-vs-TCG differences (not just version differences).

### FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.2.0-q35.x86_64.xml`
- **Purpose:** Golden fixture for QEMU `8.2.0` on `x86_64` with `kvm` and `q35` machine type.
- **Important symbols/config:** `machine=pc-q35-8.2`, `vcpu max=1024` (not 255), firmware features include `secureBoot=yes/no` and `enrolledKeys=yes/no`, `loader secure=yes/no`, crypto backend includes `lkcf`.
- **Dependencies:** Q35 machine capability set, QEMU 8.2 firmware and device capability changes, libvirt parser for expanded enums.
- **Integration role:** Regression anchor for machine-type-specific capability deltas (q35 vs i440fx), newer firmware security options, and increased scalability limits.
- **Risks:** Capability drift between machine types can be misinterpreted as regression; high chance of fixture churn with firmware/security plumbing updates.
- **Study notes:** This file is especially useful for testing feature-gating around secure boot/enrolled keys and q35-specific device buses.

### FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.2.0-tcg-virt.loongarch64.xml`
- **Purpose:** Golden fixture for `loongarch64` in `tcg` mode on QEMU `8.2.0`, `machine=virt`.
- **Important symbols/config:** Firmware only `efi`; `host-passthrough=no`, `host-model=no`, `custom` CPU models `la132`, `la464`, `max` with `usable=unknown`; `tpm=no`; limited panic model (`pvpanic`).
- **Dependencies:** QEMU loongarch target support maturity, libvirt non-x86 capability parsing, virt-machine generic device model.
- **Integration role:** Ensures libvirt handles emerging-arch capability shapes, including partial/unknown CPU usability semantics.
- **Risks:** `usable='unknown'` and sparse model set can expose parser assumptions built for x86/s390 richer data.
- **Study notes:** Good case for validating graceful degradation paths in UI/validation layers when capability certainty is incomplete.

### FILE: `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_8.2.0-tcg.x86_64.xml`
- **Purpose:** Golden fixture for QEMU `8.2.0` `x86_64` in TCG mode (`domain=qemu`) on `pc-i440fx-8.2`.
- **Important symbols/config:** Similar TCG profile to 8.1 but with version updates; `host-passthrough=no`; large custom model/blocker matrix; crypto backend now includes `lkcf`; still no secure boot enrollment support.
- **Dependencies:** QEMU 8.2 x86 TCG capability output, CPU model/mitigation metadata, libvirt fixture-based parser assertions.
- **Integration role:** Versioned TCG baseline to catch schema/content changes between 8.1 and 8.2 without KVM noise.
- **Risks:** Massive blocker tables are high-maintenance and prone to frequent upstream diffs; easy for tests to become overly snapshot-coupled.
- **Study notes:** Compare against `qemu_8.1.0-tcg.x86_64.xml` for incremental changes and against `qemu_8.2.0-q35.x86_64.xml` to separate accelerator vs machine-type effects.

