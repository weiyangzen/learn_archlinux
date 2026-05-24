# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/usb-controller-default-unavailable-virt-loongarch64.loongarch64-latest.err

Source group: `group-029818-56fe852dfd60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `tpm-emulator-tpm2.x86_64-latest.args`
- Purpose/role: expected QEMU CLI emission for TPM emulator v2 test on x86_64.
- Key config: `-chardev socket ... path=/dev/test`, `-tpmdev emulator`, `-device tpm-tis`; security/sandbox flags enabled.
- Deps: QEMU TPM emulator support, libvirt XML→argv mapper, chardev socket backend.
- Risks/study: output still shows TPM wiring even when unsupported error is expected in sibling `.err`; check failure point timing.

### `tpm-emulator-tpm2.x86_64-latest.err`
- Purpose/role: negative-test oracle for unsupported TPM 2.0.
- Key config: exact message `TPM version '2.0' is not supported`.
- Deps: libvirt capability checks against QEMU TPM features.
- Risks/study: brittle to wording changes in validation path.

### `tpm-emulator-tpm2.x86_64-latest.xml`
- Purpose/role: normalized XML for TPM2 emulator backend with advanced options.
- Key config: `<backend type='emulator' version='2.0' debug='3'>`, `<encryption secret=...>`, active PCR banks, file state source.
- Deps: secret object, swtpm-like emulator semantics, libvirt XML schema.
- Risks/study: many feature gates (TPM2/encryption/PCR banks/source path) can break per-QEMU version.

### `tpm-emulator-tpm2.xml`
- Purpose/role: input fixture for TPM2 emulator definition (pre-normalization baseline).
- Key config: same TPM2 backend knobs as normalized file.
- Deps: parser/formatter compatibility for TPM2 XML.
- Risks/study: good fixture to verify XML round-trip fidelity.

### `tpm-emulator.x86_64-latest.args`
- Purpose/role: expected argv for TPM1.2 emulator case.
- Key config: same emulator transport as TPM2 case; `tpm-tis` frontend.
- Deps: QEMU TPM emulation plumbing.
- Risks/study: compare with TPM2 args to isolate version-check behavior.

### `tpm-emulator.x86_64-latest.err`
- Purpose/role: negative-test oracle for unsupported TPM 1.2.
- Key config: `TPM version '1.2' is not supported`.
- Deps: libvirt/qemu capability matrix.
- Risks/study: wording-sensitive expected error.

### `tpm-emulator.x86_64-latest.xml`
- Purpose/role: normalized XML for TPM1.2 emulator backend.
- Key config: `<backend type='emulator' version='1.2'/>`.
- Deps: TPM backend schema.
- Risks/study: model/backend accepted syntactically but may fail capability gate.

### `tpm-emulator.xml`
- Purpose/role: baseline XML fixture for TPM1.2 emulator.
- Key config: minimal emulator backend declaration.
- Deps: parser and formatter.
- Risks/study: regression anchor for default TPM emulator behavior.

### `tpm-external.x86_64-latest.args`
- Purpose/role: expected argv for external TPM backend over UNIX socket.
- Key config: external socket path `/tmp/path.sock` mapped into `-chardev` + `-tpmdev emulator`.
- Deps: external TPM service availability.
- Risks/study: “external” backend still maps to QEMU `tpmdev emulator` abstraction; easy confusion point.

### `tpm-external.x86_64-latest.xml`
- Purpose/role: normalized XML for external TPM backend.
- Key config: `<backend type='external'><source type='unix' mode='connect' path='...'/></backend>`.
- Deps: socket transport and TPM frontend device.
- Risks/study: connect/bind semantics and path lifecycle.

### `tpm-external.xml`
- Purpose/role: input fixture for external TPM backend.
- Key config: same as normalized content.
- Deps: schema parsing.
- Risks/study: useful round-trip check for source mode/path persistence.

### `tpm-no-backend-invalid.x86_64-latest.err`
- Purpose/role: parser validation oracle.
- Key config: `missing TPM device backend`.
- Deps: libvirt XML validation layer.
- Risks/study: core structural requirement test.

### `tpm-no-backend-invalid.xml`
- Purpose/role: invalid fixture (TPM device without backend child).
- Key config: empty `<tpm model='tpm-tis'>`.
- Deps: strict XML schema enforcement.
- Risks/study: ensures early XML failure before driver generation.

### `tpm-passthrough-crb.x86_64-latest.args`
- Purpose/role: expected argv for hardware TPM passthrough with CRB interface.
- Key config: `-add-fd` for TPM/cancel fds, `-tpmdev passthrough`, `-device tpm-crb`.
- Deps: host `/dev/tpm0`, fd-passing infrastructure.
- Risks/study: fdset ordering/cancel-path correctness critical.

### `tpm-passthrough-crb.x86_64-latest.xml`
- Purpose/role: normalized XML for passthrough TPM + `tpm-crb`.
- Key config: `<backend type='passthrough'><device path='/dev/tpm0'/>`.
- Deps: host TPM device and privileges.
- Risks/study: CRB vs TIS frontend choice affects guest compatibility.

### `tpm-passthrough-crb.xml`
- Purpose/role: input fixture for CRB passthrough TPM.
- Key config: same backend/device path.
- Deps: XML parser.
- Risks/study: baseline for frontend model mapping.

### `tpm-passthrough.x86_64-latest.args`
- Purpose/role: expected argv for passthrough TPM with `tpm-tis`.
- Key config: same passthrough fdset pattern; `-device tpm-tis`.
- Deps: host TPM node and fd passing.
- Risks/study: compare with CRB variant to validate frontend-specific mapping.

### `tpm-passthrough.x86_64-latest.xml`
- Purpose/role: normalized XML for TIS passthrough.
- Key config: `<tpm model='tpm-tis'>` + passthrough backend.
- Deps: host TPM and libvirt capability checks.
- Risks/study: guest OS TPM driver expectations.

### `tpm-passthrough.xml`
- Purpose/role: passthrough TIS baseline fixture.
- Key config: same as normalized.
- Deps: parser/formatter.
- Risks/study: round-trip stability.

### `tseg-explicit-size.x86_64-latest.args`
- Purpose/role: expected q35/SMM CLI with explicit TSEG.
- Key config: `-global mch.extended-tseg-mbytes=48`, `smm=on`.
- Deps: q35 machine + SMM support in QEMU.
- Risks/study: memory math and alignment constraints.

### `tseg-explicit-size.x86_64-latest.xml`
- Purpose/role: normalized XML for explicit SMM TSEG in MiB.
- Key config: `<smm state='on'><tseg unit='MiB'>48</tseg></smm>`.
- Deps: q35-only support.
- Risks/study: unit conversion correctness (KiB input vs MiB output).

### `tseg-explicit-size.xml`
- Purpose/role: input fixture for TSEG setting with implicit unit.
- Key config: `<tseg>48</tseg>`.
- Deps: default unit handling in parser.
- Risks/study: tests normalization to explicit MiB.

### `tseg-i440fx.x86_64-latest.err`
- Purpose/role: capability rejection oracle.
- Key config: `SMM TSEG is only supported with q35`.
- Deps: machine-type gating.
- Risks/study: ensures no silent fallback on i440fx.

### `tseg-i440fx.xml`
- Purpose/role: invalid fixture requesting TSEG on `pc` machine.
- Key config: SMM/TSEG on i440fx.
- Deps: validation logic.
- Risks/study: machine-specific feature enforcement.

### `tseg-invalid-size.x86_64-latest.err`
- Purpose/role: size validation oracle.
- Key config: must be divisible by 1 MiB.
- Deps: unit conversion/validation code.
- Risks/study: catches non-integral MiB values.

### `tseg-invalid-size.xml`
- Purpose/role: invalid fixture with `tseg unit='KiB'>12345`.
- Key config: non-MiB-multiple TSEG.
- Deps: parser + config validator.
- Risks/study: strong numeric edge-case test.

### `usb-bus-missing.x86_64-latest.err`
- Purpose/role: address-resolution error oracle.
- Key config: references missing USB bus index 1.
- Deps: USB topology builder.
- Risks/study: important for deterministic device placement failures.

### `usb-bus-missing.x86_64-latest.xml`
- Purpose/role: normalized failing topology fixture.
- Key config: only controller `index=0`; hub requests `bus='1'`.
- Deps: USB controller index mapping.
- Risks/study: mismatch detection between explicit address and available buses.

### `usb-bus-missing.xml`
- Purpose/role: minimal input reproducing missing USB bus.
- Key config: hub on bus 1 with only index 0 controller.
- Deps: parser + topology validator.
- Risks/study: regression guard for bus index checks.

### `usb-controller-automatic-i440fx.x86_64-latest.args`
- Purpose/role: auto-controller insertion for `pc` machine.
- Key config: auto-added `piix3-usb-uhci`.
- Deps: machine-default USB model resolver.
- Risks/study: implicit device insertion can drift with capabilities.

### `usb-controller-automatic-i440fx.x86_64-latest.xml`
- Purpose/role: normalized XML showing auto-added controller and defaults.
- Key config: `model='piix3-uhci'`, PCI root, ps2 inputs.
- Deps: default-device policy.
- Risks/study: verifies deterministic auto-enrichment.

### `usb-controller-automatic-i440fx.xml`
- Purpose/role: sparse input expecting auto USB controller.
- Key config: no explicit USB controller.
- Deps: auto-add logic.
- Risks/study: baseline for “automatic” behavior.

### `usb-controller-automatic-isapc.x86_64-latest.args`
- Purpose/role: automatic behavior on no-PCI machine.
- Key config: no USB controller emitted.
- Deps: machine capability model (`isapc` lacks PCI).
- Risks/study: confirms suppression rather than invalid insertion.

### `usb-controller-automatic-isapc.x86_64-latest.xml`
- Purpose/role: normalized XML with no USB controller.
- Key config: CPU model `486`, no PCI/USB devices.
- Deps: machine model-specific defaults.
- Risks/study: verifies conservative defaults on legacy machine.

### `usb-controller-automatic-isapc.xml`
- Purpose/role: sparse `isapc` input.
- Key config: no controller definitions.
- Deps: auto-add code path.
- Risks/study: guard against accidental PCI assumptions.

### `usb-controller-automatic-microvm.x86_64-latest.args`
- Purpose/role: automatic behavior on `microvm`.
- Key config: no USB controller args.
- Deps: machine capability table.
- Risks/study: confirms no USB auto-add when platform lacks expected PCI USB path.

### `usb-controller-automatic-microvm.x86_64-latest.xml`
- Purpose/role: normalized microvm without USB controller.
- Key config: minimal devices.
- Deps: machine defaults.
- Risks/study: checks non-USB safe defaults.

### `usb-controller-automatic-microvm.xml`
- Purpose/role: sparse microvm fixture for auto-selection.
- Key config: no explicit USB.
- Deps: controller auto-add decision logic.
- Risks/study: prevent over-eager defaults.

### `usb-controller-automatic-pseries.ppc64-latest.abi-update.args`
- Purpose/role: ABI-update variant where pseries auto USB model changed.
- Key config: `qemu-xhci` selected.
- Deps: pseries capability probing in newer ABI/QEMU.
- Risks/study: ABI-specific expected output divergence.

### `usb-controller-automatic-pseries.ppc64-latest.abi-update.xml`
- Purpose/role: normalized ABI-update XML with `qemu-xhci`.
- Key config: pseries PCI root bridge model `spapr-pci-host-bridge`.
- Deps: pseries platform + panic device defaults.
- Risks/study: compare with non-ABI-update file for compatibility changes.

### `usb-controller-automatic-pseries.ppc64-latest.args`
- Purpose/role: baseline auto USB on pseries.
- Key config: selects `pci-ohci`.
- Deps: older/default capability assumptions.
- Risks/study: demonstrates platform default drift across ABI sets.

### `usb-controller-automatic-pseries.ppc64-latest.xml`
- Purpose/role: normalized pseries automatic USB (OHCI).
- Key config: `controller model='pci-ohci'`.
- Deps: pseries model resolver.
- Risks/study: dual expected models across test matrices.

### `usb-controller-automatic-pseries.xml`
- Purpose/role: sparse pseries input expecting automatic USB.
- Key config: no explicit controller.
- Deps: auto-resolution.
- Risks/study: cross-version variance handled via separate expected outputs.

### `usb-controller-automatic-q35.x86_64-latest.args`
- Purpose/role: automatic USB on q35.
- Key config: adds root ports then `qemu-xhci`.
- Deps: PCIe topology auto-construction.
- Risks/study: root-port numbering/chassis stability critical.

### `usb-controller-automatic-q35.x86_64-latest.xml`
- Purpose/role: normalized q35 auto USB.
- Key config: `qemu-xhci` at bus `0x01`, added SATA/watchdog defaults.
- Deps: q35 device auto-layout engine.
- Risks/study: address determinism across QEMU versions.

### `usb-controller-automatic-q35.xml`
- Purpose/role: sparse q35 input.
- Key config: no controller explicit.
- Deps: auto-add policy.
- Risks/study: baseline for q35 default USB choice.

### `usb-controller-automatic-realview.aarch64-latest.args`
- Purpose/role: automatic USB on `realview-eb` aarch64.
- Key config: emits `qemu-xhci` on PCI bus.
- Deps: machine PCI support and model selection.
- Risks/study: architecture-specific defaults can diverge.

### `usb-controller-automatic-realview.aarch64-latest.xml`
- Purpose/role: normalized realview auto USB.
- Key config: `model='qemu-xhci'`, host-passthrough CPU.
- Deps: KVM/aarch64 features.
- Risks/study: portability if run without PCI-capable realview variant.

### `usb-controller-automatic-realview.xml`
- Purpose/role: sparse realview input.
- Key config: no explicit controller.
- Deps: automatic controller inference.
- Risks/study: watch for machine alias/capability changes.

### `usb-controller-automatic-s390x.s390x-latest.args`
- Purpose/role: auto behavior on s390x virtio machine.
- Key config: no USB controller emitted.
- Deps: s390 machine capability map.
- Risks/study: confirms USB not implicitly added.

### `usb-controller-automatic-s390x.s390x-latest.xml`
- Purpose/role: normalized s390x config with no USB controller.
- Key config: PCI root + panic, audio none.
- Deps: s390 defaults.
- Risks/study: architecture-specific omission correctness.

### `usb-controller-automatic-s390x.xml`
- Purpose/role: sparse s390x input.
- Key config: no USB declaration.
- Deps: auto-add logic.
- Risks/study: guard against cross-arch assumption leakage.

### `usb-controller-automatic-unavailable-pseries.ppc64-latest.abi-update.err`
- Purpose/role: failure oracle when auto USB model cannot be determined.
- Key config: internal error for `idx=0`.
- Deps: capability discovery path.
- Risks/study: internal errors indicate missing fallback handling.

### `usb-controller-automatic-unavailable-pseries.ppc64-latest.err`
- Purpose/role: same failure in non-ABI-update matrix.
- Key config: identical internal error.
- Deps: model resolver/caps DB.
- Risks/study: highlights brittle auto-detection under constrained caps.

### `usb-controller-automatic-unavailable-pseries.xml`
- Purpose/role: sparse pseries fixture for unavailable-model case.
- Key config: no controller explicit.
- Deps: auto-model detection.
- Risks/study: should fail cleanly; currently “internal error”.

### `usb-controller-automatic-unavailable-q35.x86_64-latest.args`
- Purpose/role: unavailable-model scenario still producing minimal runnable args.
- Key config: no USB controller emitted on q35.
- Deps: altered caps fixture where automatic model absent.
- Risks/study: mismatch between auto behavior and user expectation.

### `usb-controller-automatic-unavailable-q35.x86_64-latest.xml`
- Purpose/role: normalized output showing no USB added.
- Key config: SATA/pci root present, no USB.
- Deps: q35 defaults sans USB model support.
- Risks/study: useful for fallback policy validation.

### `usb-controller-automatic-unavailable-q35.xml`
- Purpose/role: sparse q35 input for unavailable automatic model.
- Key config: no controller.
- Deps: caps-driven resolver.
- Risks/study: ensure errors vs omission behavior is intentional.

### `usb-controller-automatic-unavailable-realview.aarch64-latest.err`
- Purpose/role: internal error oracle when model resolution fails.
- Key config: same `idx=0` message.
- Deps: arch-specific caps.
- Risks/study: should ideally be user-facing unsupported-config error.

### `usb-controller-automatic-unavailable-realview.xml`
- Purpose/role: sparse realview unavailable-model fixture.
- Key config: no controller.
- Deps: auto USB model resolver.
- Risks/study: tests failure mode quality.

### `usb-controller-automatic-unavailable-versatilepb.armv7l-latest.err`
- Purpose/role: unavailable auto-model error oracle.
- Key config: `Unable to determine model`.
- Deps: arm machine capability tables.
- Risks/study: internal error path regression sentinel.

### `usb-controller-automatic-unavailable-versatilepb.xml`
- Purpose/role: sparse versatilepb fixture for above failure.
- Key config: no USB controller defined.
- Deps: auto resolver.
- Risks/study: tests fallback absence.

### `usb-controller-automatic-versatilepb.armv7l-latest.args`
- Purpose/role: auto USB insertion on versatilepb.
- Key config: `qemu-xhci` added on PCI.
- Deps: PCI+USB support on this machine definition.
- Risks/study: non-x86 default choices tracked.

### `usb-controller-automatic-versatilepb.armv7l-latest.xml`
- Purpose/role: normalized armv7 auto USB.
- Key config: `model='qemu-xhci'`, pci-root added.
- Deps: arm/qemu capability matrix.
- Risks/study: architecture portability.

### `usb-controller-automatic-versatilepb.xml`
- Purpose/role: sparse input expecting automatic USB.
- Key config: no explicit controller.
- Deps: resolver.
- Risks/study: base regression fixture.

### `usb-controller-automatic-virt-aarch64.aarch64-latest.args`
- Purpose/role: auto behavior on aarch64 `virt`.
- Key config: no USB controller emitted.
- Deps: chosen policy for virt machine in this matrix.
- Risks/study: contrasts with “default” variants that do add USB.

### `usb-controller-automatic-virt-aarch64.aarch64-latest.xml`
- Purpose/role: normalized output without USB.
- Key config: only PCIe root + audio.
- Deps: virt machine defaults + GIC feature.
- Risks/study: ambiguity between automatic and default test semantics.

### `usb-controller-automatic-virt-aarch64.xml`
- Purpose/role: sparse virt-aarch64 input.
- Key config: no USB defined.
- Deps: auto-add policy.
- Risks/study: compare against default-* fixtures for policy split.

### `usb-controller-automatic-virt-loongarch64.loongarch64-latest.args`
- Purpose/role: auto behavior on loongarch64 virt.
- Key config: no USB controller emitted.
- Deps: loongarch virt default policy.
- Risks/study: potential user surprise on missing USB.

### `usb-controller-automatic-virt-loongarch64.loongarch64-latest.xml`
- Purpose/role: normalized no-USB output.
- Key config: pci-root + audio only.
- Deps: arch-specific default device policy.
- Risks/study: policy consistency across virt arches.

### `usb-controller-automatic-virt-loongarch64.xml`
- Purpose/role: sparse input for auto policy.
- Key config: no USB.
- Deps: resolver.
- Risks/study: baseline no-auto-add expectation.

### `usb-controller-automatic-virt-riscv64.riscv64-latest.args`
- Purpose/role: auto behavior on riscv64 virt.
- Key config: no USB controller emitted.
- Deps: riscv virt policy.
- Risks/study: cross-arch consistency checks.

### `usb-controller-automatic-virt-riscv64.riscv64-latest.xml`
- Purpose/role: normalized no-USB output with pci-root.
- Key config: no USB controller in devices.
- Deps: machine defaults.
- Risks/study: compare with default-* riscv fixture.

### `usb-controller-automatic-virt-riscv64.xml`
- Purpose/role: sparse riscv fixture.
- Key config: no controller.
- Deps: auto policy.
- Risks/study: regression anchor.

### `usb-controller-default-fallback-g3beige.ppc64-latest.args`
- Purpose/role: explicit “default fallback” model selection.
- Key config: unresolved generic controller becomes `pci-ohci`.
- Deps: fallback mapping for PPC machine.
- Risks/study: fallback correctness when preferred model unavailable.

### `usb-controller-default-fallback-g3beige.ppc64-latest.xml`
- Purpose/role: normalized fallback result (`pci-ohci`).
- Key config: controller index 0 model ohci.
- Deps: caps fallback logic.
- Risks/study: ensures deterministic fallback target.

### `usb-controller-default-fallback-g3beige.xml`
- Purpose/role: input uses `<controller type='usb' index='0'/>` (model omitted).
- Key config: relies on default model resolver.
- Deps: fallback logic.
- Risks/study: model-less declaration behavior.

### `usb-controller-default-fallback-mac99.ppc64-latest.args`
- Purpose/role: same fallback/default pattern on `mac99`.
- Key config: emits `pci-ohci`.
- Deps: PPC machine model mapping.
- Risks/study: parity across classic PPC machines.

### `usb-controller-default-fallback-mac99.ppc64-latest.xml`
- Purpose/role: normalized fallback output.
- Key config: `model='pci-ohci'`.
- Deps: resolver.
- Risks/study: machine-specific expected consistency.

### `usb-controller-default-fallback-mac99.xml`
- Purpose/role: model-omitted USB controller fixture.
- Key config: index only.
- Deps: default model resolution.
- Risks/study: parser+resolver round-trip.

### `usb-controller-default-fallback-mac99ppc.ppc-latest.args`
- Purpose/role: fallback model on 32-bit PPC `mac99`.
- Key config: `pci-ohci`.
- Deps: PPC32 capability mapping.
- Risks/study: arch-width-independent fallback behavior.

### `usb-controller-default-fallback-mac99ppc.ppc-latest.xml`
- Purpose/role: normalized fallback XML for PPC32.
- Key config: same ohci mapping.
- Deps: machine/caps.
- Risks/study: keep parity with PPC64 variant.

### `usb-controller-default-fallback-mac99ppc.xml`
- Purpose/role: model-less controller input.
- Key config: relies on default fallback.
- Deps: resolver.
- Risks/study: minimal fixture for conversion path.

### `usb-controller-default-fallback-powernv9.ppc64-latest.args`
- Purpose/role: fallback/default for powernv9.
- Key config: `pci-ohci`.
- Deps: powernv USB model mapping.
- Risks/study: fallback tested on non-pseries PPC family.

### `usb-controller-default-fallback-powernv9.ppc64-latest.xml`
- Purpose/role: normalized fallback XML.
- Key config: index0 `pci-ohci`.
- Deps: caps resolver.
- Risks/study: consistency with g3/mac99 patterns.

### `usb-controller-default-fallback-powernv9.xml`
- Purpose/role: input with implicit model.
- Key config: index only.
- Deps: resolver.
- Risks/study: fallback coverage.

### `usb-controller-default-fallback-realview.aarch64-latest.args`
- Purpose/role: fallback/default on realview aarch64.
- Key config: chooses `pci-ohci` (not xhci).
- Deps: fallback preference ordering.
- Risks/study: demonstrates alternate fallback model on arm platform.

### `usb-controller-default-fallback-realview.aarch64-latest.xml`
- Purpose/role: normalized fallback output.
- Key config: `model='pci-ohci'`.
- Deps: arm caps and fallback list.
- Risks/study: compare with non-fallback “default-realview” using xhci.

### `usb-controller-default-fallback-realview.xml`
- Purpose/role: model-omitted realview fixture.
- Key config: `<controller type='usb' index='0'/>`.
- Deps: resolver.
- Risks/study: fallback branch trigger.

### `usb-controller-default-fallback-versatilepb.armv7l-latest.args`
- Purpose/role: fallback/default on versatilepb.
- Key config: resolves to `pci-ohci`.
- Deps: arm caps.
- Risks/study: contrasts with default versatilepb xhci case.

### `usb-controller-default-fallback-versatilepb.armv7l-latest.xml`
- Purpose/role: normalized fallback output.
- Key config: OHCI controller.
- Deps: fallback logic.
- Risks/study: branch coverage for model choice precedence.

### `usb-controller-default-fallback-versatilepb.xml`
- Purpose/role: implicit model fixture.
- Key config: index only.
- Deps: resolver.
- Risks/study: minimal fallback trigger.

### `usb-controller-default-fallback-virt-aarch64.aarch64-latest.args`
- Purpose/role: fallback model on virt-aarch64.
- Key config: selects `nec-usb-xhci` and inserts root ports.
- Deps: capability set where `qemu-xhci` unavailable/preferred fallback.
- Risks/study: fallback may alter PCIe topology.

### `usb-controller-default-fallback-virt-aarch64.aarch64-latest.xml`
- Purpose/role: normalized fallback output with `nec-xhci`.
- Key config: root-port scaffolding + usb controller on bus 1.
- Deps: PCIe auto-layout + USB model fallback.
- Risks/study: model naming differences (`nec-xhci` vs qemu-xhci).

### `usb-controller-default-fallback-virt-aarch64.xml`
- Purpose/role: implicit USB model input.
- Key config: `<controller type='usb' index='0'/>`.
- Deps: default/fallback resolver.
- Risks/study: fallback branch validation for virt-aarch64.

### `usb-controller-default-g3beige.ppc64-latest.args`
- Purpose/role: standard default model resolution (not fallback-unavailable) on g3beige.
- Key config: emits `pci-ohci`.
- Deps: default model map.
- Risks/study: baseline for unavailable/fallback comparisons.

### `usb-controller-default-g3beige.ppc64-latest.xml`
- Purpose/role: normalized default output.
- Key config: index0 OHCI.
- Deps: controller resolver.
- Risks/study: verify stable defaults across versions.

### `usb-controller-default-g3beige.xml`
- Purpose/role: implicit model input.
- Key config: index only.
- Deps: default mapping.
- Risks/study: canonical default case.

### `usb-controller-default-i440fx.x86_64-latest.args`
- Purpose/role: default USB on x86 i440fx.
- Key config: `piix3-usb-uhci`.
- Deps: i440fx default policy.
- Risks/study: central legacy x86 USB default.

### `usb-controller-default-i440fx.x86_64-latest.xml`
- Purpose/role: normalized i440fx default output.
- Key config: ps2 inputs plus pci-root.
- Deps: defaults engine.
- Risks/study: should remain stable for ABI compatibility.

### `usb-controller-default-i440fx.xml`
- Purpose/role: implicit controller model fixture.
- Key config: `<controller type='usb' index='0'/>`.
- Deps: default resolver.
- Risks/study: baseline for error/unavailable variants.

### `usb-controller-default-isapc.x86_64-latest.err`
- Purpose/role: invalid default model on no-PCI machine.
- Key config: piix3 requires PCI; `isapc` lacks it.
- Deps: machine-capability validation.
- Risks/study: prevents invalid implicit defaults.

### `usb-controller-default-isapc.xml`
- Purpose/role: fixture provoking default-model incompatibility.
- Key config: model omitted on isapc.
- Deps: default selection + compatibility checker.
- Risks/study: ensures informative rejection.

### `usb-controller-default-mac99.ppc64-latest.args`
- Purpose/role: default model on mac99 PPC64.
- Key config: `pci-ohci`.
- Deps: PPC default map.
- Risks/study: baseline default (non-fallback) for mac99.

### `usb-controller-default-mac99.ppc64-latest.xml`
- Purpose/role: normalized default mac99 output.
- Key config: OHCI controller.
- Deps: caps/default map.
- Risks/study: compare with unavailable and fallback cases.

### `usb-controller-default-mac99.xml`
- Purpose/role: implicit-model mac99 fixture.
- Key config: index only.
- Deps: resolver.
- Risks/study: regression guard.

### `usb-controller-default-mac99ppc.ppc-latest.args`
- Purpose/role: default controller on PPC32 mac99.
- Key config: `pci-ohci`.
- Deps: default model map.
- Risks/study: parity with PPC64 behavior.

### `usb-controller-default-mac99ppc.ppc-latest.xml`
- Purpose/role: normalized default output.
- Key config: OHCI + pci root.
- Deps: mapping/resolution.
- Risks/study: ensures cross-arch consistency.

### `usb-controller-default-mac99ppc.xml`
- Purpose/role: implicit model input.
- Key config: controller index only.
- Deps: default resolver.
- Risks/study: base fixture.

### `usb-controller-default-microvm.x86_64-latest.err`
- Purpose/role: invalid default on microvm.
- Key config: default `piix3-uhci` needs PCI; microvm no PCI support.
- Deps: compatibility checker.
- Risks/study: ensures no invalid implicit add.

### `usb-controller-default-microvm.xml`
- Purpose/role: fixture for default-model incompatibility.
- Key config: model omitted on `microvm`.
- Deps: resolver + validation.
- Risks/study: checks clear unsupported-config error.

### `usb-controller-default-nousb.aarch64-latest.abi-update.err`
- Purpose/role: ABI-update negative oracle for no-PCI environment.
- Key config: `No PCI buses available`.
- Deps: bus creation/path in ABI-update matrix.
- Risks/study: different error class vs non-ABI file.

### `usb-controller-default-nousb.aarch64-latest.err`
- Purpose/role: non-ABI error oracle for no-PCI machine.
- Key config: chosen model requires PCI on `collie`.
- Deps: default model pick + machine caps.
- Risks/study: dual expected errors across matrices.

### `usb-controller-default-nousb.xml`
- Purpose/role: fixture with model-omitted USB on non-PCI machine (`collie`).
- Key config: explicit comment indicates machine chosen for no implicit USB.
- Deps: default resolver, bus allocator.
- Risks/study: catches platform where no legal USB controller can be instantiated.

### `usb-controller-default-powernv9.ppc64-latest.args`
- Purpose/role: default USB on powernv9.
- Key config: `pci-ohci`.
- Deps: powernv default map.
- Risks/study: baseline for fallback/unavailable comparisons.

### `usb-controller-default-powernv9.ppc64-latest.xml`
- Purpose/role: normalized default output.
- Key config: OHCI at pci 0:1.0.
- Deps: resolver.
- Risks/study: deterministic address check.

### `usb-controller-default-powernv9.xml`
- Purpose/role: implicit model fixture.
- Key config: model omitted.
- Deps: default map.
- Risks/study: standard default regression anchor.

### `usb-controller-default-pseries.ppc64-latest.abi-update.args`
- Purpose/role: ABI-update default model on pseries.
- Key config: `qemu-xhci` selected.
- Deps: updated capabilities.
- Risks/study: expected ABI drift across pseries defaults.

### `usb-controller-default-pseries.ppc64-latest.abi-update.xml`
- Purpose/role: normalized ABI-update output.
- Key config: usb model `qemu-xhci`, spapr root bridge.
- Deps: pseries + updated caps.
- Risks/study: compatibility tracking across libvirt baselines.

### `usb-controller-default-pseries.ppc64-latest.args`
- Purpose/role: baseline default pseries model.
- Key config: `pci-ohci`.
- Deps: legacy/default caps set.
- Risks/study: compare directly with abi-update counterpart.

### `usb-controller-default-pseries.ppc64-latest.xml`
- Purpose/role: normalized default pseries (OHCI).
- Key config: OHCI, spapr PCI root, panic.
- Deps: pseries device defaults.
- Risks/study: multiple expected outcomes by ABI profile.

### `usb-controller-default-pseries.xml`
- Purpose/role: implicit model input for pseries.
- Key config: index-only controller.
- Deps: default resolver.
- Risks/study: regression base.

### `usb-controller-default-q35.x86_64-latest.args`
- Purpose/role: explicit default model on q35 needing PCIe bridgeing.
- Key config: adds root ports + `pcie-pci-bridge`; places `piix3-usb-uhci` on secondary PCI bus.
- Deps: PCIe-to-PCI bridging logic.
- Risks/study: complex addressing and bridge creation order.

### `usb-controller-default-q35.x86_64-latest.xml`
- Purpose/role: normalized q35 default output with bridge.
- Key config: usb at bus `0x02`, extra `pcie-to-pci-bridge`.
- Deps: bus allocator and controller placement.
- Risks/study: fragile to topology algorithm changes.

### `usb-controller-default-q35.xml`
- Purpose/role: model-omitted q35 fixture.
- Key config: implicit default controller.
- Deps: default resolver + topology builder.
- Risks/study: core case for legacy controller on PCIe machine.

### `usb-controller-default-realview.aarch64-latest.args`
- Purpose/role: default model on realview.
- Key config: `qemu-xhci`.
- Deps: platform caps and default preference.
- Risks/study: contrast with fallback-realview OHCI fixture.

### `usb-controller-default-realview.aarch64-latest.xml`
- Purpose/role: normalized default output.
- Key config: xhci controller plus pci-root.
- Deps: aarch64 realview defaults.
- Risks/study: default model drift can impact tests.

### `usb-controller-default-realview.xml`
- Purpose/role: implicit model input.
- Key config: model omitted.
- Deps: resolver.
- Risks/study: baseline default path.

### `usb-controller-default-s390x.s390x-latest.args`
- Purpose/role: default behavior on s390x where USB “none” is explicit.
- Key config: no USB device flags emitted despite XML `model='none'`.
- Deps: s390 driver mapping.
- Risks/study: implicit “disabled USB” semantics.

### `usb-controller-default-s390x.s390x-latest.xml`
- Purpose/role: normalized XML explicitly sets `model='none'`.
- Key config: `<controller type='usb' ... model='none'/>`.
- Deps: s390 defaults and serializer.
- Risks/study: distinguishes “absent” vs “disabled”.

### `usb-controller-default-s390x.xml`
- Purpose/role: input with model omitted.
- Key config: index-only USB controller.
- Deps: default resolver on s390.
- Risks/study: expected conversion to `model='none'`.

### `usb-controller-default-unavailable-g3beige.ppc64-latest.err`
- Purpose/role: unavailable default-model error oracle.
- Key config: internal error cannot determine model.
- Deps: caps DB intentionally lacks suitable USB model.
- Risks/study: internal error quality concern.

### `usb-controller-default-unavailable-g3beige.xml`
- Purpose/role: input for unavailable default model on g3beige.
- Key config: index-only controller.
- Deps: default model resolver.
- Risks/study: fallback path absent/disabled.

### `usb-controller-default-unavailable-i440fx.x86_64-latest.err`
- Purpose/role: unavailable default model oracle on x86 pc.
- Key config: same internal error.
- Deps: intentionally constrained capabilities.
- Risks/study: tests robustness when no default model exists.

### `usb-controller-default-unavailable-i440fx.xml`
- Purpose/role: fixture for above case.
- Key config: implicit model.
- Deps: resolver.
- Risks/study: expected graceful unsupported error, currently internal.

### `usb-controller-default-unavailable-mac99.ppc64-latest.err`
- Purpose/role: unavailable model error.
- Key config: cannot determine model idx0.
- Deps: caps constraints.
- Risks/study: repeated internal-error pattern.

### `usb-controller-default-unavailable-mac99.xml`
- Purpose/role: trigger fixture for mac99 unavailable path.
- Key config: model omitted.
- Deps: resolver.
- Risks/study: fallback behavior verification.

### `usb-controller-default-unavailable-mac99ppc.ppc-latest.err`
- Purpose/role: unavailable model oracle (PPC32).
- Key config: same internal error.
- Deps: caps data.
- Risks/study: cross-arch same failure semantics.

### `usb-controller-default-unavailable-mac99ppc.xml`
- Purpose/role: PPC32 unavailable fixture.
- Key config: index-only controller.
- Deps: resolver.
- Risks/study: baseline negative-case.

### `usb-controller-default-unavailable-powernv9.ppc64-latest.err`
- Purpose/role: unavailable model oracle.
- Key config: internal idx0 error.
- Deps: caps matrix.
- Risks/study: ensure no crash beyond error emission.

### `usb-controller-default-unavailable-powernv9.xml`
- Purpose/role: trigger fixture.
- Key config: no model specified.
- Deps: resolver.
- Risks/study: fallback absence semantics.

### `usb-controller-default-unavailable-pseries.ppc64-latest.err`
- Purpose/role: unavailable model oracle.
- Key config: internal error.
- Deps: caps resolver.
- Risks/study: pseries variant coverage.

### `usb-controller-default-unavailable-pseries.xml`
- Purpose/role: trigger fixture for pseries unavailable default.
- Key config: index-only.
- Deps: resolver.
- Risks/study: negative-path consistency.

### `usb-controller-default-unavailable-q35.x86_64-latest.err`
- Purpose/role: unavailable default model on q35.
- Key config: internal error for idx0.
- Deps: caps + model selection.
- Risks/study: complex q35 topology path still should fail predictably.

### `usb-controller-default-unavailable-q35.xml`
- Purpose/role: q35 unavailable trigger.
- Key config: model omitted.
- Deps: resolver.
- Risks/study: no-model handling.

### `usb-controller-default-unavailable-realview.aarch64-latest.err`
- Purpose/role: unavailable default model oracle on realview.
- Key config: internal error.
- Deps: arm caps matrix.
- Risks/study: user-facing error quality issue.

### `usb-controller-default-unavailable-realview.xml`
- Purpose/role: realview unavailable trigger fixture.
- Key config: model omitted.
- Deps: resolver.
- Risks/study: consistent failure path.

### `usb-controller-default-unavailable-versatilepb.armv7l-latest.err`
- Purpose/role: unavailable default model oracle.
- Key config: internal error idx0.
- Deps: armv7 caps.
- Risks/study: architecture negative-path coverage.

### `usb-controller-default-unavailable-versatilepb.xml`
- Purpose/role: armv7 unavailable trigger.
- Key config: model omitted.
- Deps: resolver.
- Risks/study: baseline invalid capability behavior.

### `usb-controller-default-unavailable-virt-aarch64.aarch64-latest.err`
- Purpose/role: unavailable default model on virt-aarch64.
- Key config: internal error.
- Deps: capabilities.
- Risks/study: ensure deterministic failure text.

### `usb-controller-default-unavailable-virt-aarch64.xml`
- Purpose/role: trigger fixture.
- Key config: index-only USB controller.
- Deps: resolver.
- Risks/study: no fallback present.

### `usb-controller-default-unavailable-virt-loongarch64.loongarch64-latest.err`
- Purpose/role: unavailable model oracle.
- Key config: same internal error.
- Deps: loongarch caps.
- Risks/study: consistent behavior across virt arches.

### `usb-controller-default-unavailable-virt-loongarch64.xml`
- Purpose/role: trigger fixture.
- Key config: index-only USB.
- Deps: resolver.
- Risks/study: negative-case coverage.

### `usb-controller-default-unavailable-virt-riscv64.riscv64-latest.err`
- Purpose/role: unavailable model oracle.
- Key config: internal error idx0.
- Deps: riscv caps.
- Risks/study: cross-arch parity.

### `usb-controller-default-unavailable-virt-riscv64.xml`
- Purpose/role: trigger fixture for riscv.
- Key config: model omitted.
- Deps: resolver.
- Risks/study: guards error-path stability.

### `usb-controller-default-versatilepb.armv7l-latest.args`
- Purpose/role: default controller on versatilepb.
- Key config: uses `qemu-xhci`.
- Deps: arm machine + caps.
- Risks/study: contrasts fallback variant (OHCI).

### `usb-controller-default-versatilepb.armv7l-latest.xml`
- Purpose/role: normalized default output.
- Key config: xhci model and pci-root.
- Deps: model resolution.
- Risks/study: expected model depends on capability profile.

### `usb-controller-default-versatilepb.xml`
- Purpose/role: input with implicit model.
- Key config: index-only controller.
- Deps: resolver.
- Risks/study: default path baseline.

### `usb-controller-default-virt-aarch64.aarch64-latest.args`
- Purpose/role: default USB on virt-aarch64.
- Key config: auto root ports + `qemu-xhci`.
- Deps: PCIe layout and USB model support.
- Risks/study: address churn risk.

### `usb-controller-default-virt-aarch64.aarch64-latest.xml`
- Purpose/role: normalized default virt-aarch64 output.
- Key config: xhci at bus1 with root ports.
- Deps: topology builder.
- Risks/study: compare with unavailable/fallback variants.

### `usb-controller-default-virt-aarch64.xml`
- Purpose/role: input fixture for above.
- Key config: model omitted.
- Deps: resolver.
- Risks/study: core default behavior test.

### `usb-controller-default-virt-loongarch64.loongarch64-latest.args`
- Purpose/role: default USB on loongarch virt.
- Key config: root ports + `qemu-xhci`.
- Deps: PCIe and xhci support.
- Risks/study: topology determinism.

### `usb-controller-default-virt-loongarch64.loongarch64-latest.xml`
- Purpose/role: normalized default output.
- Key config: xhci + pcie-root-port devices.
- Deps: bus allocator.
- Risks/study: cross-arch consistency with aarch64/riscv patterns.

### `usb-controller-default-virt-loongarch64.xml`
- Purpose/role: implicit model input.
- Key config: index-only USB controller.
- Deps: resolver.
- Risks/study: baseline.

### `usb-controller-default-virt-riscv64.riscv64-latest.args`
- Purpose/role: default USB on riscv virt.
- Key config: root ports + `qemu-xhci`.
- Deps: PCIe topology support.
- Risks/study: architecture-specific address stability.

### `usb-controller-default-virt-riscv64.riscv64-latest.xml`
- Purpose/role: normalized default output.
- Key config: xhci + root ports + memballoon none.
- Deps: model resolver and topology engine.
- Risks/study: validates full placement path.

### `usb-controller-default-virt-riscv64.xml`
- Purpose/role: implicit model fixture.
- Key config: index-only USB.
- Deps: resolver.
- Risks/study: baseline regression anchor.

### `usb-controller-ich9-autoassign.x86_64-latest.args`
- Purpose/role: automatic placement for ICH9 EHCI+UHCI companions with USB peripherals.
- Key config: EHCI at `0x4.7`; three companions; auto-added hubs and USB mice.
- Deps: companion grouping logic and USB port allocator.
- Risks/study: ordering/port assignment correctness under mixed devices.

### `usb-controller-ich9-autoassign.x86_64-latest.xml`
- Purpose/role: normalized XML confirming auto-assigned companions and hubs.
- Key config: four controllers index0 with `master startport` mapping; hubs inserted.
- Deps: parser + auto-add + serializer.
- Risks/study: validates implicit hub creation thresholds.

### `usb-controller-ich9-autoassign.xml`
- Purpose/role: input fixture with explicit ICH9 controllers and USB devices requiring autoassign.
- Key config: multiple hubs/mice without full addresses.
- Deps: auto port/address allocator.
- Risks/study: checks deterministic auto placement.

### `usb-controller-ich9-companion.x86_64-latest.args`
- Purpose/role: expected argv for explicit ICH9 companion set.
- Key config: EHCI + UHCI1/2/3 linked via `masterbus`.
- Deps: QEMU ICH9 USB device models.
- Risks/study: companion completeness required for valid topology.

### `usb-controller-ich9-companion.x86_64-latest.xml`
- Purpose/role: normalized ICH9 companion configuration.
- Key config: all companion controllers present, startports 0/2/4.
- Deps: XML-to-CLI mapping.
- Risks/study: ensure companion semantics preserved in round-trip.

### `usb-controller-ich9-companion.xml`
- Purpose/role: baseline fixture for full ICH9 companion stack.
- Key config: explicit addresses and master attributes.
- Deps: parser/formatter.
- Risks/study: reference case for ICH9-related negatives.

### `usb-controller-ich9-ehci-addr.x86_64-latest.args`
- Purpose/role: address-assignment stress test with mixed order of EHCI/UHCI groups.
- Key config: three EHCI groups (`usb`,`usb1`,`usb2`) plus companion mapping.
- Deps: matching algorithm between EHCI masters and UHCI companions.
- Risks/study: ordering independence is key; wrong pairing breaks ports.

### `usb-controller-ich9-ehci-addr.x86_64-latest.xml`
- Purpose/role: normalized result showing properly grouped indices 0/1/2.
- Key config: companions sorted under correct index and slot/function.
- Deps: normalization and sorting rules.
- Risks/study: deterministic index mapping under scrambled input.

### `usb-controller-ich9-ehci-addr.xml`
- Purpose/role: intentionally shuffled input for grouping logic.
- Key config: out-of-order controller declarations and partial master attrs.
- Deps: robust controller reconciliation.
- Risks/study: high-value parser/normalizer edge case.

### `usb-controller-ich9-no-companion.x86_64-latest.err`
- Purpose/role: validation oracle for orphan UHCI companion.
- Key config: `No master USB controller specified`.
- Deps: ICH9 companion validation.
- Risks/study: catches incomplete controller sets.

### `usb-controller-ich9-no-companion.xml`
- Purpose/role: invalid fixture with lone `ich9-uhci2`.
- Key config: has `master startport` but no EHCI master.
- Deps: topology validator.
- Risks/study: structural integrity guard.

### `usb-controller-nec-xhci-autoassign.x86_64-latest.args`
- Purpose/role: NEC xHCI auto-port allocation with hubs and mice.
- Key config: `nec-usb-xhci p2=8 p3=8`; hubs/mice on ports 1..5.
- Deps: NEC xHCI model support and port allocator.
- Risks/study: mapping between XML `ports='8'` and QEMU `p2/p3` params.

### `usb-controller-nec-xhci-autoassign.x86_64-latest.xml`
- Purpose/role: normalized autoassign output for NEC xHCI.
- Key config: `model='nec-xhci' ports='8'`, inserted hubs and USB inputs.
- Deps: xHCI and USB tree allocator.
- Risks/study: implicit port assignment consistency.

### `usb-controller-nec-xhci-autoassign.xml`
- Purpose/role: input fixture for NEC xHCI with devices requiring port assignment.
- Key config: controller + hubs/mice.
- Deps: parser and auto placement.
- Risks/study: baseline for xHCI autoassign branch.

### `usb-controller-nec-xhci-limit.x86_64-latest.err`
- Purpose/role: boundary check oracle for NEC xHCI ports.
- Key config: max 15 ports.
- Deps: controller model constraints.
- Risks/study: ensures strict upper bound enforcement.

### `usb-controller-nec-xhci-limit.xml`
- Purpose/role: invalid fixture setting `ports='16'`.
- Key config: exceeds allowed range.
- Deps: validator.
- Risks/study: numeric limit test.

### `usb-controller-nec-xhci-unavailable.x86_64-latest.err`
- Purpose/role: capability-gating oracle.
- Key config: `nec-xhci not supported in this QEMU binary`.
- Deps: caps detection.
- Risks/study: unavailable-model messaging.

### `usb-controller-nec-xhci-unavailable.xml`
- Purpose/role: fixture requiring unavailable model.
- Key config: explicit `model='nec-xhci'`.
- Deps: capability check.
- Risks/study: explicit-model error path.

### `usb-controller-nec-xhci.x86_64-latest.args`
- Purpose/role: standard NEC xHCI config on q35.
- Key config: `-device nec-usb-xhci ... bus=pcie.0`.
- Deps: NEC xHCI support and q35 PCIe.
- Risks/study: placement on root bus vs bridged buses.

### `usb-controller-nec-xhci.x86_64-latest.xml`
- Purpose/role: normalized NEC xHCI output.
- Key config: controller on slot 0x01, plus q35 defaults.
- Deps: serializer and q35 defaults.
- Risks/study: good baseline for unavailable/limit variants.

### `usb-controller-nec-xhci.xml`
- Purpose/role: input fixture for NEC xHCI.
- Key config: explicit model + address.
- Deps: parser/caps.
- Risks/study: canonical explicit model case.

### `usb-controller-piix3.x86_64-latest.args`
- Purpose/role: explicit PIIX3 UHCI controller case.
- Key config: `-device piix3-usb-uhci`.
- Deps: legacy USB controller support.
- Risks/study: foundational legacy USB mapping.

### `usb-controller-piix3.x86_64-latest.xml`
- Purpose/role: normalized PIIX3 output.
- Key config: model + fixed PCI address.
- Deps: x86 pc defaults.
- Risks/study: canonical reference for many auto/default tests.

### `usb-controller-piix3.xml`
- Purpose/role: input fixture for explicit PIIX3 model.
- Key config: `<controller ... model='piix3-uhci'/>`.
- Deps: parser.
- Risks/study: baseline explicit model.

### `usb-controller-qemu-xhci-limit.x86_64-latest.err`
- Purpose/role: boundary check for `qemu-xhci` ports.
- Key config: max 15.
- Deps: model constraints.
- Risks/study: limit parity with NEC xHCI.

### `usb-controller-qemu-xhci-limit.xml`
- Purpose/role: invalid fixture `ports='16'`.
- Key config: exceeds supported range.
- Deps: validator.
- Risks/study: numeric bounds regression.

### `usb-controller-qemu-xhci.x86_64-latest.args`
- Purpose/role: explicit qemu-xhci controller emission.
- Key config: QEMU args use `p2/p3`; XML `ports=8`.
- Deps: xHCI support.
- Risks/study: translation from abstract port count to qemu params.

### `usb-controller-qemu-xhci.x86_64-latest.xml`
- Purpose/role: normalized qemu-xhci output.
- Key config: `model='qemu-xhci' ports='8'`.
- Deps: serializer + capability checks.
- Risks/study: useful for model naming/param mapping regressions.

### `usb-controller-qemu-xhci.xml`
- Purpose/role: input fixture for explicit qemu-xhci.
- Key config: controller with `ports='8'`.
- Deps: parser.
- Risks/study: baseline explicit xHCI case.

### `usb-hub-autoadd-deluxe.x86_64-latest.args`
- Purpose/role: deep USB tree auto-hub expansion under heavy USB input count.
- Key config: many auto-added hubs/tablets with hierarchical ports (`1.1.8`, etc.).
- Deps: USB topology allocator and hub autoinsert logic.
- Risks/study: stress test for maximum branching and deterministic paths.

### `usb-hub-autoadd-deluxe.x86_64-latest.xml`
- Purpose/role: normalized result of deluxe auto-hub expansion.
- Key config: many USB input devices; hubs implied via addressing.
- Deps: allocator + serializer.
- Risks/study: high complexity; prone to ordering/path regressions.

### `usb-hub-autoadd-deluxe.xml`
- Purpose/role: input requiring extensive auto hub insertion.
- Key config: many USB tablet/mouse devices without full manual topology.
- Deps: auto-hub logic.
- Risks/study: capacity/placement edge-case fixture.

### `usb-hub-autoadd.x86_64-latest.args`
- Purpose/role: moderate auto-hub insertion test.
- Key config: one explicit hub + auto addressing for additional devices.
- Deps: USB tree builder.
- Risks/study: checks mix of explicit and implicit hub use.

### `usb-hub-autoadd.x86_64-latest.xml`
- Purpose/role: normalized auto-hub output.
- Key config: explicit hub at port1 plus auto hub and devices.
- Deps: allocator.
- Risks/study: deterministic port assignment with partial explicit topology.

### `usb-hub-autoadd.xml`
- Purpose/role: input for moderate auto-hub behavior.
- Key config: USB mice/tablet and one hub.
- Deps: auto-address/hub insertion.
- Risks/study: baseline autoadd scenario.

### `usb-hub-conflict.x86_64-latest.err`
- Purpose/role: collision detection oracle.
- Key config: duplicate USB address bus0 port1.
- Deps: address uniqueness validator.
- Risks/study: prevents overlapping topology nodes.

### `usb-hub-conflict.xml`
- Purpose/role: invalid fixture with hub and mouse at same port.
- Key config: both use `bus=0 port=1`.
- Deps: USB address validator.
- Risks/study: conflict handling path.

### `usb-hub-nonexistent.x86_64-latest.err`
- Purpose/role: parent-hub existence validation oracle.
- Key config: no hub at path `1.2.3`.
- Deps: topology path resolver.
- Risks/study: verifies hierarchical path validation.

### `usb-hub-nonexistent.xml`
- Purpose/role: invalid fixture referencing deep port without intermediate hubs.
- Key config: mouse at `port='1.2.3'` only.
- Deps: USB path resolver.
- Risks/study: catches missing ancestor hubs.

### `usb-hub.x86_64-latest.args`
- Purpose/role: explicit single USB hub mapping.
- Key config: PIIX3 controller + `usb-hub port=1`.
- Deps: hub device model.
- Risks/study: basic explicit hub case.

### `usb-hub.x86_64-latest.xml`
- Purpose/role: normalized XML for explicit hub.
- Key config: `<hub type='usb'><address ... port='1'/>`.
- Deps: parser/serializer.
- Risks/study: baseline for conflict/nonexistent variants.

### `usb-hub.xml`
- Purpose/role: input fixture for explicit hub.
- Key config: hub at bus0 port1.
- Deps: USB address mapping.
- Risks/study: round-trip anchor.

### `usb-long-port-path.x86_64-latest.args`
- Purpose/role: valid deep USB port path handling (up to 4 levels).
- Key config: chained hubs `1 -> 1.1 -> 1.1.1 -> 1.1.1.1`.
- Deps: parser for dotted port syntax and hub chain generation.
- Risks/study: path-length boundary (just below invalid case).

### `usb-long-port-path.x86_64-latest.xml`
- Purpose/role: normalized deep path result.
- Key config: four hubs with nested ports.
- Deps: path serializer.
- Risks/study: useful for max supported depth confirmation.

### `usb-long-port-path.xml`
- Purpose/role: input fixture for deep but valid port paths.
- Key config: explicit chain with controller address.
- Deps: parser + topology resolver.
- Risks/study: boundary-adjacent to too-long invalid case.

### `usb-none-hub.x86_64-latest.err`
- Purpose/role: invalid use oracle when USB disabled.
- Key config: cannot add hub with `model='none'`.
- Deps: USB-disabled state enforcement.
- Risks/study: prevents contradictory configs.

### `usb-none-hub.xml`
- Purpose/role: fixture with disabled USB plus hub.
- Key config: `<controller model='none'/>` + `<hub>`.
- Deps: consistency validator.
- Risks/study: ensures strict domain-level USB disable behavior.

### `usb-none-other.x86_64-latest.err`
- Purpose/role: invalid config oracle for adding controller when USB disabled.
- Key config: “Can't add another USB controller”.
- Deps: controller conflict/disable logic.
- Risks/study: ordering and index handling with `model='none'`.

### `usb-none-other.xml`
- Purpose/role: conflicting controllers fixture.
- Key config: one `model='none'` then another USB controller.
- Deps: validator.
- Risks/study: ensures mutually exclusive semantics.

### `usb-none-usbtablet.x86_64-latest.err`
- Purpose/role: invalid USB input with USB disabled.
- Key config: cannot add USB tablet.
- Deps: USB-disabled checks for device classes.
- Risks/study: class-specific enforcement.

### `usb-none-usbtablet.xml`
- Purpose/role: fixture combining `model='none'` with usb tablet input.
- Key config: `<input type='tablet' bus='usb'/>`.
- Deps: validator.
- Risks/study: domain-wide disable propagation.

### `usb-none.x86_64-latest.args`
- Purpose/role: expected argv for USB-disabled domain.
- Key config: no USB controller device emitted.
- Deps: disable-state to argv translation.
- Risks/study: ensure no accidental implicit USB add.

### `usb-none.x86_64-latest.xml`
- Purpose/role: normalized USB-disabled XML.
- Key config: `<controller type='usb' model='none'/>`.
- Deps: serializer defaults.
- Risks/study: explicit disabled state persists.

### `usb-none.xml`
- Purpose/role: baseline input for disabled USB.
- Key config: model `none`.
- Deps: parser/serializer.
- Risks/study: core toggle behavior.

### `usb-port-autoassign.x86_64-latest.args`
- Purpose/role: auto-port assignment with partial explicit addresses.
- Key config: two hubs, mice mapped to `1.1/1.2/1.3`.
- Deps: USB port allocator.
- Risks/study: interplay of explicit and implicit port reservation.

### `usb-port-autoassign.x86_64-latest.xml`
- Purpose/role: normalized autoassigned topology.
- Key config: one hub explicit at port1, second hub auto-addressed.
- Deps: allocator + serializer.
- Risks/study: deterministic outcome with mixed explicit nodes.

### `usb-port-autoassign.xml`
- Purpose/role: input for above autoassign behavior.
- Key config: interleaved hub/input declarations.
- Deps: topology builder.
- Risks/study: ordering robustness.

### `usb-port-missing.x86_64-latest.args`
- Purpose/role: default-port fill-in behavior when `port` omitted.
- Key config: hubs and mouse assigned to concrete ports in output args.
- Deps: default USB port allocation.
- Risks/study: ensures missing-port not treated as invalid when allocatable.

### `usb-port-missing.x86_64-latest.xml`
- Purpose/role: normalized output where missing port attrs are resolved.
- Key config: addresses show bus but no explicit source ports in input.
- Deps: allocator.
- Risks/study: implicit assignment determinism.

### `usb-port-missing.xml`
- Purpose/role: input fixture with incomplete USB addresses (`bus` only).
- Key config: missing `port` on hub/input addresses.
- Deps: parser allows partial addr + allocator fills gaps.
- Risks/study: partial-address semantics clarity.

### `usb-ports-out-of-range.x86_64-latest.err`
- Purpose/role: range validation oracle.
- Key config: requested `1.9` absent.
- Deps: controller/hub port capacity rules (typically 8 ports).
- Risks/study: catches invalid downstream port numbers.

### `usb-ports-out-of-range.xml`
- Purpose/role: invalid fixture with out-of-range child port.
- Key config: hub at `1`; another hub at `1.9`.
- Deps: hierarchical port range validation.
- Risks/study: boundary enforcement.

### `usb-ports.x86_64-latest.args`
- Purpose/role: explicit hierarchical port mapping success case.
- Key config: hubs at `1` and `1.2`; mice at `1.1`, `1.2.1`, `1.2.2`.
- Deps: USB tree resolver.
- Risks/study: verifies nested addressing in argv.

### `usb-ports.x86_64-latest.xml`
- Purpose/role: normalized XML preserving explicit multi-level ports.
- Key config: full address paths on hubs and mice.
- Deps: parser/serializer.
- Risks/study: reference for nested port syntax validity.

### `usb-ports.xml`
- Purpose/role: input baseline for explicit nested ports.
- Key config: same hierarchy as normalized.
- Deps: topology validation.
- Risks/study: stable positive control.

### `usb-redir-boot.x86_64-latest.args`
- Purpose/role: usb-redir devices with boot priorities over spice/tcp channels.
- Key config: ICH9 USB stack, `usb-redir` with `bootindex=1/2`, SPICE graphics/audio.
- Deps: usbredir, spicevmc, ich9 companions.
- Risks/study: boot order interaction with redirect devices.

### `usb-redir-boot.x86_64-latest.xml`
- Purpose/role: normalized XML for redirection devices with boot order.
- Key config: `<redirdev ...><boot order='N'/>`.
- Deps: graphics/spice stack for spicevmc redir.
- Risks/study: boot-order serialization consistency.

### `usb-redir-boot.xml`
- Purpose/role: input fixture for boot-indexed redirdev.
- Key config: tcp and spicevmc redir entries with boot order.
- Deps: parser + translator.
- Risks/study: check boot order preserved across backends.

### `usb-redir-filter-version.x86_64-latest.args`
- Purpose/role: filter translation with version normalization for usbredir.
- Key config: `filter` string includes versions `0x0109`/`0x0940`.
- Deps: usbredir filter encoder + spicevmc.
- Risks/study: hex/decimal version formatting conversions can drift.

### `usb-redir-filter-version.x86_64-latest.xml`
- Purpose/role: normalized XML filter entries with human-readable versions.
- Key config: versions become `1.09` and `9.40`; trailing deny rule.
- Deps: redirfilter parser/formatter.
- Risks/study: numeric precision/format semantics (e.g., `9.4` vs `9.40`).

### `usb-redir-filter-version.xml`
- Purpose/role: input filter fixture stressing version formatting.
- Key config: includes `version='9.4'` in XML.
- Deps: parser/normalizer.
- Risks/study: verifies canonicalization rules.

### `usb-redir-filter.x86_64-latest.args`
- Purpose/role: usbredir filter round-trip for single allowed rule + deny all.
- Key config: filter string with one allow tuple and wildcard deny.
- Deps: ich9 USB stack + spice.
- Risks/study: tuple encoding correctness critical for security policy.

### `usb-redir-filter.x86_64-latest.xml`
- Purpose/role: normalized XML of filter rules.
- Key config: one specific allow rule, one generic deny.
- Deps: filter translation layer.
- Risks/study: ensure wildcard deny not lost.

### `usb-redir-filter.xml`
- Purpose/role: input filter fixture with explicit wildcard `-1` values.
- Key config: XML contains two usbdev rules.
- Deps: parser should collapse wildcard rule to `<usbdev allow='no'/>`.
- Risks/study: semantic equivalence mapping.

### `usb-redir-unix.x86_64-latest.args`
- Purpose/role: usb redirection over UNIX sockets (connect and bind).
- Key config: one `-chardev socket path=...`, one fd-backed server chardev.
- Deps: unix socket transport and fd passing.
- Risks/study: server/bind endpoint path handling.

### `usb-redir-unix.x86_64-latest.xml`
- Purpose/role: normalized XML for unix redirdev sources.
- Key config: two `<redirdev type='unix'>` with `mode='connect'` and `mode='bind'`.
- Deps: usbredir and socket backends.
- Risks/study: source mode fidelity across CLI/XML.

### `usb-redir-unix.xml`
- Purpose/role: input fixture including explicit `<protocol type='raw'/>`.
- Key config: unix connect/bind endpoints.
- Deps: parser strips/defaults protocol in normalized output.
- Risks/study: protocol default behavior awareness.

### `usb-redir.x86_64-latest.args`
- Purpose/role: baseline usbredir over tcp + spicevmc.
- Key config: ICH9 stack, one tcp redir and one spicevmc redir.
- Deps: spice server + usbredir support.
- Risks/study: mixed backend handling consistency.

### `usb-redir.x86_64-latest.xml`
- Purpose/role: normalized XML for mixed redirection backends.
- Key config: `<redirdev type='tcp'>` and `<redirdev type='spicevmc'>`.
- Deps: redirdev schema.
- Risks/study: address assignment for spicevmc endpoint (`port='4'`).

### `usb-redir.xml`
- Purpose/role: input baseline for usbredir configuration.
- Key config: explicit ICH9 controllers, tcp/spicevmc redir, graphics spice.
- Deps: parser/formatter + spice.
- Risks/study: comprehensive redir reference fixture.

### `usb-too-long-port-path-invalid.x86_64-latest.err`
- Purpose/role: parser error oracle for overlong USB port path.
- Key config: cannot parse `port` attribute.
- Deps: port-path parser limits.
- Risks/study: depth-limit enforcement and error clarity.

### `usb-too-long-port-path-invalid.xml`
- Purpose/role: invalid fixture with path `1.1.1.1.1`.
- Key config: exceeds supported depth.
- Deps: address parser.
- Risks/study: adjacent to valid `usb-long-port-path` boundary.

### `usb1-usb2.x86_64-latest.args`
- Purpose/role: multi-bus USB topology across 3 controllers with hostdev mapping.
- Key config: index0 PIIX3, index1+2 ICH9 stacks, hostdevs on bus2 ports 1/2.
- Deps: multi-controller bus namespace resolution.
- Risks/study: bus index/alias mapping errors can misplace host devices.

### `usb1-usb2.x86_64-latest.xml`
- Purpose/role: normalized multi-controller XML.
- Key config: explicit indices 0/1/2, hub on bus1, hostdev on bus2.
- Deps: USB bus numbering logic.
- Risks/study: strong integration case for complex USB addressing.

### `usb1-usb2.xml`
- Purpose/role: input baseline for multi-USB-bus routing.
- Key config: explicit controller sets and per-bus device addresses.
- Deps: parser and resolver.
- Risks/study: critical for bus-selection correctness.

### `user-aliases-usb.x86_64-latest.args`
- Purpose/role: verifies user-defined aliases propagated into QEMU IDs/bus references for USB stack.
- Key config: IDs like `ua-myUSB1`, bus refs `ua-myUSB1.0`.
- Deps: alias parser + generator.
- Risks/study: alias collisions or invalid characters can break device graph.

### `user-aliases-usb.x86_64-latest.xml`
- Purpose/role: normalized XML preserving user alias names on controllers.
- Key config: `<alias name='ua-myUSBN'/>`, hostdev addresses on USB buses 0/1.
- Deps: alias serialization and hostdev mapping.
- Risks/study: alias stability across round-trip.

### `user-aliases-usb.xml`
- Purpose/role: input fixture for USB-focused aliasing.
- Key config: aliases on ICH9 controllers and USB hostdevs.
- Deps: parser/formatter.
- Risks/study: reference for alias-to-qemu-id transformation.

### `user-aliases.x86_64-latest.args`
- Purpose/role: broad alias integration test across disks, NICs, controllers, channels, sound, USB, NUMA/hugepages.
- Key config: many `ua-*` IDs propagated to QEMU `id`/bus/netdev names; encrypted disk secret object; complex topology.
- Deps: nearly all libvirt QEMU drivers (blockdev, netdev, USB, serial, graphics, NUMA).
- Risks/study: high blast radius; alias namespace and dependency ordering are primary failure points.

### `user-aliases.x86_64-latest.xml`
- Purpose/role: normalized full-domain XML preserving aliases and advanced devices.
- Key config: alias tags on multiple subsystems; NUMA cells; encrypted qcow2; mixed NIC modes.
- Deps: schema breadth and multi-subsystem orchestration.
- Risks/study: excellent end-to-end integration fixture; fragile to many unrelated defaults.

### `user-aliases.xml`
- Purpose/role: source fixture for the comprehensive alias test.
- Key config: rich device set with explicit aliases.
- Deps: parser round-trip for all alias-bearing device types.
- Risks/study: primary study target for alias semantics and ID propagation.

### `user-aliases2.x86_64-latest.args`
- Purpose/role: secondary alias test on q35 focusing on controller alias retention with auto-added USB.
- Key config: `ua-MySataController` alias on pci-root; added xhci + root ports + fdc/floppy boot.
- Deps: q35 auto-topology + alias handling.
- Risks/study: interaction between user aliases and auto-inserted controllers.

### `user-aliases2.x86_64-latest.xml`
- Purpose/role: normalized output for above case.
- Key config: alias retained on `pcie-root`; additional auto controllers appear.
- Deps: formatter and default-device insertion.
- Risks/study: confirm no alias loss when structure expands.

### `user-aliases2.xml`
- Purpose/role: input fixture for alias + auto-add interactions.
- Key config: minimal q35 config with aliased pci-root and floppy disk.
- Deps: parser + defaults engine.
- Risks/study: focused alias retention regression test.

### `vcpu-placement-static.x86_64-latest.args`
- Purpose/role: verifies static vCPU placement and current-vcpu handling in CLI.
- Key config: `-smp 2,maxcpus=6,sockets=6...`; NUMA memory backend with host nodes bind; iothreads objects.
- Deps: CPU topology translator, numatune resolver, iothread handling.
- Risks/study: potential confusion between `<vcpu>6 current=2` and emitted `-smp 2,maxcpus=6`.

### `vcpu-placement-static.x86_64-latest.xml`
- Purpose/role: normalized domain for static vCPU/current count + iothreads/numatune.
- Key config: `<vcpu placement='static' current='2'>6</vcpu>`, `<iothreads>2</iothreads>`, cputune pins, numatune strict/auto.
- Deps: scheduler/pinning and NUMA policy translation.
- Risks/study: integration hotspot for CPU/memory placement semantics across runtime and launch-time settings.

