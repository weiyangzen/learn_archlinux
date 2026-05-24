# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/schema-reorder-domain-subelements.x86_64-latest.passt0.args

Source group: `group-029816-9d7712ea33c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `q35-pci-force-address.x86_64-latest.xml`
Purpose: normalized/expanded q35 PCI topology output with forced guest device addresses. Key: explicit `pcie-root`, bridges, root-port, SATA, NIC/sound addresses. Deps/role: expected post-parse XML in qemuxmlconf tests. Risks/study: brittle to PCI auto-allocation policy changes.

### `q35-pci-force-address.xml`
Purpose: input XML for forced-address behavior on q35. Key: minimal controllers + fixed addresses on NIC/sound only. Deps/role: parser must synthesize missing controller details into latest XML/args. Risks/study: compare expansion delta vs latest file to understand address-forcing logic.

### `q35-pcie-autoadd.x86_64-latest.args`
Purpose: golden QEMU CLI showing automatic addition of many q35 root ports. Key: dense `-device pcie-root-port` set, virtio/e1000e/fs/rng/input mapping, strict bus placement. Deps/role: argv generator regression target. Risks/study: high churn when default port packing logic changes.

### `q35-pcie-autoadd.x86_64-latest.xml`
Purpose: normalized XML after auto-added PCIe fabric assignment. Key: 14 root ports, explicit bus/slot/function for all devices, virtio + legacy inputs, rng/memballoon/video. Deps/role: expected formatter output paired with `.args`. Risks/study: verify multifunction grouping rules (`slot 0x02/0x03`).

### `q35-pcie-autoadd.xml`
Purpose: sparse user input requiring libvirt PCIe auto-placement. Key: few controllers, many virtio devices without explicit addresses. Deps/role: source for autoadd expansion tests. Risks/study: good fixture for studying implicit bus growth rules.

### `q35-pcie.x86_64-latest.args`
Purpose: expected CLI for mixed q35 topology (dmi bridge + pci bridge + many root ports). Key: i82801 bridge, downstream pci-bridge, sequential root ports/devices on assigned buses. Deps/role: qemuxml-to-argv regression artifact. Risks/study: sensitive to bridge ordering and chassis numbering heuristics.

### `q35-pcie.x86_64-latest.xml`
Purpose: expanded XML for q35 mixed PCIe/PCI setup. Key: explicit controllers indexes 0..15, SATA, fs/net/input/video/rng addresses. Deps/role: canonical normalized form for test comparison. Risks/study: confirm legacy PCI bridge coexistence with PCIe root ports.

### `q35-pcie.xml`
Purpose: compact input declaring many generic `pcie-root-port` controllers. Key: model-only controllers, no explicit addresses. Deps/role: exercises deterministic address assignment. Risks/study: if controller default-count or ordering changes, this and latest files diverge.

### `q35-usb2-multi.x86_64-latest.args`
Purpose: CLI expected for multiple ICH9 USB2 controller groups on q35. Key: three EHCI+UHCI triplets at different buses/slots, plus qxl/sata. Deps/role: tests USB controller fan-out generation. Risks/study: UHCI `masterbus/firstport` mapping is easy to regress.

### `q35-usb2-multi.x86_64-latest.xml`
Purpose: normalized XML for multi-stack USB2 topology. Key: three indexed USB controller groups with startports + multifunction addresses. Deps/role: XML gold for parser/formatter. Risks/study: verify per-index controller grouping semantics.

### `q35-usb2-multi.xml`
Purpose: input defining repeated USB2 controller models with minimal metadata. Key: index 0/1/2 EHCI+UHCIs, bridge chassisNr=56, qxl. Deps/role: source for multi-controller expansion tests. Risks/study: index collisions depend on sorting rules.

### `q35-usb2-reorder.x86_64-latest.args`
Purpose: CLI ensuring controller declaration order does not alter correct USB wiring. Key: UHCI devices intentionally emitted in nontrivial order while preserving ports. Deps/role: order-stability regression case. Risks/study: accidental sort normalization may mask intended reorder behavior.

### `q35-usb2-reorder.x86_64-latest.xml`
Purpose: normalized XML preserving semantic controller reorder case. Key: mixed order of `ich9-uhci{1,2,3}` under indexes 1/2. Deps/role: expected result for order-sensitive parser tests. Risks/study: distinguish “output canonicalization” vs “input order preservation”.

### `q35-usb2-reorder.xml`
Purpose: deliberately shuffled USB controller input. Key: interleaved index/model sequence. Deps/role: validates libvirt can resolve wiring independent of declaration order. Risks/study: ensure no silent port remap due to unstable sort keys.

### `q35-usb2.x86_64-latest.args`
Purpose: baseline single USB2 ICH9 stack CLI on q35. Key: pci-bridge with `mem-reserve`, one EHCI+3 UHCI chain. Deps/role: golden argv for standard USB2 path. Risks/study: conversion of `memReserve` KiB to QEMU bytes is critical.

### `q35-usb2.x86_64-latest.xml`
Purpose: expanded XML baseline for q35 USB2. Key: `memReserve='8196'`, explicit USB startports/addresses, qxl primary. Deps/role: paired with args to validate numeric/unit translation. Risks/study: memReserve representation consistency.

### `q35-usb2.xml`
Purpose: minimal input for one ICH9 USB2 set and bridge reserve. Key: model-only USB controllers, memReserve on pci-bridge. Deps/role: source fixture for normalization. Risks/study: bridge reserve unit interpretation.

### `q35-virt-manager-basic.x86_64-latest.args`
Purpose: realistic virt-manager-generated q35 VM CLI. Key: KVM accel, spice/qxl/audio, guest-agent channels, usbredir, virtio disk/net/balloon. Deps/role: end-to-end “desktop VM” regression sample. Risks/study: highly feature-dense; small defaults changes cascade.

### `q35-virt-manager-basic.x86_64-latest.xml`
Purpose: normalized XML for virt-manager basic profile. Key: ACPI/APIC/vmport off, timers, PM disable S3/S4, spice graphics/audio, channels/usbredir. Deps/role: reference for user-facing domain translation fidelity. Risks/study: UI-generated XML compatibility across versions.

### `q35-virt-manager-basic.xml`
Purpose: compact virt-manager-style input. Key: omits many explicit addresses and auto-added controllers. Deps/role: source fixture for “expand to full config” tests. Risks/study: diff with latest shows all implicit defaults libvirt injects.

### `q35-wrong-root.x86_64-latest.err`
Purpose: expected validation error for wrong root controller model on q35. Key: requires `pcie-root` at index 0. Deps/role: negative test oracle. Risks/study: message text changes can break strict string comparisons.

### `q35-wrong-root.xml`
Purpose: invalid input using `pci-root` on q35. Key: only controller index 0 mis-modeled. Deps/role: feeds negative validation path. Risks/study: keep minimal to isolate root-cause.

### `q35.x86_64-latest.args`
Purpose: baseline q35 CLI with two root ports and xHCI. Key: PM mapping to `ICH9-LPC.disable_s3/s4`, SATA disk on IDE emulation path, qxl video. Deps/role: core q35 translation test. Risks/study: PM semantics vs machine defaults.

### `q35.x86_64-latest.xml`
Purpose: normalized q35 baseline XML. Key: explicit PM (`suspend-to-disk yes`), root-port pair, qemu-xhci on bus 1. Deps/role: canonical expected XML. Risks/study: PM or USB defaults often drift by QEMU version.

### `q35.xml`
Purpose: sparse q35 source configuration. Key: root controller, SATA disk, PM flags, qxl, no explicit CPU stanza. Deps/role: starting point for default injection tests. Risks/study: understand which defaults come from machine vs libvirt policy.

### `qemu-ns-alt.x86_64-latest.args`
Purpose: CLI verifying qemu namespace commandline/env passthrough (`NS`, empty `BAR`) with custom args. Key: `-unknown parameter` and env vars exported before QEMU exec. Deps/role: qemu namespace serialization test. Risks/study: empty env handling edge cases.

### `qemu-ns-alt.x86_64-latest.xml`
Purpose: normalized XML including `qemu:commandline` in proper namespace. Key: two `qemu:arg`, two `qemu:env` entries, one valueless env. Deps/role: parser acceptance of custom arg/env extensions. Risks/study: preserve env without value.

### `qemu-ns-alt.xml`
Purpose: input using default namespace form `<commandline xmlns=...>`. Key: no domain-level qemu prefix initially. Deps/role: tests namespace canonicalization to `qemu:` prefix in output. Risks/study: XML namespace rewriting correctness.

### `qemu-ns-commandline-ns0.x86_64-latest.args`
Purpose: CLI expected for namespaced commandline arg injection (`ARGUMENT`). Key: custom token appears after standard devices. Deps/role: namespace alias-agnostic parser test. Risks/study: position of extra args relative to generated args.

### `qemu-ns-commandline-ns0.x86_64-latest.xml`
Purpose: normalized `qemu:commandline` output from `ns0` prefix input. Key: one `<qemu:arg value='ARGUMENT'/>`. Deps/role: ensures prefix remapping to canonical qemu ns. Risks/study: avoid duplicate namespace declarations.

### `qemu-ns-commandline-ns0.xml`
Purpose: source using `ns0:` prefix for qemu namespace. Key: namespaced arg only, no explicit qemu prefix. Deps/role: parser should treat URI, not prefix name, as authority. Risks/study: legacy prefix interoperability.

### `qemu-ns-commandline-ns1.x86_64-latest.args`
Purpose: same as ns0 variant but nested `ns1:arg` input. Key: resulting CLI still appends `ARGUMENT`. Deps/role: deeper namespace alias robustness test. Risks/study: nested prefix resolution.

### `qemu-ns-commandline-ns1.x86_64-latest.xml`
Purpose: canonical output for ns1-prefixed arg. Key: normalized single `qemu:arg`. Deps/role: confirms URI equivalence across prefixes. Risks/study: canonicalization shouldn’t duplicate elements.

### `qemu-ns-commandline-ns1.xml`
Purpose: input mixing `ns0:commandline` + `ns1:arg` same URI. Key: cross-prefix same-namespace content. Deps/role: parser namespace resolver regression case. Risks/study: strict prefix matching would fail incorrectly.

### `qemu-ns-commandline.x86_64-latest.args`
Purpose: baseline qemu commandline extension test. Key: appends raw `ARGUMENT` to standard pc machine CLI. Deps/role: validates extension arg roundtrip. Risks/study: quoting/splitting hazards for complex args.

### `qemu-ns-commandline.x86_64-latest.xml`
Purpose: canonical XML with `qemu:commandline` + single arg. Key: normalized defaults (controllers, audio, balloon). Deps/role: expected parser expansion + extension retention. Risks/study: extension should survive normalization.

### `qemu-ns-commandline.xml`
Purpose: source already using canonical `qemu:` prefix. Key: one `<qemu:arg>`. Deps/role: control case for namespace tests. Risks/study: compare with ns0/ns1 to isolate namespace-only differences.

### `qemu-ns-domain-commandline-ns0.x86_64-latest.args`
Purpose: tests commandline parsing when domain root has unrelated `qemu` namespace URI (`urn:dummy`) but extension uses proper URI under ns0. Key: still emits `ARGUMENT`. Deps/role: namespace shadowing robustness. Risks/study: wrong root mapping must not poison extension parsing.

### `qemu-ns-domain-commandline-ns0.x86_64-latest.xml`
Purpose: canonical output for previous shadowing case. Key: emits standard `qemu:commandline`. Deps/role: verifies URI-based normalization survives shadowed prefix. Risks/study: prefix collision bugs.

### `qemu-ns-domain-commandline-ns0.xml`
Purpose: input with domain-level `xmlns:qemu='urn:dummy'` and valid `ns0:commandline` block. Key: deliberate namespace conflict setup. Deps/role: parser edge-case fixture. Risks/study: namespace scoping correctness.

### `qemu-ns-domain-commandline.x86_64-latest.args`
Purpose: similar shadowing test where extension uses `qemu:` but redeclares correct URI locally. Key: output includes `ARGUMENT`. Deps/role: verifies local namespace override works. Risks/study: XML parser must respect nearest declaration.

### `qemu-ns-domain-commandline.x86_64-latest.xml`
Purpose: canonicalized output from local override case. Key: standard qemu commandline block. Deps/role: expected normalization target. Risks/study: avoid binding to outer dummy namespace.

### `qemu-ns-domain-commandline.xml`
Purpose: input with domain-level dummy qemu ns and local valid override in `qemu:commandline`. Key: explicit conflict/resolution example. Deps/role: tests namespace rebinding. Risks/study: serializer must preserve logical URI not prefix text.

### `qemu-ns-domain-ns0.x86_64-latest.args`
Purpose: domain-level custom prefix `ns0` bound correctly; commandline injected. Key: CLI includes `ARGUMENT`. Deps/role: validates non-`qemu` prefix acceptance when URI matches. Risks/study: hardcoded prefix assumptions.

### `qemu-ns-domain-ns0.x86_64-latest.xml`
Purpose: canonical output from ns0 domain prefix input. Key: converted to `qemu:commandline`. Deps/role: normalization reference. Risks/study: ensure no semantic loss during prefix rewrite.

### `qemu-ns-domain-ns0.xml`
Purpose: source domain uses `xmlns:ns0=...` and `ns0:commandline`. Key: minimal namespace variant. Deps/role: parser alias test fixture. Risks/study: alias-dependent tooling may mis-handle.

### `qemu-ns-no-env.x86_64-latest.args`
Purpose: commandline extension without env entries. Key: only `-unknown parameter` injected. Deps/role: ensures arg-only extension path. Risks/study: no-env case should not create empty env exports.

### `qemu-ns-no-env.x86_64-latest.xml`
Purpose: normalized XML preserving arg-only `qemu:commandline`. Key: no `<qemu:env>` nodes, balloon defaults to none. Deps/role: control for env parsing behavior. Risks/study: ensure env list optionality.

### `qemu-ns-no-env.xml`
Purpose: source with qemu commandline args only. Key: explicit controllers and no env block entries. Deps/role: base fixture for no-env scenario. Risks/study: compare with `qemu-ns*` env variants.

### `qemu-ns.x86_64-latest.args`
Purpose: full qemu namespace feature coverage in CLI. Key: env exports, unknown args, `-compat deprecated-*`, override properties on disk device alias. Deps/role: high-coverage extension integration test. Risks/study: fragile against qemu compat/override emission changes.

### `qemu-ns.x86_64-latest.xml`
Purpose: canonical rich extension XML. Key: `qemu:commandline`, `qemu:capabilities`, `qemu:override` typed properties, `qemu:deprecation`. Deps/role: main fixture for advanced extension parsing/serialization. Risks/study: duplicate property + remove semantics need careful ordering.

### `qemu-ns.xml`
Purpose: rich source extension declaration. Key: disk alias `ua-disk`, qemu capabilities add/del, frontend property overrides. Deps/role: input for rich extension translation to CLI. Risks/study: property typing/coercion correctness.

### `reboot-timeout-disabled.x86_64-latest.args`
Purpose: verifies BIOS reboot timeout `-1` mapping. Key: `-boot reboot-timeout=-1,strict=on`. Deps/role: argv translation of `<bios rebootTimeout='-1'/>`. Risks/study: sentinel negative value handling.

### `reboot-timeout-disabled.x86_64-latest.xml`
Purpose: normalized XML showing disabled reboot timeout. Key: `<bios rebootTimeout='-1'/>`. Deps/role: expected parse result and CLI source. Risks/study: distinguish unset vs disabled state.

### `reboot-timeout-disabled.xml`
Purpose: source for disabled reboot timeout behavior. Key: network boot + BIOS timeout -1. Deps/role: unit fixture for boot option translation. Risks/study: ensure not clamped to nonnegative.

### `reboot-timeout-enabled.x86_64-latest.args`
Purpose: verifies positive reboot timeout mapping. Key: `-boot reboot-timeout=128`. Deps/role: translation test for finite timeout. Risks/study: unit consistency (milliseconds/seconds semantics are QEMU-defined).

### `reboot-timeout-enabled.x86_64-latest.xml`
Purpose: normalized XML with `<bios rebootTimeout='128'/>`. Key: otherwise same minimal pc config. Deps/role: gold for enabled timeout case. Risks/study: boundary testing likely needed (0, max).

### `reboot-timeout-enabled.xml`
Purpose: source with explicit reboot timeout 128. Key: minimal config to isolate boot option. Deps/role: baseline input fixture. Risks/study: compare with disabled counterpart.

### `restore-v2-fd.x86_64-latest.args`
Purpose: incoming migration restore via file descriptor. Key: `-incoming fd:7`. Deps/role: validates restore XML state produces fd-based incoming mode. Risks/study: fd numbering/ownership external to libvirt.

### `restore-v2-fd.x86_64-latest.xml`
Purpose: normalized runtime XML for fd restore path. Key: standard pc layout + virtio balloon. Deps/role: paired with args in restore tests. Risks/study: restore mode not directly visible in XML here; test harness must inject context.

### `restore-v2-fd.xml`
Purpose: source domain for restore-v2 fd scenario. Key: simple IDE disk + virtio balloon. Deps/role: structural input while restore mode comes from test harness metadata. Risks/study: hidden out-of-band restore parameters.

### `restore-v2.x86_64-latest.args`
Purpose: incoming migration restore via exec. Key: `-incoming exec:cat`. Deps/role: verifies command-based restore generation. Risks/study: command quoting/security considerations in real deployments.

### `restore-v2.x86_64-latest.xml`
Purpose: normalized XML for exec-restore scenario. Key: similar to fd case but balloon none. Deps/role: expected XML companion to args. Risks/study: restore transport differences live outside XML body.

### `restore-v2.xml`
Purpose: source baseline for restore-v2 tests. Key: minimal pc machine with explicit pci-root. Deps/role: foundation fixture for incoming-mode variants. Risks/study: avoid conflating restore transport with domain topology.

### `riscv64-panic-no-model.riscv64-latest.err`
Purpose: negative oracle for panic device on riscv64 without model default. Key: explicit unsupported-config error text. Deps/role: architecture-specific validation test. Risks/study: if default panic model added later, this test should change.

### `riscv64-panic-no-model.xml`
Purpose: invalid riscv64 input containing bare `<panic/>`. Key: machine `virt`, no model attribute. Deps/role: triggers architecture default-model validation path. Risks/study: keep synced with supported panic models matrix.

### `riscv64-virt-acpi.riscv64-latest.args`
Purpose: riscv64 virt machine with ACPI enabled mapping. Key: `-machine virt,...,acpi=on`. Deps/role: feature flag translation test. Risks/study: ACPI support may vary by machine/version.

### `riscv64-virt-acpi.riscv64-latest.xml`
Purpose: normalized XML including `<features><acpi/>`. Key: rv64 CPU, pcie-root auto-added. Deps/role: expected output for ACPI feature case. Risks/study: ensure feature toggles propagate both XML and args.

### `riscv64-virt-acpi.xml`
Purpose: source ACPI-enabled riscv64 virt input. Key: sparse domain with features/acpi only. Deps/role: input for default model/controller expansion. Risks/study: dependency on virt machine supporting ACPI path.

### `riscv64-virt-default-models.riscv64-latest.abi-update.args`
Purpose: ABI-update golden CLI for riscv64 default device model selection. Key: auto root-ports + virtio net/scsi/video + tpm-tis-device. Deps/role: compatibility snapshot against “latest” behavior. Risks/study: ABI update files detect intentional model/address drift.

### `riscv64-virt-default-models.riscv64-latest.abi-update.xml`
Purpose: ABI-update normalized XML for same scenario. Key: defaulted qemu-xhci, virtio-scsi, virtio net/video, serial model 16550a, tpm-tis. Deps/role: expected post-update structural model set. Risks/study: compare with non-abi version to detect policy changes.

### `riscv64-virt-default-models.riscv64-latest.args`
Purpose: current latest CLI for riscv64 default models. Key: matches abi-update sample here. Deps/role: primary regression target. Risks/study: future divergence should be deliberate and mirrored in abi-update assets.

### `riscv64-virt-default-models.riscv64-latest.xml`
Purpose: current latest normalized XML for default models. Key: explicit default controller/device models and addresses. Deps/role: main expected XML. Risks/study: monitor root-port allocation and TPM support assumptions.

### `riscv64-virt-default-models.xml`
Purpose: sparse source requesting defaults on riscv64 virt. Key: generic usb/scsi/interface/serial/tpm/video, comment notes no panic default. Deps/role: drives default-model resolution tests. Risks/study: architecture-specific defaults are policy-heavy and version-sensitive.

### `riscv64-virt-features-aia.riscv64-latest.args`
Purpose: riscv64 feature test for AIA option. Key: machine includes `aia=none`. Deps/role: validates feature->machine-option translation. Risks/study: allowable AIA values may expand.

### `riscv64-virt-features-aia.riscv64-latest.xml`
Purpose: normalized XML with `<features><aia value='none'/>`. Key: minimal virt config + pcie-root. Deps/role: expected XML for AIA feature path. Risks/study: feature semantics tied to QEMU implementation.

### `riscv64-virt-features-aia.xml`
Purpose: source for AIA feature behavior. Key: already near-normalized form. Deps/role: control sample ensuring stable roundtrip. Risks/study: keep synchronized with accepted schema values.

### `riscv64-virt-graphics.riscv64-latest.args`
Purpose: full graphical riscv64 guest CLI. Key: many root-ports, virtio storage/net, xHCI inputs, VNC, virtio-vga, balloon/rng. Deps/role: complex integration snapshot for GUI-capable virt machine. Risks/study: large topology prone to order/address regressions.

### `riscv64-virt-graphics.riscv64-latest.xml`
Purpose: normalized XML for graphical riscv64 domain. Key: libosinfo metadata, usb tablet+kbd, VNC, virtio video on PCI. Deps/role: gold output for rich desktop-like config. Risks/study: metadata should be ignored by core topology logic.

### `riscv64-virt-graphics.xml`
Purpose: concise source for graphical riscv64 config. Key: qcow2 disk, xhci ports=15, VNC, channel, virtio video/balloon/rng. Deps/role: input to expansion and defaulting checks. Risks/study: channel `<source mode='bind'/>` path defaults may vary.

### `riscv64-virt-headless-mmio.riscv64-latest.args`
Purpose: headless riscv64 using virtio-mmio transport (non-PCI virtio devices). Key: `virtio-*-device` drivers without PCI bus placement. Deps/role: validates mmio address translation path. Risks/study: mixed PCI root + mmio devices can confuse tooling.

### `riscv64-virt-headless-mmio.riscv64-latest.xml`
Purpose: normalized mmio headless XML. Key: disk/net/balloon/rng/address `type='virtio-mmio'`, virtio-serial mmio. Deps/role: expected mapping between XML mmio addresses and CLI `*-device`. Risks/study: ensure no unwanted PCI auto-attachment.

### `riscv64-virt-headless-mmio.xml`
Purpose: source for mmio headless layout. Key: explicit virtio-mmio on disk/net/balloon/rng only. Deps/role: fixture for mixed serial/channel + mmio tests. Risks/study: virtio-serial channel address still virtio-serial bus-based.

### `riscv64-virt-headless.riscv64-latest.args`
Purpose: headless riscv64 PCI transport baseline. Key: root-ports, virtio-*-pci devices, no graphics device. Deps/role: compare against mmio variant for transport selection behavior. Risks/study: accidental graphics defaults should remain off.

### `riscv64-virt-headless.riscv64-latest.xml`
Purpose: normalized headless PCI XML. Key: no graphics/input; includes console/channel, balloon/rng on PCI buses. Deps/role: golden output for non-GUI minimal services config. Risks/study: root-port count tied to device mix.

### `riscv64-virt-headless.xml`
Purpose: concise headless riscv64 source. Key: disk/net/console/channel/balloon/rng, no video node. Deps/role: input for default controller expansion. Risks/study: keep intentional headless semantics clear.

### `riscv64-virt-minimal.riscv64-latest.abi-update.args`
Purpose: ABI snapshot for minimal riscv64 virt domain. Key: no devices except audio none; machine/CPU/memory only. Deps/role: detects ABI-impacting default changes. Risks/study: tiny config amplifies default-device policy changes.

### `riscv64-virt-minimal.riscv64-latest.abi-update.xml`
Purpose: ABI snapshot normalized XML minimal riscv64. Key: auto `pcie-root`, audio none. Deps/role: baseline for compatibility tracking. Risks/study: watch for newly auto-added default devices.

### `riscv64-virt-minimal.riscv64-latest.args`
Purpose: latest minimal riscv64 CLI (same as ABI snapshot here). Key: lean boot path. Deps/role: primary minimal regression fixture. Risks/study: divergence from abi-update signals intentional policy change.

### `riscv64-virt-minimal.riscv64-latest.xml`
Purpose: latest minimal normalized XML. Key: pcie-root + audio none only. Deps/role: expected formatter output for near-empty domain. Risks/study: implicit devices should stay stable.

### `riscv64-virt-minimal.xml`
Purpose: bare-minimum riscv64 input. Key: emulator + machine/memory/vcpu only. Deps/role: source for default insertion tests. Risks/study: architecture defaults may differ across QEMU releases.

### `s390-async-teardown-disabled.s390x-latest.args`
Purpose: verify s390 async teardown feature disabled mapping. Key: `-run-with async-teardown=off`. Deps/role: feature-to-CLI test for s390. Risks/study: option availability depends on QEMU version.

### `s390-async-teardown-disabled.s390x-latest.xml`
Purpose: normalized XML with `<async-teardown enabled='no'/>`. Key: virtio-serial/balloon ccw + panic s390 defaults. Deps/role: expected parsed form. Risks/study: default panic insertion is architecture-specific.

### `s390-async-teardown-disabled.xml`
Purpose: source for disabled async teardown case. Key: feature explicitly `enabled='no'`. Deps/role: baseline input for off path. Risks/study: whitespace/empty controller elements shouldn’t matter.

### `s390-async-teardown-no-attrib.s390x-latest.args`
Purpose: test default attribute interpretation when `<async-teardown/>` has no explicit enabled value. Key: emits `async-teardown=on`. Deps/role: schema default behavior verification. Risks/study: default semantics must be documented clearly.

### `s390-async-teardown-no-attrib.s390x-latest.xml`
Purpose: normalized output from no-attrib input. Key: resolves to `enabled='yes'`. Deps/role: expected canonicalization behavior. Risks/study: ambiguity if schema defaults change.

### `s390-async-teardown-no-attrib.xml`
Purpose: input with empty `<async-teardown/>`. Key: no attribute provided. Deps/role: tests defaulting pipeline. Risks/study: parser must not treat as false.

### `s390-async-teardown.s390x-latest.args`
Purpose: explicit enabled async teardown CLI path. Key: `-run-with async-teardown=on`. Deps/role: positive-path feature translation test. Risks/study: duplication with no-attrib case helps catch default vs explicit regressions.

### `s390-async-teardown.s390x-latest.xml`
Purpose: normalized XML explicit enabled=yes. Key: same topology as other async-teardown tests. Deps/role: canonical output for explicit positive case. Risks/study: compare with no-attrib canonical output.

### `s390-async-teardown.xml`
Purpose: source with explicit `enabled='yes'`. Key: minimal s390 config + virtio console. Deps/role: input for explicit-on mapping. Risks/study: keep separate from defaulted case for clarity.

### `s390-default-cpu-kvm-ccw-virtio-10.0.s390x-latest.args`
Purpose: validates host-model CPU expansion under KVM on s390 machine 10.0. Key: very long `-cpu gen17a-base,...` feature list. Deps/role: captures host-model resolved ABI for this machine/version. Risks/study: highly version/host-capability sensitive.

### `s390-default-cpu-kvm-ccw-virtio-10.0.s390x-latest.xml`
Purpose: normalized XML for above with abstract `cpu mode='host-model'`. Key: output keeps high-level model though args are fully expanded. Deps/role: roundtrip abstraction test. Risks/study: args diffs may occur without XML change.

### `s390-default-cpu-kvm-ccw-virtio-10.0.xml`
Purpose: sparse input relying on default CPU under KVM. Key: no explicit cpu section. Deps/role: source for host-model defaulting behavior. Risks/study: machine alias updates alter expanded features.

### `s390-default-cpu-kvm-ccw-virtio-4.2.s390x-10.0.0.args`
Purpose: compatibility test targeting old machine type with newer QEMU. Key: expanded `gen16a-base` feature set. Deps/role: checks stable defaults for legacy machine ABI. Risks/study: backward-compat CPU masking is delicate.

### `s390-default-cpu-kvm-ccw-virtio-4.2.s390x-10.0.0.xml`
Purpose: normalized XML for legacy machine type on KVM. Key: still `host-model` abstract CPU. Deps/role: output abstraction over versioned CPU feature expansion. Risks/study: mismatch between expected host model and actual host capabilities.

### `s390-default-cpu-kvm-ccw-virtio-4.2.xml`
Purpose: source for legacy machine CPU defaults. Key: minimal VM definition. Deps/role: feeds compatibility matrix tests. Risks/study: verify no unintended migration to newer machine defaults.

### `s390-default-cpu-tcg-ccw-virtio-10.0.s390x-latest.args`
Purpose: default CPU behavior under TCG on s390 10.0. Key: simple `-cpu qemu` (no host feature explosion). Deps/role: contrasts with KVM host-model path. Risks/study: wrong accel path would change CPU semantics greatly.

### `s390-default-cpu-tcg-ccw-virtio-10.0.s390x-latest.xml`
Purpose: normalized XML for TCG default CPU. Key: explicit custom model `qemu`. Deps/role: expected CPU abstraction for emulation mode. Risks/study: ensure accel-specific CPU policy branching.

### `s390-default-cpu-tcg-ccw-virtio-10.0.xml`
Purpose: sparse source for TCG default CPU test. Key: no CPU stanza. Deps/role: input for default CPU policy. Risks/study: accidental host-model under TCG would be regression.

### `s390-default-cpu-tcg-ccw-virtio-4.2.s390x-10.0.0.args`
Purpose: legacy machine + TCG default CPU compatibility case. Key: still `-cpu qemu`. Deps/role: ensures legacy machine doesn’t alter TCG default model unexpectedly. Risks/study: machine-version-specific CPU fallback.

### `s390-default-cpu-tcg-ccw-virtio-4.2.s390x-10.0.0.xml`
Purpose: normalized XML for previous case. Key: custom exact `qemu` model. Deps/role: gold output for compatibility scenario. Risks/study: keep in sync with machine matrix updates.

### `s390-default-cpu-tcg-ccw-virtio-4.2.xml`
Purpose: source for legacy+TCG default CPU path. Key: minimal definition. Deps/role: baseline compatibility input. Risks/study: test guards against cross-version CPU default drift.

### `s390-defaultconsole.s390x-latest.args`
Purpose: default console device selection on s390. Key: emits `sclpconsole` via serial chardev. Deps/role: console auto-model mapping test. Risks/study: console default choice is architecture-specific.

### `s390-defaultconsole.s390x-latest.xml`
Purpose: normalized XML showing serial model `sclpconsole` + attached console. Key: auto-added panic/memballoon none. Deps/role: expected post-defaulting structure. Risks/study: ensure correct `target type='sclp-serial'`.

### `s390-defaultconsole.xml`
Purpose: sparse source with only console pty. Key: no explicit serial model. Deps/role: drives default console model resolution. Risks/study: avoid accidental virtio-console selection.

### `s390-no-parallel.s390x-latest.err`
Purpose: negative oracle: parallel ports unsupported on s390. Key: explicit unsupported-config text. Deps/role: architecture validation test. Risks/study: message text stability.

### `s390-no-parallel.xml`
Purpose: invalid source containing `<parallel type='pty'/>` on s390. Key: otherwise ordinary disk config. Deps/role: triggers rejection path. Risks/study: maintain minimal invalid fixture.

### `s390-panic-address.s390x-latest.err`
Purpose: negative oracle for illegal address on `panic model='s390'`. Key: setting panic address unsupported. Deps/role: schema/device constraint test. Risks/study: if future support added, test expectations must change.

### `s390-panic-address.xml`
Purpose: invalid source setting ccw address on panic device. Key: panic model s390 with explicit address. Deps/role: exercises validation guard. Risks/study: distinguishes allowed ccw addresses for other devices vs panic.

### `s390-panic-missing.s390x-latest.args`
Purpose: scenario where no panic specified in input but default s390 panic expected. Key: no explicit panic device flag in args; panic implicit on architecture. Deps/role: tests auto-default panic injection. Risks/study: implicit behavior can surprise users.

### `s390-panic-missing.s390x-latest.xml`
Purpose: normalized XML after auto-inserting `<panic model='s390'/>`. Key: explicit ccw addresses for console/balloon. Deps/role: output oracle for panic default logic. Risks/study: ensure no duplicate panic when user adds one.

### `s390-panic-missing.xml`
Purpose: input omitting panic device. Key: has virtio console/controller only. Deps/role: source for default panic injection test. Risks/study: architecture-dependent default matrix.

### `s390-panic-no-address.s390x-latest.args`
Purpose: valid s390 panic case with no manual addressing. Key: standard console+balloon ccw, no panic CLI arg needed. Deps/role: ensures default panic accepted without address. Risks/study: device numbering unaffected by panic.

### `s390-panic-no-address.s390x-latest.xml`
Purpose: normalized XML showing `<panic model='s390'/>` and no panic address. Key: console lacks explicit ccw address. Deps/role: positive counterpart to panic-address error case. Risks/study: keep clear that panic address is forbidden.

### `s390-panic-no-address.xml`
Purpose: source explicitly `<panic/>` with no address. Key: valid minimal panic declaration. Deps/role: parser should default model to s390. Risks/study: model defaulting must be architecture-guarded.

### `s390-panic.s390x-latest.args`
Purpose: standard s390 panic-enabled KVM profile CLI. Key: virtio-serial console + balloon ccw. Deps/role: regression baseline for explicit panic support. Risks/study: host-model CPU expansion noise in args can obscure panic changes.

### `s390-panic.s390x-latest.xml`
Purpose: normalized XML with explicit `<panic model='s390'/>`. Key: ccw-addressed console/balloon. Deps/role: expected output for panic-capable s390 domains. Risks/study: ensure panic persists through roundtrip.

### `s390-panic.xml`
Purpose: source with generic `<panic/>` on s390 KVM domain. Key: model inferred. Deps/role: tests model defaulting. Risks/study: explicit vs implicit panic model coverage.

### `s390-serial-2.s390x-latest.args`
Purpose: dual serial console model coverage on s390. Key: both `sclpconsole` and `sclplmconsole` devices emitted. Deps/role: multi-serial mapping test. Risks/study: second serial model/port ordering sensitive.

### `s390-serial-2.s390x-latest.xml`
Purpose: normalized XML with two serial targets (`sclpconsole`, `sclplmconsole`). Key: console bound to serial port 0. Deps/role: expected multi-serial representation. Risks/study: confirm port indexing semantics.

### `s390-serial-2.xml`
Purpose: source with one default serial + one explicit `sclplmconsole`. Key: minimal to test automatic first serial model resolution. Deps/role: input for dual-serial expansion. Risks/study: default model for first serial may vary if policy changes.

### `s390-serial-console.s390x-latest.args`
Purpose: validates serial+console pairing on s390. Key: single `sclpconsole` device plus console target. Deps/role: ensures console wiring correctness. Risks/study: target type mapping (`serial` vs `sclp`) nuances.

### `s390-serial-console.s390x-latest.xml`
Purpose: normalized XML for serial console case. Key: serial target `sclp-serial`, console target `serial`. Deps/role: expected output for explicit serial+console input. Risks/study: avoid duplicate default console creation.

### `s390-serial-console.xml`
Purpose: source specifying both serial and console pty generically. Key: no explicit serial model. Deps/role: model inference + console linkage test. Risks/study: architecture-dependent default serial model.

### `s390-serial.s390x-latest.args`
Purpose: default serial behavior when only serial provided. Key: emits `sclpconsole`. Deps/role: base serial default mapping test. Risks/study: should still auto-add console pair.

### `s390-serial.s390x-latest.xml`
Purpose: normalized XML for serial-only input. Key: serial target model `sclpconsole`, plus auto console and panic. Deps/role: expected expansion. Risks/study: auto-added devices may surprise if not documented.

### `s390-serial.xml`
Purpose: sparse serial-only source. Key: one generic serial, memballoon none. Deps/role: input for default serial/console generation. Risks/study: ensures minimal user config remains bootable.

### `s390-usb-address.s390x-latest.args`
Purpose: regression case that invalid USB address input is effectively neutralized to usb=none on s390. Key: no USB device created in args. Deps/role: sanitation/validation of unsupported USB addressing. Risks/study: silent normalization vs hard error behavior should be clear.

### `s390-usb-address.s390x-latest.xml`
Purpose: normalized XML shows USB controller model `none`. Key: dropped unsupported address details. Deps/role: expected outcome of unsupported USB config cleanup. Risks/study: potential user confusion due implicit drop.

### `s390-usb-address.xml`
Purpose: source attempts to set PCI address on USB controller for s390. Key: unsupported address on architecture with `usb=off` defaults. Deps/role: edge-case input for validation/normalization. Risks/study: decide whether to warn or reject.

### `s390-usb-model.s390x-latest.args`
Purpose: verifies explicit USB model `qemu-xhci` on s390 generates zpci + xhci devices. Key: `zpci` bridge device then `qemu-xhci`. Deps/role: s390 PCI/zPCI addressing regression case. Risks/study: zPCI uid/fid mapping correctness.

### `s390-usb-model.s390x-latest.xml`
Purpose: normalized XML for xhci-on-s390 with zPCI metadata. Key: USB controller address includes `<zpci uid/fid>`. Deps/role: expected structural mapping for zPCI-capable devices. Risks/study: UID/FID stability and formatting.

### `s390-usb-model.xml`
Purpose: source requesting qemu-xhci USB controller on s390. Key: no explicit address. Deps/role: tests automatic zPCI assignment. Risks/study: dependency on QEMU supporting xhci on s390.

### `s390-usb-none.s390x-latest.args`
Purpose: explicit USB disabled scenario on s390. Key: no USB devices emitted. Deps/role: control case for USB-off semantics. Risks/study: ensure no accidental default USB controller insertion.

### `s390-usb-none.s390x-latest.xml`
Purpose: normalized XML with `controller type='usb' model='none'`. Key: includes default panic/memballoon none. Deps/role: expected output for explicit USB disable. Risks/study: must remain stable across machine defaults.

### `s390-usb-none.xml`
Purpose: source explicitly disabling USB. Key: minimal devices list with usb none. Deps/role: input fixture for disabled USB branch. Risks/study: compare against implicit usb-off defaults.

### `s390x-ccw-acpi.s390x-latest.abi-update.err`
Purpose: negative ABI-update oracle: ACPI unsupported on s390-ccw-virtio. Key: explicit unsupported configuration message. Deps/role: validates feature gating by machine type. Risks/study: if ACPI support lands, this becomes obsolete.

### `s390x-ccw-acpi.s390x-latest.args`
Purpose: resulting CLI omits ACPI despite source requesting it (paired with error oracle in suite). Key: standard s390 ccw minimal args. Deps/role: test harness likely checks both error and generated fallback artifacts. Risks/study: dual artifacts can be confusing without harness context.

### `s390x-ccw-acpi.s390x-latest.xml`
Purpose: normalized XML without ACPI feature. Key: ccw balloon + panic defaults. Deps/role: expected non-ACPI form for unsupported request path. Risks/study: clarify whether failure vs sanitization is expected.

### `s390x-ccw-acpi.xml`
Purpose: source incorrectly enabling ACPI on s390 ccw. Key: `<features><acpi/></features>`. Deps/role: input for unsupported-feature validation. Risks/study: architecture capability matrix documentation.

### `s390x-ccw-default-models.s390x-latest.abi-update.args`
Purpose: ABI snapshot for default models on s390 ccw. Key: virtio-net/scsi/gpu as ccw with fixed devnos; sclp console. Deps/role: compatibility lock for default model assignment/devno ordering. Risks/study: devno allocation regressions affect migration compatibility.

### `s390x-ccw-default-models.s390x-latest.abi-update.xml`
Purpose: ABI snapshot normalized XML for above. Key: usb none, scsi virtio, virtio video, panic default, ccw addresses. Deps/role: structural compatibility reference. Risks/study: keep devno sequencing deterministic.

### `s390x-ccw-default-models.s390x-latest.args`
Purpose: current latest CLI for same default-model scenario. Key: matches ABI snapshot here. Deps/role: ongoing regression target. Risks/study: intentional drift should be captured by updating ABI artifacts.

### `s390x-ccw-default-models.s390x-latest.xml`
Purpose: current normalized XML for default models on s390 ccw. Key: same as abi-update in this set. Deps/role: expected parser output. Risks/study: watch default USB model (`none`) on this machine.

### `s390x-ccw-default-models.xml`
Purpose: sparse source requesting generic controllers/devices on s390 ccw. Key: comment notes TPM unsupported on s390x. Deps/role: input for architecture-specific default model resolution. Risks/study: unsupported TPM expectation must remain explicit.

### `s390x-ccw-graphics.s390x-latest.args`
Purpose: full graphical s390 ccw VM CLI. Key: ccw disk/net/video/input/balloon/rng devnos, VNC, virtio-serial channel. Deps/role: rich integration snapshot for s390 desktop-like config. Risks/study: devno collisions/order are high-risk regression points.

### `s390x-ccw-graphics.s390x-latest.xml`
Purpose: normalized XML for s390 graphics profile. Key: virtio-gpu ccw, tablet/keyboard virtio ccw, sclp console, panic default. Deps/role: gold output for feature-rich s390 domain. Risks/study: input/graphics support varies across QEMU builds.

### `s390x-ccw-graphics.xml`
Purpose: concise source for graphical s390 ccw case. Key: virtio disk/net/video/input/VNC + guest-agent channel. Deps/role: expansion and ccw address assignment test. Risks/study: channel binding defaults may affect reproducibility.

### `s390x-ccw-headless.s390x-latest.args`
Purpose: headless s390 ccw CLI baseline with storage/net/channel/rng/balloon. Key: no video/input devices; ccw devno allocation for virtio devices. Deps/role: compare against graphics variant for headless defaults. Risks/study: ensure no accidental video addition.

### `s390x-ccw-headless.s390x-latest.xml`
Purpose: normalized headless XML on s390 ccw. Key: console sclp, no graphics, ccw-addressed balloon/rng, panic default. Deps/role: expected output for server-style config. Risks/study: stable devno ordering important for migration.

### `s390x-ccw-headless.xml`
Purpose: sparse headless source config for s390 ccw. Key: disk/net/console/channel/balloon/rng. Deps/role: input for default controller insertion and ccw assignment. Risks/study: absence of video must persist through normalization.

### `s390x-ccw-minimal.s390x-latest.abi-update.args`
Purpose: ABI snapshot minimal s390 ccw domain. Key: only balloon ccw plus core machine args. Deps/role: compatibility anchor for minimal defaults. Risks/study: default-added devices could break minimal ABI.

### `s390x-ccw-minimal.s390x-latest.abi-update.xml`
Purpose: ABI snapshot normalized minimal XML. Key: pci-root, audio none, balloon virtio ccw, panic default. Deps/role: expected structure for minimal config. Risks/study: panic auto-default presence is critical behavior.

### `s390x-ccw-minimal.s390x-latest.args`
Purpose: current latest minimal s390 ccw args. Key: matches abi-update here. Deps/role: primary regression fixture. Risks/study: divergence indicates policy update.

### `s390x-ccw-minimal.s390x-latest.xml`
Purpose: current normalized minimal XML for s390 ccw. Key: same as abi-update sample. Deps/role: gold output. Risks/study: keep synchronized with ABI snapshot.

### `s390x-ccw-minimal.xml`
Purpose: bare source for minimal s390 ccw guest. Key: only emulator+machine resources. Deps/role: default insertion baseline. Risks/study: architecture defaults (panic/balloon/audio) may evolve.

### `schema-reorder-domain-subelements.x86_64-latest.args`
Purpose: ensures schema-driven reordering of domain subelements doesn’t change generated runtime CLI. Key: i440fx, huge shared memory-backend-file, passt vhost-user net. Deps/role: parser canonicalization regression test. Risks/study: element order should be semantically irrelevant.

### `schema-reorder-domain-subelements.x86_64-latest.passt0.args`
Purpose: expected sidecar passt process invocation for vhost-user backend. Key: socket/pid/address/netmask options. Deps/role: integration test includes external helper command generation. Risks/study: passt CLI contract/version drift.

### `schema-reorder-domain-subelements.x86_64-latest.xml`
Purpose: canonical reordered XML output for passt vhost-user guest. Key: correctly ordered top-level elements + interface backend `passt`. Deps/role: expected normalized form regardless of source element ordering. Risks/study: top-level schema order regressions break strict compare.

### `schema-reorder-domain-subelements.xml`
Purpose: intentionally misordered top-level elements in source domain. Key: `uuid` before `name`, `clock` misplaced. Deps/role: tests schema-based normalization and tolerance. Risks/study: parser must reorder without semantic loss.

### `seclabel-dac-none.x86_64-latest.args`
Purpose: security label case where DAC labeling disabled (`type='none'`). Key: standard pc CLI unaffected by DAC labels. Deps/role: verifies label config doesn’t alter argv unexpectedly. Risks/study: SELinux/AppArmor interactions not covered here.

### `seclabel-dac-none.x86_64-latest.xml`
Purpose: normalized XML retaining `<seclabel type='none' model='dac'/>`. Key: full defaulted device set + cpuset. Deps/role: expected output for DAC-none label mode. Risks/study: label placement at domain tail should persist.

### `seclabel-dac-none.xml`
Purpose: source for DAC-none label behavior. Key: explicit domain-level seclabel, basic IDE disk config. Deps/role: input for security label serialization tests. Risks/study: ensure no implicit relabel flags injected.

### `seclabel-device-duplicates.x86_64-latest.err`
Purpose: negative oracle for invalid multiple labels missing model disambiguation. Key: “missing security model when using multiple labels”. Deps/role: seclabel validation test. Risks/study: error wording strictness.

### `seclabel-device-duplicates.xml`
Purpose: intentionally invalid seclabel duplication on disk source + mixed domain labels. Key: repeated identical selinux labels and mixed type specs. Deps/role: feeds parser/validator rejection path. Risks/study: complex security-label validation branches.

### `seclabel-device-multiple.x86_64-latest.args`
Purpose: valid multi-seclabel device scenario expected CLI baseline. Key: runtime args unchanged structurally; labels affect labeling logic external to CLI. Deps/role: ensures parser accepts multiple models per device source. Risks/study: runtime security behavior not visible in args.

### `seclabel-device-multiple.x86_64-latest.xml`
Purpose: normalized XML with per-disk multiple seclabels (`selinux` + `dac`). Key: explicit relabel policy and SELinux custom label. Deps/role: canonical output for multi-model device labeling support. Risks/study: label precedence/conflict resolution worth deeper code study.

