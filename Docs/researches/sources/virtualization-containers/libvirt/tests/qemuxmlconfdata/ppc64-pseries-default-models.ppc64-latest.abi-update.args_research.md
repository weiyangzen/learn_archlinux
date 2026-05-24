# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-default-models.ppc64-latest.abi-update.args

Source group: `group-029815-1954cce91e10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pmu-feature-off.x86_64-latest.args`
- Purpose: expected QEMU CLI for PMU-disabled x86 guest; key flag is `-cpu qemu64,pmu=off`; integrates XML-to-argv translation; risk: PMU default drift could break feature-negation tests.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pmu-feature-off.x86_64-latest.xml`
- Purpose: normalized domain XML with explicit `<pmu state='off'/>` and explicit CPU model; key symbols are feature state and expanded device defaults; dependency is pseries-independent x86 feature mapping; risk: mismatch between `<features>` and `-cpu` encoding.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pmu-feature-off.xml`
- Purpose: source fixture requesting PMU off; key config is minimal `<features><pmu state='off'/>`; role is input to normalization/argv generation; study note: compare with `pmu-feature.xml` for default-vs-explicit semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pmu-feature.x86_64-latest.args`
- Purpose: expected CLI for PMU-enabled x86 guest; key flag is `-cpu qemu64,pmu=on`; role is positive counterpart to PMU-off case; risk: CPU capability filtering could silently drop `pmu=on`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pmu-feature.x86_64-latest.xml`
- Purpose: normalized XML with `<pmu state='on'/>`; key expansion includes explicit CPU model and default devices; integration role is parser/formatter roundtrip baseline; study note: validates `<pmu/>` normalization to stateful form.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pmu-feature.xml`
- Purpose: source fixture with `<pmu/>` shorthand; key behavior is implicit “on” resolution; dependency is feature-default logic; risk: shorthand interpretation changes could regress compatibility.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc-dtb.ppc-latest.args`
- Purpose: expected CLI for `ppce500` direct-kernel boot with DTB; key flags `-kernel`, `-initrd`, `-append`, `-dtb`; role is PowerPC embedded boot-path test; risk: dtb path handling or machine-type-specific boot args.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc-dtb.ppc-latest.xml`
- Purpose: normalized XML for ppc+dtb guest; key symbols include `<dtb>` and serial/console expansion; dependency on `ppce500` machine semantics; study note: verify DTB persists through roundtrip.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc-dtb.xml`
- Purpose: input fixture for ppc dtb boot; key config is `<os><dtb>...`; role is source spec before defaults/addresses are injected; risk: incomplete boot device in source relies on defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc-mac99-minimal.ppc-latest.abi-update.args`
- Purpose: ABI-update expected CLI for minimal `mac99` ppc guest; key is default device modelization (`pci-ohci`, virtio balloon); role is ABI-stability regression target; risk: default device model changes alter ABI unexpectedly.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc-mac99-minimal.ppc-latest.abi-update.xml`
- Purpose: normalized ABI-update XML with explicit controllers/audio/balloon; key symbols are resolved default buses/addresses; dependency on latest machine defaults; study note: compare with non-abi-update variant for drift.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc-mac99-minimal.ppc-latest.args`
- Purpose: standard latest CLI for same minimal `mac99` case; key config mirrors abi-update file; role is baseline translator output; risk: if abi-update and latest diverge unexpectedly.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc-mac99-minimal.ppc-latest.xml`
- Purpose: latest normalized XML for minimal ppc `mac99`; key expansion includes default controllers/balloon; integration role is canonicalized output; note: largely identical to abi-update normalized output.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc-mac99-minimal.xml`
- Purpose: very minimal source fixture (`name/uuid/memory/vcpu/os/emulator`); key is reliance on implicit defaults; role is default-device population test; risk: broad default changes produce large diff noise.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-default-cpu-kvm-pseries-3.1.ppc64-latest.args`
- Purpose: expected CLI for `pseries-3.1` with KVM default CPU model; key flags `-accel kvm -cpu POWER11`; role is host accel-specific CPU-default test; risk: machine-version CPU baselines changing.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-default-cpu-kvm-pseries-3.1.ppc64-latest.xml`
- Purpose: normalized XML with explicit POWER11 model, spapr serial, panic; key configs are pseries PCI root bridge model and storage mapping; dependency on KVM capability probing; study note: contrasts with TCG variants.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-default-cpu-kvm-pseries-3.1.xml`
- Purpose: source fixture for KVM+pseries-3.1 default CPU resolution; key is no explicit `<cpu>` in input; role is default CPU inference test; risk: host/arch capability matrix coupling.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-default-cpu-kvm-pseries-4.2.ppc64-latest.args`
- Purpose: expected CLI for `pseries-4.2` under KVM; key remains `-cpu POWER11`; role is machine-version matrix coverage; risk: future machine versions altering default CPU contract.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-default-cpu-kvm-pseries-4.2.ppc64-latest.xml`
- Purpose: canonical XML for above case; key symbols same as 3.1 variant except machine type; integration role is versioned machine normalization; note: useful for diffing only version-sensitive fields.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-default-cpu-kvm-pseries-4.2.xml`
- Purpose: source fixture for KVM default CPU on `pseries-4.2`; key is sparse input; role is input to infer CPU/PCI/panic defaults; risk: hidden dependencies on QEMU’s machine defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-default-cpu-tcg-pseries-3.1.ppc64-latest.args`
- Purpose: expected CLI for TCG `pseries-3.1`; key model is `-cpu POWER8`; role is accel-dependent CPU-default coverage; risk: TCG defaults may change across QEMU versions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-default-cpu-tcg-pseries-3.1.ppc64-latest.xml`
- Purpose: normalized XML with explicit POWER8 under TCG; key includes standard spapr device defaults; dependency on non-KVM CPU policy; study note: compare with KVM POWER11 result.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-default-cpu-tcg-pseries-3.1.xml`
- Purpose: sparse source fixture for TCG default CPU inference; role is transformation seed; risk: regression if accel-specific CPU selection logic collapses.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-default-cpu-tcg-pseries-4.2.ppc64-latest.args`
- Purpose: expected CLI for TCG `pseries-4.2`; key is `-cpu POWER9`; role is version+accel CPU default matrix test; risk: version mapping changes.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-default-cpu-tcg-pseries-4.2.ppc64-latest.xml`
- Purpose: canonical XML with POWER9 for TCG/4.2; key fields mirror other pseries normalized forms; integration role is compatibility-lock snapshot.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-default-cpu-tcg-pseries-4.2.xml`
- Purpose: source fixture for TCG default CPU on pseries-4.2; key is omitted `<cpu>`; study note: roundtrip must fill explicit CPU model.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-g3beige-minimal.ppc64-latest.abi-update.args`
- Purpose: ABI-update CLI for `g3beige` with CPU `g3`; key default shift is USB `qemu-xhci`; role is ABI update assertion; risk: default USB model transition impacts guest ABI.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-g3beige-minimal.ppc64-latest.abi-update.xml`
- Purpose: ABI-update normalized XML showing `qemu-xhci`; key symbols include explicit CPU model `g3`; integration role is expected post-update form; note: contrasts non-abi-update OHCI.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-g3beige-minimal.ppc64-latest.args`
- Purpose: standard latest CLI for same case using `pci-ohci`; key divergence vs abi-update is USB controller; role is baseline before ABI switch.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-g3beige-minimal.ppc64-latest.xml`
- Purpose: latest normalized XML with OHCI; key devices are pci-root + virtio balloon; risk: potential confusion when comparing with abi-update variant.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-g3beige-minimal.xml`
- Purpose: minimal source fixture for g3beige; key config only core domain fields; role is default injection test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-mac99-minimal.ppc64-latest.abi-update.args`
- Purpose: ABI-update CLI for ppc64 `mac99`; key CPU `ppc64`, USB `qemu-xhci`; role is ABI migration coverage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-mac99-minimal.ppc64-latest.abi-update.xml`
- Purpose: normalized ABI-update XML with xHCI and virtio balloon; key is explicit custom CPU; risk: ABI changes in default USB model.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-mac99-minimal.ppc64-latest.args`
- Purpose: latest baseline CLI using OHCI; role is comparison target against abi-update variant; study note: same topology except USB model.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-mac99-minimal.ppc64-latest.xml`
- Purpose: normalized XML baseline with OHCI; key/default expansion similar to above.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-mac99-minimal.xml`
- Purpose: sparse source fixture for mac99 ppc64 minimal domain; role: default expansion seed.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-powernv9-minimal.ppc64-latest.abi-update.args`
- Purpose: ABI-update CLI for `powernv9` with POWER9 CPU; key shift USB model xHCI; integration role is default-model ABI tracking.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-powernv9-minimal.ppc64-latest.abi-update.xml`
- Purpose: normalized ABI-update XML (xHCI + balloon + CPU POWER9); risk: powernv device default changes.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-powernv9-minimal.ppc64-latest.args`
- Purpose: non-abi-update baseline CLI with OHCI; role is comparator for ABI update behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-powernv9-minimal.ppc64-latest.xml`
- Purpose: normalized baseline XML with OHCI; note: same machine/CPU, different default USB controller.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-powernv9-minimal.xml`
- Purpose: minimal source fixture for powernv9; role: default population test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-default-models.ppc64-latest.abi-update.args`
- Purpose: broad pseries defaults ABI-update CLI; key symbols: `POWER10`, `qemu-xhci`, `spapr-vscsi`, RTL8139, TPM-spapr, VGA; role: cross-device default model lock; risk: default model drift across many subsystems.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-default-models.ppc64-latest.abi-update.xml`
- Purpose: normalized ABI-update XML for default-model matrix; key configs cover USB/SCSI/network/serial/TPM/video/panic; integration role is high-surface regression sentinel.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-default-models.ppc64-latest.args`
- Purpose: baseline latest CLI variant (OHCI instead of xHCI); role is ABI comparison anchor.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-default-models.ppc64-latest.xml`
- Purpose: normalized baseline XML mirroring abi-update except USB model; study note: isolates single default-model delta.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-default-models.xml`
- Purpose: source fixture with many unspecified models; key is model autoselection coverage; risk: hidden coupling with QEMU defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-graphics.ppc64-latest.args`
- Purpose: expected CLI for graphics-enabled pseries guest; key devices: xHCI, virtio-serial+guest-agent, VNC, VGA, RNG, virtio-net/disk; role: full desktop-like topology test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-graphics.ppc64-latest.xml`
- Purpose: normalized XML with osinfo metadata and full I/O stack; key is VNC+video+input+channel composition; risk: address assignment churn in dense topologies.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-graphics.xml`
- Purpose: source fixture for same graphics stack with fewer explicit details; role: ensures defaults create complete runnable topology.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-headless.ppc64-latest.args`
- Purpose: expected CLI for headless pseries variant; key difference from graphics case is no VNC/video/input; role: headless profile validation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-headless.ppc64-latest.xml`
- Purpose: normalized headless XML with guest-agent channel, rng, balloon, panic; study note: compare to graphics case to isolate UI-related defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-headless.xml`
- Purpose: source headless fixture; integration role is default-address and device-completion test for non-graphical profile.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-minimal.ppc64-latest.abi-update.args`
- Purpose: minimal pseries ABI-update CLI; key USB becomes `qemu-xhci`; role: targeted ABI drift check.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-minimal.ppc64-latest.abi-update.xml`
- Purpose: normalized ABI-update XML with xHCI + balloon + panic; dependency on pseries default-device policies.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-minimal.ppc64-latest.args`
- Purpose: baseline minimal CLI using OHCI; role is comparison against ABI-update variant.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-minimal.ppc64-latest.xml`
- Purpose: normalized baseline minimal XML; key is explicit POWER10 + OHCI + panic defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-pseries-minimal.xml`
- Purpose: sparse minimal source; role: default-insertion baseline for pseries.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-tpm-double.ppc64-latest.err`
- Purpose: expected rejection for two non-proxy TPM devices; key message enforces single TPM limit; role: negative validation assertion.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-tpm-double.xml`
- Purpose: invalid source fixture with duplicated `<tpm model='tpm-spapr'>`; risk tested is unsupported multi-TPM configuration.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-tpmproxy-double.ppc64-latest.err`
- Purpose: expected rejection for two TPM proxy devices; key policy: only one proxy TPM allowed.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-tpmproxy-double.xml`
- Purpose: invalid input with duplicated `spapr-tpm-proxy`; integration role is validator coverage for proxy model constraints.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-tpmproxy-single.ppc64-latest.args`
- Purpose: valid single-proxy TPM CLI; key device `spapr-tpm-proxy,host-path=/dev/tpmrm0`; role: positive TPM proxy path test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-tpmproxy-single.ppc64-latest.xml`
- Purpose: normalized valid XML for single proxy TPM; key includes pseries PCI root and panic defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-tpmproxy-single.xml`
- Purpose: source fixture for single proxy TPM; role: parser input ensuring passthrough backend mapping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-tpmproxy-with-tpm.ppc64-latest.args`
- Purpose: valid mixed TPM CLI (proxy + emulator TPM); key includes both `spapr-tpm-proxy` and `tpm-spapr`; study note: confirms “one per class” policy.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-tpmproxy-with-tpm.ppc64-latest.xml`
- Purpose: normalized XML for mixed TPM configuration; integration role: validates coexistence rules and addressing.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppc64-tpmproxy-with-tpm.xml`
- Purpose: source mixed TPM fixture; risk: formatting/indent quirks still must parse identically.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppce500-serial.ppc-latest.args`
- Purpose: expected CLI for ppce500 direct-kernel with native serial; key is `-serial` + kernel/initrd/cmdline.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppce500-serial.ppc-latest.xml`
- Purpose: normalized ppc XML with serial+console and OHCI; role: boot + console mapping test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/ppce500-serial.xml`
- Purpose: source fixture for ppce500 serial boot; key difference is less explicit default devices.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-basic.ppc64-latest.args`
- Purpose: baseline pseries CLI with serial console and no balloon; role: canonical simple pseries boot profile.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-basic.ppc64-latest.xml`
- Purpose: normalized basic pseries XML; key symbols: `spapr-vty` serial, panic model `pseries`, OHCI default USB.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-basic.xml`
- Purpose: source basic fixture with console spapr-vio address; role: exercises console-to-serial auto-pairing and defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-console-native.ppc64-latest.args`
- Purpose: expected CLI where `<console type='pty'/>` implies native spapr serial device; key output is `spapr-vty` device.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-console-native.ppc64-latest.xml`
- Purpose: normalized XML showing auto-created matching `<serial>` for native console; role: compatibility behavior lock.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-console-native.xml`
- Purpose: source fixture documenting expected serial auto-creation from console-only input; study note: comment explains intended invariant.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-console-virtio.ppc64-latest.args`
- Purpose: expected CLI for virtio console-only setup; key devices `virtio-serial-pci` + `virtconsole`; role: non-native console mapping test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-console-virtio.ppc64-latest.xml`
- Purpose: normalized XML with virtio console target and no auto native serial; risk: accidental serial auto-add would regress semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-console-virtio.xml`
- Purpose: source fixture explicitly requiring no serial auto-creation for virtio console; role: behavior guardrail.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-compat-power10.ppc64-latest.args`
- Purpose: expected CLI for host-model with `max-cpu-compat=power10`; key machine option and `-cpu host`; role: CPU-compat negotiation test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-compat-power10.ppc64-latest.err`
- Purpose: expected runtime incompatibility message (`CPU incompatible with host`); role: negative host capability path.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-compat-power10.ppc64-latest.xml`
- Purpose: normalized host-model XML with `<model fallback='allow'>power10</model>` and `check='partial'`; study note: translation sets permissive fallback but still may fail at runtime.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-compat-power10.xml`
- Purpose: source fixture for power10 compatibility request; role: input contract for `max-cpu-compat` emission.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-compat-power11.ppc64-latest.args`
- Purpose: same compat flow targeting `power11`; key is machine option `max-cpu-compat=power11`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-compat-power11.ppc64-latest.err`
- Purpose: expected host incompatibility error; role: negative matrix entry for unsupported compat level.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-compat-power11.ppc64-latest.xml`
- Purpose: normalized host-model XML with model `power11`; risk: naming case/syntax drift (`power11` vs `POWER11`) across layers.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-compat-power11.xml`
- Purpose: source request for host-model power11 compatibility.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-compat-power9.ppc64-latest.args`
- Purpose: compat flow for `power9`; key includes added OHCI/serial defaults in this fixture profile.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-compat-power9.ppc64-latest.err`
- Purpose: expected incompatibility error for power9 on host.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-compat-power9.ppc64-latest.xml`
- Purpose: normalized XML with host-model `power9` plus serial/console defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-compat-power9.xml`
- Purpose: source input for power9 compat request; role: parser-to-machine-option mapping test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-compat.ppc64-latest.args`
- Purpose: generic compat case requesting `power7`; key machine option `max-cpu-compat=power7`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-compat.ppc64-latest.xml`
- Purpose: normalized XML host-model with fallback `allow` power7.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-compat.xml`
- Purpose: source compatibility fixture; role: baseline for compat syntax translation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-exact.ppc64-latest.args`
- Purpose: exact custom CPU CLI (`-cpu POWER7`); key: no host-model/compat mode.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-exact.ppc64-latest.xml`
- Purpose: normalized exact CPU XML with vendor IBM and fallback allow; role: custom CPU matching semantics test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-exact.xml`
- Purpose: source fixture for exact CPU matching; study note: confirm vendor element survives roundtrip.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-le.ppc64-latest.args`
- Purpose: expected CLI for little-endian pseries guest (`ppc64le`) with KVM POWER11.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-le.ppc64-latest.xml`
- Purpose: normalized XML confirms `arch='ppc64le'` while emulator remains `qemu-system-ppc64`; risk: endianness mis-detection regressions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-cpu-le.xml`
- Purpose: source fixture for ppc64le architecture handling.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-default-phb-numa-node.ppc64-latest.err`
- Purpose: expected validation error forbidding NUMA node on default PHB index 0.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-default-phb-numa-node.xml`
- Purpose: invalid input assigning `<node>` under default PHB target index 0; role: PHB/NUMA policy enforcement.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-features-invalid-machine.x86_64-latest.err`
- Purpose: expected error when pSeries-only feature (`hpt`) is used on x86 `pc` machine.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-features-invalid-machine.xml`
- Purpose: invalid cross-architecture feature fixture; key config `<hpt resizing='enabled'/>` on x86.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-features.ppc64-latest.args`
- Purpose: expected CLI for pseries feature flags; key machine options include `resize-hpt`, `cap-htm`, `cap-nested-hv`, `cap-cfpc/sbbc/ibs`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-features.ppc64-latest.xml`
- Purpose: normalized XML expressing pseries feature matrix in `<features>`; role: feature-to-machine-option mapping lock.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-features.xml`
- Purpose: source feature fixture (e.g., HPT max page size in GiB); study note: normalization converts units (`GiB` to `KiB`).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-hostdevs-1.ppc64-latest.args`
- Purpose: expected CLI for PHB auto-creation and hostdev placement by isolation group; key extra `spapr-pci-host-bridge` devices and `vfio-pci` bus mapping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-hostdevs-1.ppc64-latest.xml`
- Purpose: normalized XML with explicit PHBs indexes 0/1/2 and hostdev/interface addresses; role: IOMMU group aware placement validation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-hostdevs-1.xml`
- Purpose: source fixture with comments describing group-driven PHB allocation behavior; risk: hostdev grouping logic regressions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-hostdevs-2.ppc64-latest.args`
- Purpose: expected CLI for explicit-address hostdev sharing PHB with pre-addressed SCSI controller plus another isolated hostdev.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-hostdevs-2.ppc64-latest.xml`
- Purpose: normalized XML with PHBs and fixed hostdev addresses; role: precedence of user-assigned address over automatic isolation grouping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-hostdevs-2.xml`
- Purpose: source scenario documenting address-forced PHB decisions and additional PHB creation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-hostdevs-3.ppc64-latest.args`
- Purpose: expected CLI for address-driven PHB index 2 placement and co-placement of same group hostdev.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-hostdevs-3.ppc64-latest.xml`
- Purpose: normalized XML with hostdevs on bus 2 and explicit PHBs 0..2; integration role: group+address combined logic test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-hostdevs-3.xml`
- Purpose: source fixture for same co-placement rule; key study point is target PHB chosen by user address.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-many-buses-1.ppc64-latest.args`
- Purpose: expected CLI when device targets non-existing PCI bus 1, forcing PHB creation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-many-buses-1.ppc64-latest.xml`
- Purpose: normalized XML with auto-added PHB index 1 and addressed SCSI controller; role: sparse-bus completion logic.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-many-buses-1.xml`
- Purpose: source fixture explicitly requiring bus-gap filling by libvirt.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-many-buses-2.ppc64-latest.args`
- Purpose: expected CLI when buses 0 and 2 imply auto-added bus 1 PHB.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-many-buses-2.ppc64-latest.xml`
- Purpose: normalized XML showing PHBs 0/1/2 contiguous; risk: non-contiguous index handling bugs.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-many-buses-2.xml`
- Purpose: source fixture for controller index gap filling behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-many-devices.ppc64-latest.args`
- Purpose: expected CLI for 32 virtio-scsi controllers overflowing first PHB capacity; key is 31 on bus0 + one on bus1.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-many-devices.ppc64-latest.xml`
- Purpose: normalized XML with 32 controllers and auto-added second PHB; role: high-cardinality device placement stress test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-many-devices.xml`
- Purpose: source stress fixture with many repeated controllers; risk: address allocator scalability/overflow regression.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-no-parallel.ppc64-latest.err`
- Purpose: expected rejection because pseries does not support parallel ports.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-no-parallel.xml`
- Purpose: invalid input containing `<parallel type='pty'/>`; role: architecture-specific device validation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-nvram.ppc64-latest.args`
- Purpose: expected CLI for pseries NVRAM with explicit spapr-vio reg via `-global spapr-nvram.reg=0x4000`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-nvram.ppc64-latest.xml`
- Purpose: normalized XML with `<nvram><address type='spapr-vio' reg='0x00004000'/>`; integration role: vio address plumbing test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-nvram.xml`
- Purpose: source fixture for user-assigned NVRAM vio address.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-panic-address.ppc64-latest.err`
- Purpose: expected rejection when manually setting panic address for model `pseries`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-panic-address.xml`
- Purpose: invalid input with `<panic><address type='isa'...`; role: panic-address policy enforcement.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-panic-missing.ppc64-latest.args`
- Purpose: expected CLI where panic is auto-added for pseries when unspecified.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-panic-missing.ppc64-latest.xml`
- Purpose: normalized XML showing injected `<panic model='pseries'/>`; study note: default addition behavior check.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-panic-missing.xml`
- Purpose: source fixture without panic device; role: default panic injection path.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-panic-no-address.ppc64-latest.args`
- Purpose: expected CLI when panic requested without explicit address; same resulting default panic device.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-panic-no-address.ppc64-latest.xml`
- Purpose: normalized XML with `<panic model='pseries'/>` and no custom address.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-panic-no-address.xml`
- Purpose: source fixture requesting panic generically (`<panic/>`); role: model inference test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-default-missing.ppc64-latest.args`
- Purpose: expected CLI where libvirt inserts missing default PHB index 0 before user-specified 1/2.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-default-missing.ppc64-latest.xml`
- Purpose: normalized XML with PHBs 0,1,2; role: automatic default PHB restoration.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-default-missing.xml`
- Purpose: source fixture intentionally omitting PHB 0; risk tested: incomplete controller set handling.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-invalid-target-index-1.ppc64-latest.err`
- Purpose: expected error when PHB index 0 has nonzero target index.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-invalid-target-index-1.xml`
- Purpose: invalid fixture for index/target invariant.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-invalid-target-index-2.ppc64-latest.err`
- Purpose: expected error when nonzero PHB index maps to target index 0.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-invalid-target-index-2.xml`
- Purpose: invalid reverse-mapping fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-invalid-target-index-3.ppc64-latest.err`
- Purpose: expected range-check error for target index 31 (allowed 0–30).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-invalid-target-index-3.xml`
- Purpose: invalid max-PHB-limit fixture; integration role: bounds enforcement.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-numa-node.ppc64-latest.args`
- Purpose: expected CLI for multi-NUMA pseries with PHB NUMA affinity (`numa_node` on selected PHBs).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-numa-node.ppc64-latest.xml`
- Purpose: normalized XML with CPU NUMA cells, memnode pinning, and PHB `<node>` mapping for indexes 1 and 3.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-numa-node.xml`
- Purpose: source fixture for valid PHB NUMA-node assignment (non-default PHBs only).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-simple.ppc64-latest.args`
- Purpose: expected CLI with two PHBs and two NICs split across bus0/bus1.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-simple.ppc64-latest.xml`
- Purpose: normalized XML explicitly modeling PHB 0/1 and interface PCI addresses.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-simple.xml`
- Purpose: source fixture with two `pci-root` controllers; role: basic multi-PHB connectivity test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-user-alias.ppc64-latest.args`
- Purpose: expected CLI preserving user alias (`ua-phb1`) in QEMU bus references.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-user-alias.ppc64-latest.xml`
- Purpose: normalized XML retaining `<alias>` on PHB controllers while mapping physical buses correctly.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-phb-user-alias.xml`
- Purpose: source fixture for alias-stability behavior; risk: alias stripping or remap bugs.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial+console-native.ppc64-latest.args`
- Purpose: expected CLI where explicit serial+console collapse onto one native spapr-vty backend.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial+console-native.ppc64-latest.xml`
- Purpose: normalized XML with matched serial/console sharing same spapr-vio reg.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial+console-native.xml`
- Purpose: source fixture documenting serial+console matching behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial-compat.ppc64-latest.args`
- Purpose: expected CLI converting legacy `isa-serial` target into native spapr-vty.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial-compat.ppc64-latest.xml`
- Purpose: normalized XML shows converted target type/model `spapr-vio-serial`/`spapr-vty`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial-compat.xml`
- Purpose: source backwards-compat fixture; role: migration compatibility coverage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial-invalid-machine.x86_64-latest.err`
- Purpose: expected error using pseries serial target on x86 machine.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial-invalid-machine.xml`
- Purpose: invalid cross-machine serial-target fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial-native.ppc64-latest.args`
- Purpose: expected native pseries serial CLI from generic `<serial type='pty'/>`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial-native.ppc64-latest.xml`
- Purpose: normalized XML with explicit native serial target and auto console pairing.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial-native.xml`
- Purpose: source fixture asserting default pseries serial target selection.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial-pci.ppc64-latest.args`
- Purpose: expected CLI for PCI serial device (`pci-serial`) instead of spapr-vio serial.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial-pci.ppc64-latest.xml`
- Purpose: normalized XML with `<target type='pci-serial'>` and explicit PCI address.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial-pci.xml`
- Purpose: source fixture for PCI-attached serial mapping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial-usb.ppc64-latest.args`
- Purpose: expected CLI for USB serial (`usb-serial`) attached to xHCI controller.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial-usb.ppc64-latest.xml`
- Purpose: normalized XML with USB serial target; role: USB-bus serial placement coverage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-serial-usb.xml`
- Purpose: source fixture noting qemuxmlconftest limitations for showing USB address in normalized XML.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-spaprvio-invalid.ppc64-latest.err`
- Purpose: expected error when spapr-vio `reg` exceeds 32-bit range.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-spaprvio-invalid.xml`
- Purpose: invalid fixture with `reg='0x0000000100000000'`; role: integer bounds validation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-usb-default.ppc64-latest.args`
- Purpose: expected CLI showing default USB controller insertion (`pci-ohci`) on pseries.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-usb-default.ppc64-latest.xml`
- Purpose: normalized XML with OHCI + serial/console defaults; role: default-USB policy test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-usb-default.xml`
- Purpose: source fixture lacking USB controller, relying on defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-usb-kbd.ppc64-latest.args`
- Purpose: expected CLI for USB keyboard attachment; key `usb-kbd` on default OHCI bus.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-usb-kbd.ppc64-latest.xml`
- Purpose: normalized XML includes `<input type='keyboard' bus='usb'/>` and resolved controller address.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-usb-kbd.xml`
- Purpose: source fixture for keyboard-on-USB behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-usb-multi.ppc64-latest.args`
- Purpose: expected CLI with two USB controllers (`piix3-uhci` and `pci-ohci`).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-usb-multi.ppc64-latest.xml`
- Purpose: normalized XML preserving multi-controller indices and addresses.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-usb-multi.xml`
- Purpose: source fixture for multiple USB controller coexistence.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-vio-address-clash.ppc64-latest.err`
- Purpose: expected XML-level conflict error for duplicate spapr-vio `reg` (`0x4000`).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-vio-address-clash.xml`
- Purpose: invalid fixture intentionally reusing vio addresses across serial and SCSI controller; role: uniqueness constraint validation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-vio-user-assigned.ppc64-latest.args`
- Purpose: expected CLI honoring mixed user-assigned and auto-assigned spapr-vio regs across serial/SCSI devices.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-vio-user-assigned.ppc64-latest.xml`
- Purpose: normalized XML with deterministic vio `reg` allocation and preserved explicit assignments; key role: allocator stability test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-vio-user-assigned.xml`
- Purpose: source fixture combining explicit and implicit vio addresses; risk: allocation collisions if ordering logic changes.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-vio.ppc64-latest.args`
- Purpose: expected CLI for fully auto-assigned vio addresses with two serials, two SCSI controllers, and disk.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-vio.ppc64-latest.xml`
- Purpose: normalized XML showing assigned vio regs (`0x2000`, `0x3000`, `0x30000000`, etc.); integration role: deterministic address allocator validation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pseries-vio.xml`
- Purpose: source fixture with all-vio addresses unspecified; role: auto-allocation baseline.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pstore-acpi-erst.x86_64-latest.args`
- Purpose: expected CLI for ACPI ERST pstore backend; key objects are `memory-backend-file` and `acpi-erst` device.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pstore-acpi-erst.x86_64-latest.xml`
- Purpose: normalized XML with `<pstore backend='acpi-erst'>` path/size/address; dependencies include q35 PCI topology and ACPI support.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pstore-acpi-erst.xml`
- Purpose: source fixture (already nearly normalized) for pstore backend mapping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pv-spinlock-disabled.x86_64-latest.args`
- Purpose: expected CLI for disabled pv spinlock (`kvm-pv-unhalt=off`).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pv-spinlock-disabled.x86_64-latest.xml`
- Purpose: normalized XML with `<pvspinlock state='off'/>`; role: feature-to-CPU-flag mapping test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pv-spinlock-disabled.xml`
- Purpose: source fixture for pvspinlock-off behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pv-spinlock-enabled.x86_64-latest.args`
- Purpose: expected CLI for enabled pv spinlock (`kvm-pv-unhalt=on`).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pv-spinlock-enabled.x86_64-latest.xml`
- Purpose: normalized XML with `<pvspinlock state='on'/>`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pv-spinlock-enabled.xml`
- Purpose: source fixture for pvspinlock-on mapping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pvpanic-pci-aarch64.aarch64-latest.args`
- Purpose: expected CLI for `pvpanic-pci` on aarch64 virt/EFI guest; key device `pvpanic-pci` on `pcie.0`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pvpanic-pci-aarch64.aarch64-latest.xml`
- Purpose: normalized XML including EFI loader/nvram defaults and `<panic model='pvpanic'>` PCI address.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pvpanic-pci-aarch64.xml`
- Purpose: source fixture for pvpanic PCI on aarch64 with minimal firmware declaration.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pvpanic-pci-invalid-address-aarch64.aarch64-latest.err`
- Purpose: expected validation error: pvpanic supports only PCI address type.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pvpanic-pci-invalid-address-aarch64.xml`
- Purpose: invalid fixture using ISA address for pvpanic.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pvpanic-pci-no-address-aarch64.aarch64-latest.args`
- Purpose: expected CLI with auto-assigned PCI slot for pvpanic on aarch64.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pvpanic-pci-no-address-aarch64.aarch64-latest.xml`
- Purpose: normalized XML with resolved PCI address for `<panic model='pvpanic'/>`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pvpanic-pci-no-address-aarch64.xml`
- Purpose: source fixture testing pvpanic address auto-allocation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pvpanic-pci-x86_64.x86_64-latest.args`
- Purpose: expected CLI for pvpanic on x86 legacy `pc`; key is explicit `pvpanic-pci` on `pci.0` slot 4.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pvpanic-pci-x86_64.x86_64-latest.xml`
- Purpose: normalized x86 XML with panic PCI address and no ACPI.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/pvpanic-pci-x86_64.xml`
- Purpose: source x86 pvpanic fixture with explicit PCI address.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/q35-default-devices-only.x86_64-latest.args`
- Purpose: expected CLI for minimal q35 domain expanded to default root ports/USB/watchdog/balloon; key is auto-root-port scaffold.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/q35-default-devices-only.x86_64-latest.xml`
- Purpose: normalized XML showing all injected default q35 devices and PCIe topology; role: default topology baseline.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/q35-default-devices-only.xml`
- Purpose: sparse source fixture with only emulator; study note: strong signal for default-device policy changes.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/q35-dmi-bad-address1.x86_64-latest.err`
- Purpose: expected parser error for duplicate PCI controller index `2`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/q35-dmi-bad-address1.xml`
- Purpose: invalid fixture mixing DMI/pci-bridge controllers with duplicate index.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/q35-dmi-bad-address2.x86_64-latest.err`
- Purpose: expected address-controller compatibility error for DMI bridge placed under wrong upstream controller type.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/q35-dmi-bad-address2.xml`
- Purpose: invalid fixture for controller hierarchy validation in q35 PCIe topology.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/q35-multifunction.x86_64-latest.args`
- Purpose: expected CLI for dense q35 root-port layout testing multifunction slot/function packing and port numbering.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/q35-multifunction.x86_64-latest.xml`
- Purpose: normalized XML with 18 pcie-root-port controllers and explicit multifunction semantics; role: PCIe allocator/hierarchy stress test.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/q35-multifunction.xml`
- Purpose: source fixture with partial/manual multifunction hints; study note: validates auto-completion of missing root ports/targets.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/q35-pci-force-address.x86_64-latest.args`
- Purpose: expected CLI for forced legacy PCI placement on q35 via DMI-to-PCI bridge and subordinate PCI bridge; key symbols: `i82801b11-bridge`, `pci-bridge`, forced NIC/audio buses; role: mixed PCIe/PCI address-forcing compatibility test; risk: bridge model/address rules are fragile across QEMU versions.

