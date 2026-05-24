# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-bridge-negative-index-invalid.x86_64-latest.err

Source group: `group-029814-75d1fe062f51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-bridge-many-disks.x86_64-latest.xml`
- Purpose: canonicalized domain proving libvirt can place a very large virtio-disk set by spanning multiple PCI buses via `pci-bridge`.
- Key config: ~100+ `<disk>` devices (`vda`, `vdaa`…`vdzd`) with explicit PCI addresses across buses `0x00`-`0x03`; 3 bridge controllers (`index=1..3`), `chassisNr=1..3`.
- Integration/deps/risks: depends on QEMU `pci-bridge` topology limits (slot/function space); validates address allocator behavior under near-capacity pressure and bus rollover logic.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-bridge-many-disks.xml`
- Purpose: source fixture for the same stress case, mostly without explicit controller/address metadata.
- Key config: identical disk inventory and virtio targets, but minimal controller declarations and no per-disk PCI addresses.
- Integration/deps/risks: feeds “input XML -> normalized latest XML” path; risk focus is deterministic auto-assignment when device count exceeds one bus.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-bridge-negative-index-invalid.x86_64-latest.err`
- Purpose: expected validation failure for illegal controller index.
- Key config: rejects `<controller ... index='-1'>` with non-negative constraint.
- Integration/deps/risks: parser/schema guardrail test; prevents malformed topology entering allocator.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-bridge-negative-index-invalid.xml`
- Purpose: negative input that triggers the above error.
- Key config: root PCI controller plus `pci-bridge` with `index='-1'`.
- Integration/deps/risks: validates XML numeric-domain checks early, before address assignment.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-bridge.x86_64-latest.args`
- Purpose: golden QEMU CLI output for bridge-heavy NIC topology.
- Key config: emits two `-device pci-bridge` plus 32 user-mode NICs spread from `pci.0` into `pci.1`; fixed slot addressing.
- Integration/deps/risks: verifies XML->QEMU translation and bridge fan-out; sensitive to any allocator/chassis numbering change.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-bridge.x86_64-latest.xml`
- Purpose: normalized XML for the bridge NIC stress scenario.
- Key config: two bridge controllers (`index 1,2`), many `<interface type='user'>` with explicit bus/slot mapping, plus IDE/CDROM/graphics/balloon defaults.
- Integration/deps/risks: exercises default expansion and deterministic placement; good reference for legacy `pc` bridge behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-bridge.xml`
- Purpose: source XML for the same case with fewer explicit defaults.
- Key config: two `pci-bridge` controllers and 32 interfaces, mostly model-only (some defaults implicit, e.g., missing model on one interface).
- Integration/deps/risks: validates canonicalization of implicit values (model/address/controller details).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-bus-invalid.x86_64-latest.err`
- Purpose: expected failure for out-of-range PCI bus field.
- Key config: bus `0x100` rejected (`<=0xFF` required).
- Integration/deps/risks: boundary test for PCI address parser.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-bus-invalid.xml`
- Purpose: negative input for bus overflow.
- Key config: NIC address uses `bus='0x100'`.
- Integration/deps/risks: prevents impossible BDF values from reaching QEMU layer.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-domain-invalid.x86_64-latest.err`
- Purpose: expected failure text (same bus overflow condition despite filename).
- Key config: error still flags `bus='0x100'`.
- Integration/deps/risks: indicates fixture naming/history mismatch; study note: don’t infer domain-field coverage from filename alone.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-domain-invalid.xml`
- Purpose: negative XML paired with prior error.
- Key config: interface address again has invalid bus `0x100`.
- Integration/deps/risks: duplicate-path regression guard for address validation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-expander-bus-bad-bus.x86_64-latest.err`
- Purpose: expected incompatibility error for wrong controller type.
- Key config: device at `0000:01:01.0` requires `pci-expander-bus` but attached to `pci-bridge`.
- Integration/deps/risks: tests bus-type compatibility checks (not just BDF syntax).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-expander-bus-bad-bus.xml`
- Purpose: negative topology for legacy PCI expander bus.
- Key config: mixes `pci-bridge` and `pci-expander-bus`; addressing forces placement mismatch.
- Integration/deps/risks: validates controller capability routing rules.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-expander-bus-bad-machine.x86_64-latest.err`
- Purpose: expected machine/controller model mismatch error.
- Key config: on `q35`, index-0 must be `pcie-root`, but XML uses `pci-root`.
- Integration/deps/risks: enforces machine-specific root-controller invariants.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-expander-bus-bad-machine.xml`
- Purpose: negative machine-type test for `pci-expander-bus`.
- Key config: `machine='q35'` with legacy `pci-root` and two `pxb` expander buses.
- Integration/deps/risks: catches cross-family topology mixing (`pc` vs `q35`) early.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-expander-bus-bad-node.x86_64-latest.err`
- Purpose: expected NUMA-node reference failure.
- Key config: expander bus node `1` declared but domain NUMA array effectively lacks that node.
- Integration/deps/risks: validates NUMA linkage correctness for `pxb`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-expander-bus-bad-node.xml`
- Purpose: negative input for invalid `<target><node>`.
- Key config: `pci-expander-bus` points to node 1, but domain lacks matching `<cpu><numa>`.
- Integration/deps/risks: protects against dangling topology-to-NUMA references.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-expander-bus.x86_64-latest.args`
- Purpose: golden CLI for valid legacy `pxb` expander setup.
- Key config: `-device pxb` with `bus_nr` 254 and 252; one bound to `numa_node=1`; large NIC fan-out across primary and expander buses.
- Integration/deps/risks: verifies correct QEMU device selection/flags for `pci-expander-bus` and NUMA binding.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-expander-bus.x86_64-latest.xml`
- Purpose: normalized valid `pci-expander-bus` topology.
- Key config: two `pci-expander-bus` controllers (`pxb`), explicit `busNr`, optional `<node>`, auto addresses, plus many interfaces.
- Integration/deps/risks: reference fixture for legacy expander behavior on `pc` machine.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-expander-bus.xml`
- Purpose: source fixture for prior normalized/args outputs.
- Key config: `pxb` controllers, minimal explicit addresses, many interfaces.
- Integration/deps/risks: checks default fill-in for bus numbers/addresses and CPU canonicalization.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-function-invalid.x86_64-latest.err`
- Purpose: expected failure for PCI function overflow.
- Key config: `function=0x8` rejected (`<=7`).
- Integration/deps/risks: BDF bounds test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-function-invalid.xml`
- Purpose: negative function-boundary input.
- Key config: NIC on slot `0x1f`, function `0x8`.
- Integration/deps/risks: prevents invalid multifunction encodings.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-many.x86_64-latest.args`
- Purpose: golden CLI for “many PCI devices without extra bridges” capacity case.
- Key config: dense virtio-blk placement filling most `pci.0` slots up to `0x1f`, plus base devices/video/balloon.
- Integration/deps/risks: allocator stress at single-bus limits; regression-sensitive around reserved slots.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-many.x86_64-latest.xml`
- Purpose: canonical XML for dense single-bus PCI population.
- Key config: many virtio disks with explicit addresses on bus 0 only; no `pci-bridge` controllers.
- Integration/deps/risks: complements bridge-many tests by asserting pre-bridge capacity behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-many.xml`
- Purpose: source fixture for previous dense PCI case.
- Key config: mostly explicit disk addresses already, but fewer normalized defaults than latest XML.
- Integration/deps/risks: validates consistent canonicalization while preserving authored BDF layout.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-rom-disabled-invalid.x86_64-latest.args`
- Purpose: golden CLI for legacy ROM-disable syntax.
- Key config: virtio-net generated with `romfile:""` (empty string disable form).
- Integration/deps/risks: backward-compatibility behavior test; legacy style may be confusing but still accepted.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-rom-disabled-invalid.x86_64-latest.xml`
- Purpose: normalized XML retaining deprecated ROM disable form.
- Key config: `<rom file=''/>` under interface.
- Integration/deps/risks: confirms parser keeps compatibility path while canonicalizing rest.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-rom-disabled-invalid.xml`
- Purpose: source XML explicitly documenting deprecated method.
- Key config: comment explains `<rom file=''>` is legacy; preferred is `<rom enabled='no'/>`.
- Integration/deps/risks: study note for migration guidance and legacy fixture intent.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-rom-disabled.x86_64-latest.args`
- Purpose: golden CLI for preferred ROM-disable syntax.
- Key config: still emits `romfile:""` at QEMU layer for `enabled='no'`.
- Integration/deps/risks: confirms semantic equivalence between modern XML and legacy QEMU flag mapping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-rom-disabled.x86_64-latest.xml`
- Purpose: normalized XML using recommended disable form.
- Key config: `<rom enabled='no'/>` on virtio-net.
- Integration/deps/risks: positive reference for current authoring style.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-rom-disabled.xml`
- Purpose: source fixture for preferred ROM disable.
- Key config: minimal domain with `<rom enabled='no'/>`.
- Integration/deps/risks: schema/translation coverage for non-legacy style.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-rom.x86_64-latest.args`
- Purpose: golden CLI for ROM bar/file permutations across virtio-net and VFIO hostdev.
- Key config: uses `rombar` on/off and `romfile` path; maps to both emulated NIC and `vfio-pci`.
- Integration/deps/risks: critical for passthrough compatibility; errors here can break device init/boot firmware behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-rom.x86_64-latest.xml`
- Purpose: canonicalized XML for ROM option matrix.
- Key config: interface ROM `bar='on'` / `file=...`; hostdev ROM `bar='off'` and `bar='on'+file`.
- Integration/deps/risks: reference for feature parity between virtual NICs and host PCI passthrough.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-rom.xml`
- Purpose: source ROM option fixture.
- Key config: includes both NIC and hostdev ROM subelements, with mixed explicitness.
- Integration/deps/risks: validates canonical expansion and downstream QEMU arg translation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-root-address.x86_64-latest.err`
- Purpose: expected rejection of address on root controller.
- Key config: `pci-root`/`pcie-root` must not carry explicit `<address>`.
- Integration/deps/risks: preserves topology model semantics (root is implicit anchor).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-root-address.xml`
- Purpose: negative input for root-address misuse.
- Key config: `pci-root` with explicit `domain/bus/slot/function`.
- Integration/deps/risks: schema/semantic validation for forbidden attributes.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-root-nonzero-index.x86_64-latest.err`
- Purpose: expected rejection of nonzero root index.
- Key config: root controllers must have `index='0'`.
- Integration/deps/risks: guards deterministic controller identity.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-root-nonzero-index.xml`
- Purpose: negative root-index fixture.
- Key config: `pci-root` set to index 7.
- Integration/deps/risks: catches inconsistent topology roots.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-serial-dev-chardev.x86_64-latest.args`
- Purpose: golden CLI for PCI serial device backed by host character device.
- Key config: `-chardev serial,path=/dev/ttyS2` + `-device pci-serial,chardev=...`.
- Integration/deps/risks: validates serial/console dual representation mapping to one PCI function.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-serial-dev-chardev.x86_64-latest.xml`
- Purpose: canonicalized serial+console with PCI serial target.
- Key config: `<serial type='dev'>` target `pci-serial`; matching `<console>` shares same path/address.
- Integration/deps/risks: ensures consistent port/address co-modeling for guest console plumbing.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-serial-dev-chardev.xml`
- Purpose: source fixture for PCI serial chardev mapping.
- Key config: explicit serial/console with shared PCI address.
- Integration/deps/risks: checks default/model completion in normalized output.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-slot-invalid.x86_64-latest.err`
- Purpose: expected failure for slot overflow.
- Key config: slot `0x20` rejected (`<=0x1F`).
- Integration/deps/risks: core PCI BDF range test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pci-slot-invalid.xml`
- Purpose: negative slot-boundary input.
- Key config: interface uses invalid slot `0x20`.
- Integration/deps/risks: catches invalid addressing before command line generation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-expander-bus-aarch64.aarch64-latest.args`
- Purpose: golden CLI for `pcie-expander-bus` on ARM `virt`.
- Key config: emits `-device pxb-pcie,bus_nr=254` on `pcie.0`.
- Integration/deps/risks: cross-arch coverage of expander support and machine-specific root (`pcie-root`).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-expander-bus-aarch64.aarch64-latest.xml`
- Purpose: canonical ARM XML for pxb-pcie.
- Key config: `machine='virt'`, `gic v2`, root `pcie-root`, one `pcie-expander-bus` with `busNr=254`.
- Integration/deps/risks: validates non-x86 path and high-level ARM defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-expander-bus-aarch64.xml`
- Purpose: source ARM expander fixture.
- Key config: minimal controllers without filled target/address details.
- Integration/deps/risks: canonicalization check for ARM-specific defaults and pxb-pcie model resolution.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-expander-bus-bad-bus.x86_64-latest.err`
- Purpose: expected bus-type mismatch error for PCIe expander.
- Key config: device requires `pcie-expander-bus`, but attached to controller index 1 of wrong type.
- Integration/deps/risks: validates strict PCIe controller compatibility rules.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-expander-bus-bad-bus.xml`
- Purpose: negative input provoking wrong-bus attachment.
- Key config: mix of root-port and expander with device placement on unsuitable path.
- Integration/deps/risks: ensures topology engine rejects invalid tree placements.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-expander-bus-bad-machine.x86_64-latest.err`
- Purpose: expected rejection on unsupported machine type.
- Key config: `pcie-expander-bus` not supported on `pc` machine.
- Integration/deps/risks: machine capability gating test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-expander-bus-bad-machine.xml`
- Purpose: negative machine compatibility fixture.
- Key config: `machine='pc'` with `pcie-expander-bus` and `pxb-pcie`.
- Integration/deps/risks: prevents unsupported device-model combinations.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-expander-bus.x86_64-latest.args`
- Purpose: golden CLI for large valid `q35` PCIe-expander + switch fabric.
- Key config: `pxb-pcie` root, root-port, upstream/downstream switch chain, many NICs each on dedicated downstream bus.
- Integration/deps/risks: major stress fixture for deep PCIe topology generation and deterministic bus numbering.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-expander-bus.x86_64-latest.xml`
- Purpose: canonical XML counterpart of above complex PCIe fabric.
- Key config: controllers `index 0..36` across root/expander/root-port/switch ports; interfaces mapped bus `0x04`..`0x23`.
- Integration/deps/risks: key regression fixture for large-scale PCIe graph construction.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-expander-bus.xml`
- Purpose: source XML for complex PCIe expander topology.
- Key config: many controllers/interfaces with partial addresses; explicit `node` on expander.
- Integration/deps/risks: tests default completion, model inference, and bus assignment for massive graphs.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root-port-model-generic.x86_64-latest.args`
- Purpose: golden CLI for generic root-port model normalization.
- Key config: two ports with `driver=pcie-root-port`, third with `driver=ioh3420`, multifunction packing on slot `0x1`.
- Integration/deps/risks: confirms model aliasing and mixed-model emission.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root-port-model-generic.x86_64-latest.xml`
- Purpose: canonical XML for generic/explicit root-port models.
- Key config: controller indices 1..3 with targets `port 0x8/0x9/0xa`; last model `ioh3420`.
- Integration/deps/risks: regression point for root-port model defaulting behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root-port-model-generic.xml`
- Purpose: source fixture for mixed explicit/generic root-port declarations.
- Key config: one implicit model, one explicit generic, one explicit `ioh3420`.
- Integration/deps/risks: validates canonical harmonization of equivalent declarations.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root-port-model-ioh3420.x86_64-latest.args`
- Purpose: golden CLI focused on `ioh3420` root-port usage.
- Key config: one generic `pcie-root-port` + one `ioh3420`; USB attached downstream.
- Integration/deps/risks: verifies correct driver choice for legacy Intel model.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root-port-model-ioh3420.x86_64-latest.xml`
- Purpose: canonical XML for explicit `ioh3420` root-port.
- Key config: index 2 model name `ioh3420`, target chassis/port resolved.
- Integration/deps/risks: ensures stable translation and addressing with model variant.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root-port-model-ioh3420.xml`
- Purpose: source fixture for prior case.
- Key config: root + two root ports, second with model `ioh3420`.
- Integration/deps/risks: tests model preservation through normalization.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root-port-nohotplug.x86_64-latest.args`
- Purpose: golden CLI for hotplug policy propagation.
- Key config: emits `hotplug=false/true` on root-ports and downstream switch ports where requested.
- Integration/deps/risks: guards mapping of `<target hotplug='...'>` semantics to QEMU properties.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root-port-nohotplug.x86_64-latest.xml`
- Purpose: canonical XML including per-port hotplug attributes.
- Key config: mixed `hotplug='off'`, `hotplug='on'`, and default; includes custom downstream port `0x27`.
- Integration/deps/risks: useful reference for policy inheritance/default behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root-port-nohotplug.xml`
- Purpose: source fixture for hotplug toggles.
- Key config: target-only hotplug flags on selected controllers.
- Integration/deps/risks: validates canonical expansion of missing target fields and port/chassis defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root-port-too-many.x86_64-latest.err`
- Purpose: expected internal error when PCIe slot budget is exhausted.
- Key config: no available slot to auto-add another `pcie-root-port`.
- Integration/deps/risks: capacity/allocator failure-path test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root-port-too-many.xml`
- Purpose: stress input intentionally over-requesting root ports (hundreds of controller entries).
- Key config: `q35` root plus extremely long sequence of unnamed `pcie-root-port` controllers.
- Integration/deps/risks: catches slot exhaustion behavior and avoids silent overcommit.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root-port.x86_64-latest.args`
- Purpose: golden CLI for standard q35 root-port setup with mixed model and assigned target values.
- Key config: generic root-port (`port 0x10`) + `ioh3420` (`port 0x1a`, chassis 40), USB on downstream bus.
- Integration/deps/risks: baseline for root-port translation and multifunction placement.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root-port.x86_64-latest.xml`
- Purpose: canonical XML baseline for two root ports.
- Key config: explicit target/chassis/port, SATA/USB auto controllers, video/watchdog defaults.
- Integration/deps/risks: core regression fixture for q35 PCIe controller defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root-port.xml`
- Purpose: source fixture for basic root-port behavior.
- Key config: one implicit root-port plus one explicit `ioh3420` with target overrides.
- Integration/deps/risks: checks deterministic auto-allocation around authored target metadata.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root.x86_64-latest.args`
- Purpose: golden CLI for minimal q35 root with auto-added ports/controllers.
- Key config: root + two auto root-ports to host USB and default platform devices.
- Integration/deps/risks: validates autoplug policy on q35 even with sparse input XML.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root.x86_64-latest.xml`
- Purpose: canonical XML for minimal q35 domain.
- Key config: auto-populated root-port, USB xHCI, SATA, watchdog/audio defaults.
- Integration/deps/risks: reference for default topology growth from tiny source XML.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-root.xml`
- Purpose: minimal source fixture declaring only `pcie-root`.
- Key config: no explicit downstream controllers.
- Integration/deps/risks: validates implicit controller synthesis during normalization.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-switch-downstream-port.x86_64-latest.args`
- Purpose: golden CLI for nested switch topology with multiple downstream ports.
- Key config: root-port -> upstream -> many downstream `xio3130` ports; includes second upstream branch.
- Integration/deps/risks: exercises switch model translation and port/chassis numbering consistency.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-switch-downstream-port.x86_64-latest.xml`
- Purpose: canonical XML for downstream-switch-focused topology.
- Key config: controller chain indices 1..10 with explicit downstream targets including custom `port='0x27'`.
- Integration/deps/risks: baseline for switch-controller addressing and bus fan-out behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-switch-downstream-port.xml`
- Purpose: source fixture for downstream switch cases.
- Key config: mixture of implicit and explicit downstream model/target declarations.
- Integration/deps/risks: validates default model completion and target auto-assignment.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-switch-upstream-port.x86_64-latest.args`
- Purpose: golden CLI for multiple upstream switch ports in q35.
- Key config: two root-ports feeding two `x3130-upstream` ports; USB attached via another root-port.
- Integration/deps/risks: verifies valid coexistence/order of upstream ports and separate downstream attachments.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-switch-upstream-port.x86_64-latest.xml`
- Purpose: canonical XML for upstream-switch scenario.
- Key config: controllers include root-ports (ports `0x10`, `0x11`, `0x12`) and upstream switch ports on buses 1 and 2.
- Integration/deps/risks: reference for upstream-switch addressing and auto-added platform controllers.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcie-switch-upstream-port.xml`
- Purpose: source fixture for upstream switch modeling.
- Key config: one implicit and one explicit `x3130-upstream`.
- Integration/deps/risks: validates canonicalization of model defaults and placement decisions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcihole64-gib.x86_64-latest.args`
- Purpose: golden CLI for `pcihole64` unit conversion on i440fx.
- Key config: XML GiB value becomes `-global i440FX-pcihost.pci-hole64-size=1048576K`.
- Integration/deps/risks: unit-conversion correctness test (`GiB` -> `KiB`) for machine global.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcihole64-gib.x86_64-latest.xml`
- Purpose: canonical XML for the same conversion case.
- Key config: `pci-root` contains `<pcihole64 unit='KiB'>1048576</pcihole64>`.
- Integration/deps/risks: normalization should preserve numeric equivalence across units.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcihole64-gib.xml`
- Purpose: source fixture using human-friendly unit.
- Key config: `<pcihole64 unit='GiB'>1</pcihole64>`.
- Integration/deps/risks: study note: canonical output always normalizes to KiB.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcihole64-q35.x86_64-latest.args`
- Purpose: golden CLI for q35 64-bit MMIO hole size.
- Key config: uses `-global q35-pcihost.pci-hole64-size=1048576K`.
- Integration/deps/risks: machine-specific global name differs from i440fx; regression-sensitive.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcihole64-q35.x86_64-latest.xml`
- Purpose: canonical q35 XML with root `pcie-root` `pcihole64`.
- Key config: includes root ports, SATA/USB/video defaults plus normalized KiB value.
- Integration/deps/risks: validates coexistence of pcihole64 with richer q35 topology.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcihole64-q35.xml`
- Purpose: source q35 pcihole64 fixture.
- Key config: `pcie-root` with explicit KiB `pcihole64`, minimal other devices.
- Integration/deps/risks: confirms no semantic drift between source and canonical for already-normalized units.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcihole64-virt.aarch64-latest.args`
- Purpose: golden CLI for ARM `virt` high MMIO window sizing.
- Key config: maps to machine option `highmem-mmio-size=536870912K`.
- Integration/deps/risks: cross-arch translation test (`pcihole64` -> different QEMU machine knob).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcihole64-virt.aarch64-latest.xml`
- Purpose: canonical ARM XML for very large `pcihole64`.
- Key config: `pcie-root` with `pcihole64=536870912 KiB` (512 GiB), GIC v2 enabled.
- Integration/deps/risks: verifies large-value handling and ARM-specific mapping semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcihole64-virt.xml`
- Purpose: source ARM fixture with GiB unit.
- Key config: `<pcihole64 unit='GiB'>512</pcihole64>`.
- Integration/deps/risks: checks large-unit normalization and no overflow in conversion path.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcihole64.x86_64-latest.args`
- Purpose: golden i440fx CLI for default-unit pcihole64 case.
- Key config: emits `i440FX-pcihost.pci-hole64-size=1048576K`.
- Integration/deps/risks: baseline for non-q35 x86 mapping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcihole64.x86_64-latest.xml`
- Purpose: canonical XML for standard x86 `pcihole64`.
- Key config: `pci-root` with `pcihole64 KiB` and default USB/balloon/input/audio.
- Integration/deps/risks: ties source XML to machine-global argument generation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pcihole64.xml`
- Purpose: source baseline fixture for i440fx pcihole64.
- Key config: already uses KiB value `1048576`.
- Integration/deps/risks: stable regression anchor for pcihole64 serialization path.



