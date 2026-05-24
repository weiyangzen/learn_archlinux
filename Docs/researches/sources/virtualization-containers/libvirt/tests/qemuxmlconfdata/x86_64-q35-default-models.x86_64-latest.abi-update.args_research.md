# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-default-models.x86_64-latest.abi-update.args

Source group: `group-029821-69e5fd68ec9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-pc-minimal.x86_64-latest.args`
- **Purpose:** Expected QEMU CLI for a minimal `pc` machine after libvirt default expansion on `x86_64-latest`.
- **Important symbols/config:** `-machine pc,acpi=off`; explicit `piix3-usb-uhci`; `virtio-balloon-pci`; paused boot (`-S`), strict boot, `-display none`, `-nodefaults`.
- **Dependencies:** `qemu-system-x86_64`, libvirt test harness monitor FD wiring, secret/key object, TCG accelerator.
- **Integration role:** Golden output for XML→argv translation tests; validates deterministic argument ordering and default device injection.
- **Risks / study notes:** Fragile to QEMU/libvirt default-model changes; compare with q35 minimal to understand legacy PCI root vs PCIe topology differences.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-pc-minimal.x86_64-latest.xml`
- **Purpose:** Canonicalized domain XML for minimal `pc` profile with libvirt-populated defaults.
- **Important symbols/config:** Adds boot device, CPU model policy, lifecycle actions, PS/2 input devices, explicit USB controller and virtio balloon PCI addressing.
- **Dependencies:** libvirt XML parser/formatter and machine-capability resolution for `x86_64` `pc`.
- **Integration role:** Intermediate “expanded XML” fixture between user input XML and final argv fixture.
- **Risks / study notes:** Address/model defaults can drift across machine capabilities; useful baseline for validating which devices libvirt auto-adds even when source XML is sparse.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-pc-minimal.xml`
- **Purpose:** Minimal source XML input fixture (pre-defaults) for `pc`.
- **Important symbols/config:** Only core identity/resources (`name/uuid/memory/vcpu`) and emulator path.
- **Dependencies:** Relies on libvirt defaulting logic for most runtime config.
- **Integration role:** Input side of source XML → expanded XML → argv regression chain.
- **Risks / study notes:** High implicit behavior; best for catching defaulting regressions but poor for explicit intent documentation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-default-models.x86_64-latest.abi-update.args`
- **Purpose:** ABI-update expected argv for q35 “default models” scenario.
- **Important symbols/config:** PCIe root-ports + pcie-to-pci bridge, `rtl8139` usernet NIC, `lsi` SCSI, `tpm-tis`, `cirrus-vga`, `pvpanic`, watchdog reset.
- **Dependencies:** QEMU device model availability for legacy/default components on q35; libvirt ABI-update fixture pipeline.
- **Integration role:** Guards ABI-stable generated CLI during ABI refresh workflows.
- **Risks / study notes:** This file matches non-ABI-update latest args here; track future divergence carefully when default models evolve.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-default-models.x86_64-latest.abi-update.xml`
- **Purpose:** ABI-update canonical XML for q35 default-model expansion.
- **Important symbols/config:** Explicitly resolves sparse devices to concrete models (`piix3-uhci`, `lsilogic`, `rtl8139`, `cirrus`, `tpm-tis`), plus PCIe topology and ISA panic/watchdog defaults.
- **Dependencies:** libvirt domain post-processing and q35 capability mapping.
- **Integration role:** Golden XML for ABI-update regressions in model/address defaults.
- **Risks / study notes:** Dense implicit defaults make it sensitive to capability DB changes; compare with source XML to understand model-resolution behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-default-models.x86_64-latest.args`
- **Purpose:** Standard (non-ABI-update) expected argv for q35 default-model profile.
- **Important symbols/config:** Same core stack as ABI-update variant; legacy-ish default models on top of q35 PCIe fabric.
- **Dependencies:** QEMU q35 machine and assorted device backends (`/dev/test` TPM chardev, pty serial, usernet).
- **Integration role:** Main argv golden fixture for default-model selection tests.
- **Risks / study notes:** Duplicate with ABI-update in this snapshot; duplication increases drift risk if one fixture updates without the other.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-default-models.x86_64-latest.xml`
- **Purpose:** Standard expanded XML counterpart for q35 default-models.
- **Important symbols/config:** Concrete controller/interface/video/tpm/watchdog/panic defaults plus fixed PCI addresses.
- **Dependencies:** libvirt normalization and q35 address allocator.
- **Integration role:** Verifies stable XML normalization independent of argv emission.
- **Risks / study notes:** Large default footprint can hide intentional vs incidental config; use diffs against source XML to isolate true user intent.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-default-models.xml`
- **Purpose:** Sparse source XML designed to force libvirt to choose default models on q35.
- **Important symbols/config:** Declares generic USB/SCSI/video/TPM/panic entries without specific model types.
- **Dependencies:** Default model resolver and machine-type-specific policy.
- **Integration role:** Input fixture for regression tests focused on default model selection.
- **Risks / study notes:** Behavior highly policy-driven; ideal for testing ABI/compat changes but brittle across default-policy updates.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-graphics.x86_64-latest.args`
- **Purpose:** Full-featured graphical q35 expected argv.
- **Important symbols/config:** VNC graphics, `qxl-vga`, virtio disk/net/serial, guest-agent channel, USB tablet, RNG, balloon, ACPI on, HPET off, PM suspend disabled.
- **Dependencies:** QCOW2 disk path, usernet backend, guest-agent channel socket FD, `/dev/urandom`, q35 PCIe multi-root-port layout.
- **Integration role:** High-coverage argv fixture spanning storage/network/graphics/agent/input/timers.
- **Risks / study notes:** Many moving parts (ports, addresses, globals) make this a hotspot for benign churn; useful reference for full desktop-ish libvirt defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-graphics.x86_64-latest.xml`
- **Purpose:** Canonical expanded XML for q35 graphics profile.
- **Important symbols/config:** libosinfo metadata (Fedora 29), explicit timers/PM policy, virtio and PCIe controller graph, VNC autoport listen, QXL model memory sizing.
- **Dependencies:** libvirt schema + q35 capability set + graphics stack defaults.
- **Integration role:** XML normalization oracle for rich guest definitions.
- **Risks / study notes:** Metadata is non-functional for boot but may affect tooling expectations; good study specimen for address allocation across many buses.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-graphics.xml`
- **Purpose:** Source XML for graphical q35 guest with moderate explicit config.
- **Important symbols/config:** Declares disk, virtio NIC, VNC, QXL, guest-agent channel, RNG/balloon, ACPI/APIC and timer policy.
- **Dependencies:** Relies on libvirt for missing explicit addresses/controllers and extra defaults (watchdog, serial model details, etc.).
- **Integration role:** Input fixture to validate how a realistic desktop VM spec expands.
- **Risks / study notes:** `channel` has bind source but generated latest XML omits explicit source path detail in this fixture set; watch normalization semantics around channel endpoints.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-headless.x86_64-latest.args`
- **Purpose:** Full-featured headless q35 expected argv.
- **Important symbols/config:** No graphics/video device (`-display none`), but keeps virtio disk/net/serial, guest-agent channel, RNG, balloon, watchdog, ACPI timer tuning.
- **Dependencies:** Same core backends as graphics variant except display stack.
- **Integration role:** Regression fixture for “server/headless” default path with q35 PCIe topology.
- **Risks / study notes:** Topology differs from graphics profile (root-port numbering/slot layout); compare side-by-side to understand allocator behavior by feature set.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-headless.x86_64-latest.xml`
- **Purpose:** Expanded XML for q35 headless guest.
- **Important symbols/config:** Includes libosinfo metadata, timer/PM/lifecycle defaults, virtio storage/network/channel, no `<graphics>`/`<video>`.
- **Dependencies:** q35 defaults and libvirt normalization.
- **Integration role:** XML oracle for non-GUI machine profile generation.
- **Risks / study notes:** Presence of PS/2 input devices despite headless profile reflects defaults, not user intent; can surprise downstream consumers.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-headless.xml`
- **Purpose:** Source XML for headless q35 VM.
- **Important symbols/config:** Explicitly omits graphics/video while keeping disk/network/channel/balloon/rng.
- **Dependencies:** Depends on default expansion for PCI topology, serial model details, watchdog/audio defaults in latest XML/argv.
- **Integration role:** Input fixture testing headless path transformation.
- **Risks / study notes:** Sparse controller declarations can mask why specific root-port allocations appear later; trace with latest XML for clarity.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-minimal.x86_64-latest.abi-update.args`
- **Purpose:** ABI-update argv for minimal q35 guest.
- **Important symbols/config:** Minimal q35 PCIe roots, xHCI USB controller, virtio balloon, no display, ACPI off.
- **Dependencies:** q35 machine defaults, monitor FD socket, secret key object.
- **Integration role:** ABI stability check for smallest q35 config that still exercises PCIe default wiring.
- **Risks / study notes:** Matches non-ABI-update fixture in this snapshot; monitor for future splits when ABI policy changes.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-minimal.x86_64-latest.abi-update.xml`
- **Purpose:** ABI-update expanded XML for minimal q35.
- **Important symbols/config:** Auto-added SATA controller, 3 root ports, xHCI USB, PS/2 input defaults, ITCO watchdog, virtio balloon.
- **Dependencies:** libvirt defaulting and q35 address allocator.
- **Integration role:** XML-level ABI regression fixture for minimal q35 normalization.
- **Risks / study notes:** Even “minimal” config has many implicit defaults; useful for understanding baseline q35 platform scaffolding.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-minimal.x86_64-latest.args`
- **Purpose:** Standard expected argv for minimal q35 guest.
- **Important symbols/config:** Equivalent to ABI-update variant: root ports, xHCI, audio none, watchdog reset, balloon virtio, sandbox hardening flags.
- **Dependencies:** QEMU q35 + device models used by default-minimal profile.
- **Integration role:** Primary argv golden file for minimal q35 source XML conversion.
- **Risks / study notes:** Duplication with ABI-update raises maintenance cost; keep synchronized intentionally.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-minimal.x86_64-latest.xml`
- **Purpose:** Standard expanded XML for minimal q35.
- **Important symbols/config:** Explicit controller graph and addresses; lifecycle actions and CPU model policy added.
- **Dependencies:** libvirt canonicalization pipeline for `x86_64-latest`.
- **Integration role:** Confirms normalized XML is deterministic before argv generation.
- **Risks / study notes:** Address stability can vary if controller defaults change; treat as compatibility contract fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/x86_64-q35-minimal.xml`
- **Purpose:** Minimal source XML input for q35 machine.
- **Important symbols/config:** Only declares core VM identity/resources and emulator.
- **Dependencies:** Fully relies on libvirt defaults for devices/controllers/policies.
- **Integration role:** Simplest q35 baseline input in this group, used to validate default expansion behavior end-to-end.
- **Risks / study notes:** High implicitness is valuable for regression coverage but weak as documentation of intended hardware profile.

