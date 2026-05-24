# Research: sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.2.0-tcg.x86_64+mshv.xml

Source group: `group-029708-3af966724c5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.2.0-tcg.x86_64+mshv.xml`
- **Purpose:** Test fixture for libvirt domain capabilities on `x86_64` with `domain=qemu` (TCG path) plus `+mshv` variant.
- **Important symbols/config:**
  - Machine: `pc-i440fx-10.2`, `vcpu max=255`, `iothreads=yes`.
  - CPU: `host-passthrough=no`, `host-model=yes` (`EPYC`), `custom=yes` with very large model/blocker matrix.
  - Firmware: BIOS+EFI, no secure boot/enrolled keys, `varstore=no`.
  - Devices are reduced: graphics lacks `sdl/spice`, channel lacks `spicevmc`, console lacks spice/vdagent types.
  - Features: `hyperv` only exposes `spinlocks` and `vendor_id`; `tdx=no`; `launchSecurity` still advertises `sectype=tdx`.
- **Dependencies:** QEMU 10.2 capability probing output, libvirt domaincaps schema, specific build/runtime backend combination (`tcg` + `mshv`).
- **Integration role:** Golden input for regression tests validating parsing/formatting and backend-specific feature gating.
- **Risks:** Large CPU blocker lists are brittle; subtle contradictions (`tdx=no` but launch security lists `tdx`) can cause expectation drift if logic changes.
- **Study notes:** Compare directly with non-`+mshv` TCG file to isolate UI/spice/hyperv-default differences.

---

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.2.0-tcg.x86_64.xml`
- **Purpose:** Baseline TCG (`domain=qemu`) x86_64 domaincaps fixture for QEMU 10.2.
- **Important symbols/config:**
  - Same machine/firmware/core CPU structure as TCG `+mshv`.
  - Richer device/UI stack: graphics includes `sdl/spice`, video includes `qxl`, channel/console include spice and `qemu-vdagent` options.
  - `hyperv` exposes broad feature set plus defaults (`spinlocks=4095`, vendor id, stimer/tlbflush defaults).
  - `tdx=no`; `launchSecurity` includes `tdx`.
- **Dependencies:** QEMU built with spice/display integrations and libvirt capability enumeration behavior for TCG.
- **Integration role:** Reference fixture for non-KVM x86 capability matrix including emulator-only and UI-related capability exposure.
- **Risks:** Heavy model/blocker matrix can change frequently across QEMU/CPU map updates; tests may fail on benign upstream capability churn.
- **Study notes:** This file is structurally close to TCG `+mshv`; most meaningful differences are device frontends and Hyper-V feature breadth.

---

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.2.0-virt.aarch64.xml`
- **Purpose:** AArch64 KVM (`domain=kvm`) fixture on `virt-10.2` machine.
- **Important symbols/config:**
  - `vcpu max=512`, EFI-only firmware, secure boot/enrolled keys can be `yes/no`, `varstore=yes`.
  - CPU: `host-passthrough=yes` (migratable only `off`), `host-model=no`, `custom=yes` with many ARM CPU names marked `usable=unknown`.
  - Devices reflect ARM platform shape: no floppy/fdc buses; TPM model only `tpm-tis`; panic model only `pvpanic`.
  - Features: `gic=yes` (version `2`), `genid=no`, `ps2=no`, `launchSecurity=no`.
- **Dependencies:** QEMU aarch64 virt machine capability set + KVM accel + ARM-specific device model availability.
- **Integration role:** Regression anchor for ARM64 capability semantics (firmware, GIC, CPU model usability behavior).
- **Risks:** `usable=unknown` on custom ARM models can be easy to mis-handle in test logic; security feature availability differs sharply from x86.
- **Study notes:** Good counterpart to x86 fixtures for architecture-conditioned behavior in libvirt domaincaps consumers.

---

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.2.0.aarch64.xml`
- **Purpose:** Another AArch64 KVM domaincaps fixture for QEMU 10.2 (same `virt-10.2` context).
- **Important symbols/config:** Matches the `-virt.aarch64` fixture in all visible major sections: CPU modes, firmware, devices, and features.
- **Dependencies:** Same as previous aarch64 file; likely separate test path/selector despite equivalent capability content.
- **Integration role:** Ensures multiple naming/path variants in test data still map to consistent ARM capability expectations.
- **Risks:** Duplicate fixtures can diverge accidentally during updates, creating inconsistent test semantics for nominally same target.
- **Study notes:** Treat as parity check fixture; diffing against `-virt.aarch64` should remain near-zero.

---

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.2.0.x86_64+mshv.xml`
- **Purpose:** KVM x86_64 fixture with `+mshv` variant.
- **Important symbols/config:**
  - `domain=kvm`, machine `pc-i440fx-10.2`, no explicit `<vcpu max=...>` entry.
  - CPU is intentionally narrow: `host-passthrough=yes`, `maximum=yes`, but `host-model=no`, `custom=no`.
  - Reduced UI/device enums similar to TCG `+mshv` (no spice/sdl/qxl/spicevmc console types).
  - Features: `tdx=yes`, `hyperv` limited to `spinlocks`/`vendor_id`, `launchSecurity` advertises `tdx`.
- **Dependencies:** QEMU+KVM with MSHV backend characteristics and libvirt capability extraction rules.
- **Integration role:** Validates backend-specific restrictions where KVM exists but host-model/custom CPU exposure is unavailable.
- **Risks:** Minimal CPU mode support can break assumptions in higher-level code expecting host-model/custom on KVM hosts.
- **Study notes:** Key contrast vs plain `qemu_10.2.0.x86_64.xml` is CPU-mode truncation and reduced guest UI channels.

---

### `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_10.2.0.x86_64.xml`
- **Purpose:** Primary KVM x86_64 capability fixture for QEMU 10.2.
- **Important symbols/config:**
  - `vcpu max=255`, firmware BIOS+EFI, `varstore=no`.
  - CPU: `host-passthrough=yes`, `host-model=yes` (`EPYC-Turin`, `maxphysaddr passthrough limit=64`), `custom=yes` with large model/blocker map.
  - Compared to TCG x86, blocker sets and model usability differ significantly (host/KVM-influenced).
  - Rich device/UI capability set: includes `sdl/spice`, `qxl`, spice channels, `qemu-vdagent`.
  - Features: `tdx=yes`, `hyperv` full feature/defaults block, `launchSecurity` with `tdx`; `sev/sgx=no`.
- **Dependencies:** Host CPU feature exposure through KVM, QEMU build options (spice/display, device backends), libvirt parsing expectations.
- **Integration role:** Canonical regression fixture for x86 KVM path; likely heavily used for capability rendering and compatibility logic tests.
- **Risks:** Very high churn surface (CPU model catalog + blockers + hyperv defaults); easy for test data to become stale across QEMU updates.
- **Study notes:** Use as baseline when triaging x86 capability regressions; compare first against `+mshv` and TCG variants to localize backend-specific deltas.

