# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/machine-loadparm-multiple-disks-nets-s390.s390x-latest.args

Source group: `group-029811-3d7be7ee63fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `machine-aeskeywrap-on-cap.xml`
- **Purpose:** Base input domain XML enabling s390 keywrap AES.
- **Key config/integration:** `<keywrap><cipher name='aes' state='on'/>`; s390 ccw disk, minimal devices.
- **Risks/study notes:** Depends on machine capability support; compare with `-caps` expansion outputs.

### `machine-aeskeywrap-on-caps.s390x-latest.args`
- **Purpose:** Expected QEMU CLI for AES keywrap on s390 with latest caps.
- **Key config/integration:** `-machine ... aes-key-wrap=on`; secret master key object; virtio-ccw disk.
- **Risks/study notes:** Fails on older QEMU lacking `aes-key-wrap`; key file path must exist.

### `machine-aeskeywrap-on-caps.s390x-latest.xml`
- **Purpose:** Canonicalized post-capabilities XML for AES keywrap case.
- **Key config/integration:** Adds normalized CPU model, pci-root/audio/panic defaults plus `<keywrap aes on>`.
- **Risks/study notes:** Confirms libvirt adds default devices during parse/format.

### `machine-aeskeywrap-on-caps.xml`
- **Purpose:** Pre-capabilities XML for AES keywrap test variant.
- **Key config/integration:** Similar to base, less explicit driver/default elements.
- **Risks/study notes:** Used to verify normalization into `latest.xml` + CLI args.

### `machine-aliases1.x86_64-latest.args`
- **Purpose:** Expected CLI proving stable machine-device aliasing on `pc`/qemu accel.
- **Key config/integration:** `-accel tcg`, explicit `piix3-usb-uhci`, `ide-hd`, balloon PCI addresses.
- **Risks/study notes:** Alias/address drift can break migration compatibility.

### `machine-aliases1.x86_64-latest.xml`
- **Purpose:** Expanded XML with concrete controller addresses/inputs for alias test.
- **Key config/integration:** IDE+USB+PCI root controllers, PS/2 input, audio none, virtio balloon.
- **Risks/study notes:** Confirms deterministic address assignment.

### `machine-aliases1.xml`
- **Purpose:** Minimal source XML for alias expansion test #1.
- **Key config/integration:** Only IDE controller + virtio balloon declared.
- **Risks/study notes:** Validates libvirt fills implied defaults consistently.

### `machine-aliases2.x86_64-latest.args`
- **Purpose:** Same alias test under KVM domain type.
- **Key config/integration:** `-accel kvm`; otherwise near-identical topology/device emission to aliases1.
- **Risks/study notes:** Checks behavior parity between `qemu` and `kvm` domain types.

### `machine-aliases2.x86_64-latest.xml`
- **Purpose:** Canonicalized XML for aliases2 KVM case.
- **Key config/integration:** Domain type `kvm`, explicit machine `pc`, full defaults.
- **Risks/study notes:** Ensures type conversion does not alter device mapping.

### `machine-aliases2.xml`
- **Purpose:** Source XML for aliases2, with less explicit OS machine.
- **Key config/integration:** `<type arch='x86_64'>hvm</type>` plus minimal devices.
- **Risks/study notes:** Tests machine default resolution to `pc`.

### `machine-core-off.x86_64-latest.args`
- **Purpose:** CLI expectation for guest core dump disabled.
- **Key config/integration:** `-machine ... dump-guest-core=off`.
- **Risks/study notes:** Regression risk if memory/coredump flags move between QEMU options.

### `machine-core-off.x86_64-latest.xml`
- **Purpose:** Canonical XML with core dump flag retained.
- **Key config/integration:** `<memory dumpCore='off'>...`; standard x86 defaults.
- **Risks/study notes:** Verifies XML attribute -> machine option translation.

### `machine-core-off.xml`
- **Purpose:** Input XML for dumpCore off path.
- **Key config/integration:** Similar to latest but less expanded controllers.
- **Risks/study notes:** Ensures no semantic loss during normalization.

### `machine-core-on.x86_64-latest.args`
- **Purpose:** CLI expectation for explicit core dump enabled.
- **Key config/integration:** `-machine ... dump-guest-core=on`.
- **Risks/study notes:** Confirms explicit `on` is emitted, not omitted as default.

### `machine-core-on.x86_64-latest.xml`
- **Purpose:** Canonical XML for dumpCore on.
- **Key config/integration:** `<memory dumpCore='on'>`.
- **Risks/study notes:** Cross-check with off case for strict polarity handling.

### `machine-core-on.xml`
- **Purpose:** Source XML for dumpCore on case.
- **Key config/integration:** Minimal form with explicit memory attribute.
- **Risks/study notes:** Tests stable round-trip of boolean machine flag.

### `machine-deakeywrap-off-cap.s390x-latest.args`
- **Purpose:** CLI for DEA keywrap disabled.
- **Key config/integration:** `-machine ... dea-key-wrap=off`.
- **Risks/study notes:** Requires s390 capability for DEA keywrap toggling.

### `machine-deakeywrap-off-cap.s390x-latest.xml`
- **Purpose:** Expanded XML for DEA off test.
- **Key config/integration:** `<keywrap><cipher name='dea' state='off'/>`.
- **Risks/study notes:** Verifies unsupported/default handling doesn’t flip state.

### `machine-deakeywrap-off-cap.xml`
- **Purpose:** Source XML DEA-off (cap variant).
- **Key config/integration:** Minimal device set + keywrap dea off.
- **Risks/study notes:** Baseline for parsing with explicit state off.

### `machine-deakeywrap-off-caps.s390x-latest.args`
- **Purpose:** Same DEA-off under `caps` fixture naming.
- **Key config/integration:** Expected same QEMU emission as `-cap` case.
- **Risks/study notes:** Detects differences in capability fixture paths only.

### `machine-deakeywrap-off-caps.s390x-latest.xml`
- **Purpose:** Canonical XML for DEA-off caps scenario.
- **Key config/integration:** Expanded controllers/audio/panic + keywrap off.
- **Risks/study notes:** Ensures both cap/caps datasets produce equivalent domain.

### `machine-deakeywrap-off-caps.xml`
- **Purpose:** Source XML DEA-off caps.
- **Key config/integration:** Same logical config, less canonical formatting.
- **Risks/study notes:** Round-trip normalization check.

### `machine-deakeywrap-on-cap.s390x-latest.args`
- **Purpose:** CLI for DEA keywrap enabled.
- **Key config/integration:** `-machine ... dea-key-wrap=on`.
- **Risks/study notes:** Requires machine support; otherwise launch failure.

### `machine-deakeywrap-on-cap.s390x-latest.xml`
- **Purpose:** Expanded XML DEA on (cap).
- **Key config/integration:** `<cipher name='dea' state='on'/>`.
- **Risks/study notes:** Verifies boolean on state mapped exactly.

### `machine-deakeywrap-on-cap.xml`
- **Purpose:** Source XML for DEA on.
- **Key config/integration:** Minimal config with keywrap on.
- **Risks/study notes:** Input normalization baseline.

### `machine-deakeywrap-on-caps.s390x-latest.args`
- **Purpose:** CLI for DEA-on caps dataset.
- **Key config/integration:** Same as cap version; includes secret + memory backend.
- **Risks/study notes:** Fixture duplication helps guard parser/context variance.

### `machine-deakeywrap-on-caps.s390x-latest.xml`
- **Purpose:** Canonical XML DEA-on caps.
- **Key config/integration:** Expanded defaults + keywrap dea on.
- **Risks/study notes:** Compare with off version for only-state delta.

### `machine-deakeywrap-on-caps.xml`
- **Purpose:** Source XML DEA-on caps.
- **Key config/integration:** Minimal input form.
- **Risks/study notes:** Ensures deterministic formatting and semantics.

### `machine-i8042-off-explicit-ps2-inputs.x86_64-latest.err`
- **Purpose:** Negative test expected error.
- **Key config/integration:** Error: PS/2 input devices require PS/2 feature enabled.
- **Risks/study notes:** Validates frontend config checks before QEMU invocation.

### `machine-i8042-off-explicit-ps2-inputs.xml`
- **Purpose:** Invalid input combining `ps2 off` and explicit PS/2 devices.
- **Key config/integration:** `<features><ps2 state='off'/>` + mouse/keyboard `bus='ps2'`.
- **Risks/study notes:** Enforces mutually incompatible config detection.

### `machine-i8042-off-vmport-on.x86_64-latest.err`
- **Purpose:** Negative test expected error for vmport+ps2-off.
- **Key config/integration:** vmport requires PS/2 infra.
- **Risks/study notes:** Captures dependency chain of VMware vmport on i8042.

### `machine-i8042-off-vmport-on.xml`
- **Purpose:** Invalid vmport + disabled PS/2 input stack.
- **Key config/integration:** `<vmport state='on'/>` with `<ps2 state='off'/>`.
- **Risks/study notes:** Guards against contradictory feature toggles.

### `machine-i8042-off.x86_64-latest.args`
- **Purpose:** Valid PS/2-disabled CLI on q35.
- **Key config/integration:** `-machine q35,...,i8042=off`; no PS/2 input devices emitted.
- **Risks/study notes:** Confirms feature gate removes implicit input devices.

### `machine-i8042-off.x86_64-latest.xml`
- **Purpose:** Canonical XML with PS/2 off.
- **Key config/integration:** `<features><ps2 state='off'/>`; q35 roots/sata/watchdog defaults.
- **Risks/study notes:** Ensures no implicit ps2 mouse/keyboard appears.

### `machine-i8042-off.xml`
- **Purpose:** Minimal input for i8042 off.
- **Key config/integration:** q35 + usb none + ps2 off.
- **Risks/study notes:** Baseline for default-device suppression behavior.

### `machine-i8042-on.x86_64-latest.args`
- **Purpose:** Valid PS/2-enabled CLI.
- **Key config/integration:** `-machine q35,...,i8042=on`.
- **Risks/study notes:** Should allow implicit PS/2 devices in expanded XML.

### `machine-i8042-on.x86_64-latest.xml`
- **Purpose:** Canonical XML with PS/2 enabled.
- **Key config/integration:** Adds PS/2 mouse+keyboard devices.
- **Risks/study notes:** Paired diff with `i8042-off` verifies feature effect.

### `machine-i8042-on.xml`
- **Purpose:** Source XML enabling ps2.
- **Key config/integration:** Feature explicit, minimal devices.
- **Risks/study notes:** Ensures parser respects explicit `on` not only defaults.

### `machine-keywrap-none-caps.s390x-latest.args`
- **Purpose:** CLI when no keywrap configured.
- **Key config/integration:** No `aes-key-wrap`/`dea-key-wrap` machine flags.
- **Risks/study notes:** Confirms absence handling (not forced off/on).

### `machine-keywrap-none-caps.s390x-latest.xml`
- **Purpose:** Canonical XML without `<keywrap>`.
- **Key config/integration:** Standard s390 defaults only.
- **Risks/study notes:** Useful baseline for keywrap feature matrix.

### `machine-keywrap-none-caps.xml`
- **Purpose:** Source no-keywrap XML (caps).
- **Key config/integration:** Minimal s390 domain.
- **Risks/study notes:** Round-trip should not invent keywrap block.

### `machine-keywrap-none.s390x-latest.args`
- **Purpose:** Non-caps variant of no-keywrap CLI.
- **Key config/integration:** Same omission of keywrap flags.
- **Risks/study notes:** Ensures capability fixture naming does not affect output.

### `machine-keywrap-none.s390x-latest.xml`
- **Purpose:** Canonical XML no keywrap.
- **Key config/integration:** Expanded CPU/device defaults.
- **Risks/study notes:** Baseline for DEA/AES toggled tests.

### `machine-keywrap-none.xml`
- **Purpose:** Source XML no keywrap.
- **Key config/integration:** Minimal configuration.
- **Risks/study notes:** Confirms null feature state survives parse/format.

### `machine-loadparm-hostdev.s390x-9.1.0.args`
- **Purpose:** QEMU 9.1 machine-level `loadparm` fallback for hostdev boot.
- **Key config/integration:** `-machine ... loadparm=2`; hostdev vfio-ccw bootindex=1.
- **Risks/study notes:** Version-sensitive behavior: machine option used when device option unavailable.

### `machine-loadparm-hostdev.s390x-9.1.0.xml`
- **Purpose:** Canonical XML with hostdev boot loadparm.
- **Key config/integration:** `<hostdev ...><boot order='1' loadparm='2'/>`.
- **Risks/study notes:** Tracks semantics independent of backend encoding style.

### `machine-loadparm-hostdev.s390x-latest.args`
- **Purpose:** Latest-capability hostdev loadparm CLI.
- **Key config/integration:** Device-level `loadparm` on `vfio-ccw` device JSON.
- **Risks/study notes:** Confirms migration from machine-global to per-device option in newer QEMU.

### `machine-loadparm-hostdev.s390x-latest.xml`
- **Purpose:** Canonical XML (same logical config as 9.1).
- **Key config/integration:** Hostdev boot loadparm retained.
- **Risks/study notes:** Encodes stable XML despite different CLI generation path.

### `machine-loadparm-hostdev.xml`
- **Purpose:** Source XML for hostdev loadparm.
- **Key config/integration:** Minimal hostdev with boot order/loadparm.
- **Risks/study notes:** Good for validating hostdev+s390 boot metadata parser.

### `machine-loadparm-multiple-disks-nets-s390.s390x-9.1.0.args`
- **Purpose:** Multi-boot-device loadparm on older machine version.
- **Key config/integration:** Machine `loadparm=SYSTEM1`; per-device bootindex, no per-device loadparm fields.
- **Risks/study notes:** Older QEMU may only support one machine-level loadparm.

### `machine-loadparm-multiple-disks-nets-s390.s390x-9.1.0.xml`
- **Purpose:** Canonical XML with per-device loadparm intent.
- **Key config/integration:** Disk1 `SYSTEM1`, disk2 `3`, net `2.LP`.
- **Risks/study notes:** Demonstrates libvirt abstract model > backend capability.

### `machine-loadparm-multiple-disks-nets-s390.s390x-latest.args`
- **Purpose:** Latest CLI emitting per-device loadparm.
- **Key config/integration:** `virtio-blk-ccw`/`virtio-net-ccw` each carry `loadparm`.
- **Risks/study notes:** Ensures granular boot metadata on modern QEMU.

### `machine-loadparm-multiple-disks-nets-s390.s390x-latest.xml`
- **Purpose:** Canonical expanded XML for multi-device loadparm.
- **Key config/integration:** Two disks + two NICs with boot order/loadparm mapping.
- **Risks/study notes:** Sensitive to case normalization (`SYSTEM1`, `2.LP`).

### `machine-loadparm-multiple-disks-nets-s390.xml`
- **Purpose:** Source XML for complex loadparm case.
- **Key config/integration:** Mixed case inputs (`system1`, `2.lp`) and short ccw devno.
- **Risks/study notes:** Tests canonicalization (uppercasing, zero padding).

### `machine-loadparm-net-s390.s390x-9.1.0.args`
- **Purpose:** NIC boot loadparm on 9.1 machine.
- **Key config/integration:** Machine-level `loadparm=2`, NIC bootindex=1.
- **Risks/study notes:** Version split like hostdev/disk cases.

### `machine-loadparm-net-s390.s390x-9.1.0.xml`
- **Purpose:** Canonical XML for NIC loadparm.
- **Key config/integration:** `<interface ...><boot order='1' loadparm='2'/>`.
- **Risks/study notes:** Confirms net device supports loadparm semantically.

### `machine-loadparm-net-s390.s390x-latest.args`
- **Purpose:** Latest per-NIC loadparm CLI.
- **Key config/integration:** `virtio-net-ccw ... "loadparm":"2"`.
- **Risks/study notes:** Backend feature-gated emission.

### `machine-loadparm-net-s390.s390x-latest.xml`
- **Purpose:** Canonical XML for latest NIC loadparm path.
- **Key config/integration:** Same logical device boot metadata.
- **Risks/study notes:** Keeps XML stable across backend changes.

### `machine-loadparm-net-s390.xml`
- **Purpose:** Source XML for NIC-only loadparm.
- **Key config/integration:** User-mode net, boot/loadparm on interface.
- **Risks/study notes:** Baseline for parser + devno normalization.

### `machine-loadparm-s390-char-invalid.x86_64-latest.err`
- **Purpose:** Validation error fixture for invalid character in loadparm.
- **Key config/integration:** Rejects `?` outside `[A-Za-z0-9.]` plus spaces.
- **Risks/study notes:** Prevents backend rejection and undefined firmware behavior.

### `machine-loadparm-s390-char-invalid.xml`
- **Purpose:** Invalid XML using `loadparm='sys1?'`.
- **Key config/integration:** Disk boot metadata on s390 virtio disk.
- **Risks/study notes:** Tests strict char whitelist and error text.

### `machine-loadparm-s390-len-invalid.x86_64-latest.err`
- **Purpose:** Validation error fixture for too-long loadparm.
- **Key config/integration:** Must be 1..8 chars.
- **Risks/study notes:** Catches firmware-bound length constraints early.

### `machine-loadparm-s390-len-invalid.xml`
- **Purpose:** Invalid XML with 9-char loadparm (`loadparm1`).
- **Key config/integration:** Same disk boot path as valid cases.
- **Risks/study notes:** Confirms length check applied before normalization.

### `machine-loadparm-s390.s390x-9.1.0.args`
- **Purpose:** Single-disk loadparm on s390-9.1.
- **Key config/integration:** machine-level `loadparm=2`, disk bootindex only.
- **Risks/study notes:** Old/new backend encoding compatibility test.

### `machine-loadparm-s390.s390x-9.1.0.xml`
- **Purpose:** Canonical XML with disk loadparm 2.
- **Key config/integration:** `<boot order='1' loadparm='2'/>`.
- **Risks/study notes:** Semantic parity with latest path expected.

### `machine-loadparm-s390.s390x-latest.args`
- **Purpose:** Latest CLI using disk-device loadparm field.
- **Key config/integration:** `virtio-blk-ccw ... "loadparm":"2"`.
- **Risks/study notes:** Device-option availability conditional on QEMU version.

### `machine-loadparm-s390.s390x-latest.xml`
- **Purpose:** Canonical XML for latest single-disk loadparm.
- **Key config/integration:** Expanded defaults + disk boot loadparm.
- **Risks/study notes:** Round-trip should preserve numeric string.

### `machine-loadparm-s390.xml`
- **Purpose:** Source XML for valid loadparm baseline.
- **Key config/integration:** Disk boot order/loadparm with terse ccw address.
- **Risks/study notes:** Tests canonical ccw devno formatting.

### `machine-smm-off.x86_64-latest.args`
- **Purpose:** CLI with System Management Mode disabled.
- **Key config/integration:** `-machine q35,...,smm=off`.
- **Risks/study notes:** Impacts firmware/secure boot-related guest behavior.

### `machine-smm-off.x86_64-latest.xml`
- **Purpose:** Canonical XML for SMM off.
- **Key config/integration:** `<features><smm state='off'/>`.
- **Risks/study notes:** Must match machine type constraints.

### `machine-smm-off.xml`
- **Purpose:** Source XML SMM off.
- **Key config/integration:** Minimal q35 config with feature bit.
- **Risks/study notes:** Baseline for on/off feature mapping.

### `machine-smm-on.x86_64-latest.args`
- **Purpose:** CLI with explicit SMM enabled.
- **Key config/integration:** `-machine ... smm=on`.
- **Risks/study notes:** Explicit on must be retained despite default differences.

### `machine-smm-on.x86_64-latest.xml`
- **Purpose:** Canonical XML SMM on.
- **Key config/integration:** `<smm state='on'/>` plus q35 defaults.
- **Risks/study notes:** Useful for firmware/security regression detection.

### `machine-smm-on.xml`
- **Purpose:** Source XML SMM on.
- **Key config/integration:** Minimal q35 + feature.
- **Risks/study notes:** Paired with off to validate symmetry.

### `machine-vmport-opt.x86_64-latest.args`
- **Purpose:** CLI for VMware vmport explicitly disabled.
- **Key config/integration:** `-machine pc,...,vmport=off`.
- **Risks/study notes:** Relevant for guest OS detection/VMware tools behavior.

### `machine-vmport-opt.x86_64-latest.xml`
- **Purpose:** Canonical XML vmport off.
- **Key config/integration:** `<features><vmport state='off'/>`; normal pc controllers.
- **Risks/study notes:** Must coexist with implicit PS/2 inputs.

### `machine-vmport-opt.xml`
- **Purpose:** Source XML vmport-off test.
- **Key config/integration:** Minimal IDE + balloon.
- **Risks/study notes:** Validates feature survives formatting.

### `memfd-memory-default-hugepage.x86_64-latest.args`
- **Purpose:** CLI for memfd-backed default hugepage memory with NUMA.
- **Key config/integration:** `memory-backend-memfd`, `hugetlb=true`, `share=true`, prealloc thread-context.
- **Risks/study notes:** Host hugepage availability/pinning policies are external dependency.

### `memfd-memory-default-hugepage.x86_64-latest.xml`
- **Purpose:** Canonical XML for memfd hugepage default case.
- **Key config/integration:** `<memoryBacking><hugepages/><source type='memfd'/>...`.
- **Risks/study notes:** Verifies default hugepage size behavior (2M implicit).

### `memfd-memory-default-hugepage.xml`
- **Purpose:** Source XML for same memfd hugepage scenario.
- **Key config/integration:** Includes NUMA/topology config and immediate allocation.
- **Risks/study notes:** Ensures no semantic differences on round-trip.

### `memfd-memory-numa.x86_64-latest.args`
- **Purpose:** Complex memfd + NUMA + NVDIMM CLI.
- **Key config/integration:** memfd hugetlb 2M with prealloc threads; separate file-backed nvdimm backend.
- **Risks/study notes:** High complexity around alignment, maxmem slots, preallocation performance.

### `memfd-memory-numa.x86_64-latest.xml`
- **Purpose:** Canonical XML for memfd numa + nvdimm.
- **Key config/integration:** explicit `<page size='2048'/>`, `<allocation threads='8'/>`, extra `<memory model='nvdimm'>`.
- **Risks/study notes:** Good integration case for memory-backend object composition.

### `memfd-memory-numa.xml`
- **Purpose:** Source XML for same complex case.
- **Key config/integration:** Mirrors latest XML semantics.
- **Risks/study notes:** Confirms stable serialization of advanced memory backing.

### `memory-align-fail.x86_64-latest.err`
- **Purpose:** Negative test for NUMA memory alignment overflow.
- **Key config/integration:** Error indicates post-alignment size overflows.
- **Risks/study notes:** Protects against integer overflow/unsafe sizing.

### `memory-align-fail.x86_64-latest.xml`
- **Purpose:** Canonicalized invalid config used to trigger overflow.
- **Key config/integration:** Extremely large memory values near limits.
- **Risks/study notes:** Stress-test for unit conversion and alignment arithmetic.

### `memory-align-fail.xml`
- **Purpose:** Source invalid XML for memory alignment overflow.
- **Key config/integration:** Non-custom CPU section + massive maxMemory/currentMemory.
- **Risks/study notes:** Confirms validation independent of CPU mode normalization.

### `memory-hotplug-dimm-addr.x86_64-latest.args`
- **Purpose:** CLI with DIMM hotplug including explicit base address and hugepage-backed backend.
- **Key config/integration:** `pc-dimm` slot 0 `addr=4294967296`; second DIMM slot 2; NUMA node mapping.
- **Risks/study notes:** Address placement and backend policy mismatches can break boot.

### `memory-hotplug-dimm-addr.x86_64-latest.xml`
- **Purpose:** Canonical XML for DIMM-address case.
- **Key config/integration:** `<memory model='dimm'>` with `base='0x100000000'`, nodemask/pagesize source.
- **Risks/study notes:** Tests explicit base propagation and KiB size canonicalization.

### `memory-hotplug-dimm-addr.xml`
- **Purpose:** Source XML for DIMM-address scenario.
- **Key config/integration:** Similar to latest but less canonical CPU defaults.
- **Risks/study notes:** Ensures consistent pc-dimm addressing during parse/emit.

### `memory-hotplug-dimm.x86_64-latest.args`
- **Purpose:** CLI for two hotplugged pc-dimm devices (RAM + file/hugepage).
- **Key config/integration:** two memory backends (`ram`, `file`) bound to slots 0/1.
- **Risks/study notes:** Requires NUMA base memory node and maxmem slots.

### `memory-hotplug-dimm.x86_64-latest.xml`
- **Purpose:** Canonical XML for mixed-source DIMM hotplug.
- **Key config/integration:** idmap present; first DIMM plain, second with nodemask/pagesize source.
- **Risks/study notes:** Size adjustments (523264/524287) show alignment normalization.

### `memory-hotplug-dimm.xml`
- **Purpose:** Source XML for basic DIMM hotplug.
- **Key config/integration:** Two `<memory model='dimm'>` blocks, one with hugepage source.
- **Risks/study notes:** Baseline for backend type derivation from XML source attributes.

### `memory-hotplug-invalid-targetnode.x86_64-latest.err`
- **Purpose:** Negative validation for invalid guest NUMA target node.
- **Key config/integration:** Adding memory to node `1` while only node `0` exists.
- **Risks/study notes:** Prevents inconsistent guest topology.

### `memory-hotplug-invalid-targetnode.xml`
- **Purpose:** Invalid source XML triggering target-node error.
- **Key config/integration:** Single NUMA cell + DIMM target node 1.
- **Risks/study notes:** Ensures strict node bounds checks.

### `memory-hotplug-multiple.x86_64-latest.args`
- **Purpose:** Integration test for multiple hotplug types together.
- **Key config/integration:** pc-dimm + two virtio-mem + nvdimm + bridge topology + maxmem slots=2.
- **Risks/study notes:** Highest regression surface: ordering, address space, backend flags, prealloc.

### `memory-hotplug-multiple.x86_64-latest.xml`
- **Purpose:** Canonical XML for mixed memory-device stack.
- **Key config/integration:** `dimm`, `virtio-mem` (with/without source), `nvdimm`; pci bridge and explicit addresses.
- **Risks/study notes:** Key reference for cross-device address/layout logic.

### `memory-hotplug-multiple.xml`
- **Purpose:** Source XML for mixed memory devices.
- **Key config/integration:** Similar semantics; contains indentation irregularity near final nvdimm block.
- **Risks/study notes:** Useful parser robustness case (formatting noise).

### `memory-hotplug-nonuma.x86_64-latest.err`
- **Purpose:** Negative test requiring NUMA when maxMemory/slots imply hotplug.
- **Key config/integration:** Error: at least one NUMA node required.
- **Risks/study notes:** Enforces prerequisite topology model.

### `memory-hotplug-nonuma.xml`
- **Purpose:** Invalid source with hotplug enabled but no CPU NUMA cells.
- **Key config/integration:** maxMemory slots set; no `<cpu><numa>`.
- **Risks/study notes:** Prevents ambiguous memory placement.

### `memory-hotplug-numa-preferred.x86_64-latest.args`
- **Purpose:** Advanced NUMA-preferred hotplug on q35 with root-ports and host-model CPU.
- **Key config/integration:** memory-backend preferred on node 1; hotplug DIMM bound to node 0 hugepages1G.
- **Risks/study notes:** Complex interaction of guest NUMA, host policy, and PCIe topology.

### `memory-hotplug-numa-preferred.x86_64-latest.xml`
- **Purpose:** Canonical XML for preferred-NUMA hotplug case.
- **Key config/integration:** `<numatune><memory mode='preferred' nodeset='1'/>`; DIMM source nodemask 0 pagesize 1G.
- **Risks/study notes:** Verify translation from host-model CPU feature flood to concise XML.

### `memory-hotplug-numa-preferred.xml`
- **Purpose:** Source XML for same preferred NUMA scenario.
- **Key config/integration:** Already mostly canonical.
- **Risks/study notes:** Good reference for q35+pcie-root-port + hotplug memory interplay.

### `memory-hotplug-nvdimm-access.x86_64-latest.args`
- **Purpose:** CLI for NVDIMM hotplug with private access.
- **Key config/integration:** memory-backend-file `share:false`; nvdimm device.
- **Risks/study notes:** Access mode affects sharing/migration semantics.

### `memory-hotplug-nvdimm-access.x86_64-latest.xml`
- **Purpose:** Canonical XML mapping private access NVDIMM.
- **Key config/integration:** `<memory model='nvdimm' access='private'>`.
- **Risks/study notes:** Confirms access attribute propagates to backend share flag.

### `memory-hotplug-nvdimm-access.xml`
- **Purpose:** Source XML for NVDIMM private access case.
- **Key config/integration:** Includes idmap + NUMA + one nvdimm.
- **Risks/study notes:** Baseline for access-mode round-trip.

### `memory-hotplug-nvdimm-align.x86_64-latest.args`
- **Purpose:** CLI for NVDIMM with explicit alignment.
- **Key config/integration:** memory-backend-file `align=2097152`.
- **Risks/study notes:** Alignment mismatch can cause backend/open failures.

### `memory-hotplug-nvdimm-align.x86_64-latest.xml`
- **Purpose:** Canonical XML showing alignment at source level.
- **Key config/integration:** `<alignsize unit='KiB'>2048</alignsize>`.
- **Risks/study notes:** Unit conversion correctness is key.

### `memory-hotplug-nvdimm-align.xml`
- **Purpose:** Source XML for aligned NVDIMM.
- **Key config/integration:** Same semantics as latest.
- **Risks/study notes:** Ensures stable conversion between KiB and bytes.

### `memory-hotplug-nvdimm-label.x86_64-latest.args`
- **Purpose:** CLI for NVDIMM with label area.
- **Key config/integration:** nvdimm device `label-size=131072`.
- **Risks/study notes:** Label size must align with backend and architecture constraints.

### `memory-hotplug-nvdimm-label.x86_64-latest.xml`
- **Purpose:** Canonical XML for labeled NVDIMM.
- **Key config/integration:** `<label><size unit='KiB'>128</size></label>`.
- **Risks/study notes:** Rounding/alignment visible in size conversion.

### `memory-hotplug-nvdimm-label.xml`
- **Purpose:** Source XML for label-size behavior.
- **Key config/integration:** Same target + label metadata.
- **Risks/study notes:** Protects label serialization stability.

### `memory-hotplug-nvdimm-overlap.x86_64-latest.args`
- **Purpose:** Two NVDIMMs with explicit near-adjacent addresses.
- **Key config/integration:** slots 0/1, base addresses `0x100000000` and `0x11fe00000`, align+label.
- **Risks/study notes:** Primary risk is overlap detection logic and address math.

### `memory-hotplug-nvdimm-overlap.x86_64-latest.xml`
- **Purpose:** Canonical XML for non-overlapping dual NVDIMM mapping.
- **Key config/integration:** both shared access, identical size/label; explicit base per slot.
- **Risks/study notes:** Reference for boundary calculations.

### `memory-hotplug-nvdimm-overlap.xml`
- **Purpose:** Source XML for same dual-NVDIMM layout.
- **Key config/integration:** Mirrors canonical case.
- **Risks/study notes:** Used with separate negative overlap test coverage.

### `memory-hotplug-nvdimm-pmem.x86_64-latest.args`
- **Purpose:** CLI for NVDIMM persistent-memory mode.
- **Key config/integration:** memory-backend-file `pmem:true`.
- **Risks/study notes:** Requires fs/DAX support depending on host path.

### `memory-hotplug-nvdimm-pmem.x86_64-latest.xml`
- **Purpose:** Canonical XML for NVDIMM with `<pmem/>`.
- **Key config/integration:** `<source><pmem/></source>` and private access.
- **Risks/study notes:** pmem mode semantics differ from regular file-backed nvdimm.

### `memory-hotplug-nvdimm-pmem.xml`
- **Purpose:** Source XML for pmem case.
- **Key config/integration:** same single nvdimm hotplug.
- **Risks/study notes:** Ensures pmem flag is preserved.

### `memory-hotplug-nvdimm-ppc64.ppc64-latest.abi-update.args`
- **Purpose:** ABI-update CLI for pseries nvdimm, reflects adjusted size handling.
- **Key config/integration:** POWER9, nvdimm with uuid+label-size; backend size 537001984.
- **Risks/study notes:** ABI update may change visible memory totals/currentMemory reconciliation.

### `memory-hotplug-nvdimm-ppc64.ppc64-latest.abi-update.xml`
- **Purpose:** Canonical ABI-updated XML on ppc64.
- **Key config/integration:** memory/currentMemory differ; target nvdimm size `524416 KiB`; pseries panic model.
- **Risks/study notes:** Architecture-specific rounding is central.

### `memory-hotplug-nvdimm-ppc64.ppc64-latest.args`
- **Purpose:** Standard latest CLI for ppc64 nvdimm hotplug.
- **Key config/integration:** same backend/device as ABI-update without adjusted totals.
- **Risks/study notes:** Compare with abi-update pair to track compatibility transitions.

### `memory-hotplug-nvdimm-ppc64.ppc64-latest.xml`
- **Purpose:** Canonical XML for ppc64 nvdimm latest.
- **Key config/integration:** nvdimm target size `550000 KiB`, uuid set.
- **Risks/study notes:** Demonstrates architecture-specific alignment differences from x86.

### `memory-hotplug-nvdimm-ppc64.xml`
- **Purpose:** Source XML for ppc64 nvdimm.
- **Key config/integration:** similar to latest; custom cpu/topology.
- **Risks/study notes:** Baseline for pseries memory rounding and device defaults.

### `memory-hotplug-nvdimm-readonly.x86_64-latest.args`
- **Purpose:** CLI for readonly/unarmed nvdimm.
- **Key config/integration:** nvdimm device with `unarmed:true`.
- **Risks/study notes:** Read-only semantics may impact guest persistence expectations.

### `memory-hotplug-nvdimm-readonly.x86_64-latest.xml`
- **Purpose:** Canonical XML with readonly nvdimm target.
- **Key config/integration:** `<readonly/>` under `<target>`.
- **Risks/study notes:** Maps to QEMU `unarmed`; important semantic translation.

### `memory-hotplug-nvdimm-readonly.xml`
- **Purpose:** Source XML for readonly nvdimm.
- **Key config/integration:** one nvdimm, private access, readonly target.
- **Risks/study notes:** Good check for flag naming differences across layers.

### `memory-hotplug-nvdimm.x86_64-latest.args`
- **Purpose:** Basic x86 nvdimm hotplug CLI.
- **Key config/integration:** `-machine ... nvdimm=on`; file backend + nvdimm device.
- **Risks/study notes:** Requires NUMA baseline and maxmem sizing.

### `memory-hotplug-nvdimm.x86_64-latest.xml`
- **Purpose:** Canonical XML baseline nvdimm hotplug.
- **Key config/integration:** single `<memory model='nvdimm'>` slot 0.
- **Risks/study notes:** Foundation for access/align/label/pmem variants.

### `memory-hotplug-nvdimm.xml`
- **Purpose:** Source XML for basic nvdimm.
- **Key config/integration:** same logical config as latest.
- **Risks/study notes:** Baseline round-trip behavior.

### `memory-hotplug-ppc64-nonuma.ppc64-latest.abi-update.args`
- **Purpose:** ABI-update run for ppc64 DIMM hotplug without explicit NUMA in input.
- **Key config/integration:** Libvirt emits memory-backend per node with synthetic NUMA node0.
- **Risks/study notes:** ABI updates may auto-introduce NUMA metadata on pseries.

### `memory-hotplug-ppc64-nonuma.ppc64-latest.abi-update.xml`
- **Purpose:** Canonical ABI-updated XML showing inserted NUMA cell.
- **Key config/integration:** two DIMMs slot0/1; cpu `<numa>` cell added; memory/currentMemory slight delta.
- **Risks/study notes:** Migration compatibility sensitive to ABI-update deltas.

### `memory-hotplug-ppc64-nonuma.ppc64-latest.args`
- **Purpose:** Standard latest ppc64 non-NUMA DIMM hotplug CLI.
- **Key config/integration:** uses machine memory-backend `ppc_spapr.ram`; DIMMs without node attribute.
- **Risks/study notes:** Distinct from abi-update path in NUMA modeling.

### `memory-hotplug-ppc64-nonuma.ppc64-latest.xml`
- **Purpose:** Canonical XML for non-NUMA ppc64 hotplug.
- **Key config/integration:** no cpu numa; two dimms with rounded sizes (523264/524287).
- **Risks/study notes:** Size rounding on pseries is key study point.

### `memory-hotplug-ppc64-nonuma.xml`
- **Purpose:** Source XML for ppc64 non-NUMA case.
- **Key config/integration:** same structural intent as latest.
- **Risks/study notes:** Confirms parse stability with pseries default controllers.

### `memory-hotplug-virtio-mem-ccw-s390x.s390x-latest.args`
- **Purpose:** CLI for s390 virtio-mem over CCW devices.
- **Key config/integration:** two `virtio-mem-ccw` devices, one with `dynamic-memslots=true` and memaddr.
- **Risks/study notes:** s390-specific ccw devno assignment + virtio-mem semantics.

### `memory-hotplug-virtio-mem-ccw-s390x.s390x-latest.xml`
- **Purpose:** Canonical XML for s390 ccw virtio-mem.
- **Key config/integration:** `<memory model='virtio-mem'>` with CCW addresses and optional source hugepages.
- **Risks/study notes:** Critical for architecture-specific bus mapping correctness.

### `memory-hotplug-virtio-mem-ccw-s390x.xml`
- **Purpose:** Source XML for same ccw virtio-mem scenario.
- **Key config/integration:** lacks explicit ccw addresses in source for memory devices.
- **Risks/study notes:** Tests address auto-assignment.

### `memory-hotplug-virtio-mem-overlap-address.x86_64-latest.err`
- **Purpose:** Negative overlap test for virtio-mem address ranges.
- **Key config/integration:** overlap range in error includes existing device base.
- **Risks/study notes:** Ensures address-space conflict detection before launch.

### `memory-hotplug-virtio-mem-overlap-address.xml`
- **Purpose:** Invalid source XML with overlapping virtio-mem base windows.
- **Key config/integration:** first at `0x140000000`, second at `0x170000000` with larger size.
- **Risks/study notes:** Useful for validating interval arithmetic.

### `memory-hotplug-virtio-mem-pci-s390x.s390x-latest.args`
- **Purpose:** s390 virtio-mem over PCI (zPCI) rather than CCW.
- **Key config/integration:** bridge + `zpci` helper + `virtio-mem-pci` devices.
- **Risks/study notes:** zPCI uid/fid allocation correctness is migration-sensitive.

### `memory-hotplug-virtio-mem-pci-s390x.s390x-latest.xml`
- **Purpose:** Canonical XML including zPCI metadata.
- **Key config/integration:** pci bridge address contains `<zpci uid/fid>`; memory devices on PCI buses.
- **Risks/study notes:** Distinct from ccw path; verifies architecture extension tags.

### `memory-hotplug-virtio-mem-pci-s390x.xml`
- **Purpose:** Source XML for s390 PCI virtio-mem.
- **Key config/integration:** similar memory target/source fields, no explicit zPCI annotations.
- **Risks/study notes:** Expansion should synthesize zPCI ids.

### `memory-hotplug-virtio-mem.x86_64-latest.args`
- **Purpose:** x86 virtio-mem hotplug CLI with two devices.
- **Key config/integration:** one RAM-backed, one hugepage file-backed with `dynamic-memslots`.
- **Risks/study notes:** Requires bridge topology and careful memaddr planning.

### `memory-hotplug-virtio-mem.x86_64-latest.xml`
- **Purpose:** Canonical XML for x86 virtio-mem pair.
- **Key config/integration:** two `<memory model='virtio-mem'>`, second has source nodemask/pagesize and base address.
- **Risks/study notes:** Baseline for overlap-negative case.

### `memory-hotplug-virtio-mem.xml`
- **Purpose:** Source XML same scenario.
- **Key config/integration:** already explicit pci addresses and targets.
- **Risks/study notes:** Verifies faithful CLI translation.

### `memory-hotplug-virtio-pmem.x86_64-latest.args`
- **Purpose:** CLI for virtio-pmem device hotplug.
- **Key config/integration:** `virtio-pmem-pci` with `memaddr`; shared file backend.
- **Risks/study notes:** Requires path persistence and guest support for pmem namespace.

### `memory-hotplug-virtio-pmem.x86_64-latest.xml`
- **Purpose:** Canonical XML for virtio-pmem.
- **Key config/integration:** `<memory model='virtio-pmem' access='shared'>` with target address base.
- **Risks/study notes:** Distinct from nvdimm/virtio-mem in guest-visible behavior.

### `memory-hotplug-virtio-pmem.xml`
- **Purpose:** Source XML for virtio-pmem case.
- **Key config/integration:** same memory model + PCI address.
- **Risks/study notes:** Cross-check backend mapping correctness.

### `memory-hotplug.x86_64-latest.args`
- **Purpose:** Baseline memory-hotplug-enabled VM (no extra devices yet).
- **Key config/integration:** `-m ... slots=16,maxmem=...` with one NUMA node backend.
- **Risks/study notes:** Establishes prerequisites for adding memory devices later.

### `memory-hotplug.x86_64-latest.xml`
- **Purpose:** Canonical XML baseline for hotplug capability.
- **Key config/integration:** maxMemory slots + CPU NUMA cell present.
- **Risks/study notes:** Ensures no accidental implicit hotplug devices added.

### `memory-hotplug.xml`
- **Purpose:** Source XML baseline hotplug.
- **Key config/integration:** non-custom CPU section with same topology/numa intent.
- **Risks/study notes:** Used to test normalization to custom CPU model.

### `memorybacking-set.x86_64-latest.args`
- **Purpose:** CLI for explicit shared file-backed RAM with preallocation.
- **Key config/integration:** `memory-backend-file` with `share:true`, `prealloc:true`.
- **Risks/study notes:** Memory file path management and prealloc cost are operational dependencies.

### `memorybacking-set.x86_64-latest.xml`
- **Purpose:** Canonical XML for set memoryBacking profile.
- **Key config/integration:** `<source type='file'/>`, `<access mode='shared'/>`, `<allocation mode='immediate'/>`.
- **Risks/study notes:** Validates high-level memoryBacking mapping.

### `memorybacking-set.xml`
- **Purpose:** Source XML for explicit memoryBacking set.
- **Key config/integration:** Minimal device list.
- **Risks/study notes:** Tests default-device expansion does not alter memoryBacking semantics.

### `memorybacking-unset.x86_64-latest.args`
- **Purpose:** CLI for private anonymous/ondemand style memory backend.
- **Key config/integration:** file backend created internally with `share:false`, no prealloc.
- **Risks/study notes:** Internal backend strategy may differ across QEMU versions.

### `memorybacking-unset.x86_64-latest.xml`
- **Purpose:** Canonical XML for default/unset memoryBacking.
- **Key config/integration:** `<source type='anonymous'/>`, `<access mode='private'/>`, `<allocation mode='ondemand'/>`.
- **Risks/study notes:** Baseline to compare against explicit set case.

### `memorybacking-unset.xml`
- **Purpose:** Source XML for unset/default memory backing.
- **Key config/integration:** Same logical config; mixed quote styles.
- **Risks/study notes:** Parser normalization around quote style/formatting.

### `memtune-unlimited.x86_64-latest.args`
- **Purpose:** CLI expectation where memtune hard limit is effectively unlimited.
- **Key config/integration:** No extra QEMU args emitted for limits.
- **Risks/study notes:** Ensures huge sentinel limit doesn’t force invalid host cgroup setup in this path.

### `memtune-unlimited.x86_64-latest.xml`
- **Purpose:** Canonical XML after parsing unlimited memtune input.
- **Key config/integration:** memtune section omitted in canonical output here.
- **Risks/study notes:** Indicates non-effective limits can normalize away.

### `memtune-unlimited.xml`
- **Purpose:** Source XML with huge hard_limit sentinel.
- **Key config/integration:** `<hard_limit>9007199254740991 KiB</hard_limit>`.
- **Risks/study notes:** Boundary-value test for limit parsing.

### `memtune.x86_64-latest.args`
- **Purpose:** CLI for finite memtune values.
- **Key config/integration:** Like baseline CLI; mem limits not represented directly as QEMU flags.
- **Risks/study notes:** Limits likely handled by cgroups/QEMU process control outside arg list.

### `memtune.x86_64-latest.xml`
- **Purpose:** Canonical XML normalizing memtune units/values.
- **Key config/integration:** hard=512000 KiB; soft=0 KiB; swap_hard=1024000 KiB.
- **Risks/study notes:** Unit conversion from bytes/KB in source is key check.

### `memtune.xml`
- **Purpose:** Source XML for memtune unit normalization.
- **Key config/integration:** mixed units (`bytes`, `KB`, `MiB` memory).
- **Risks/study notes:** Validates parser’s unit canonicalization precision.

### `metadata-duplicate.x86_64-latest.args`
- **Purpose:** CLI baseline for metadata-duplicate parsing; metadata should not affect runtime args.
- **Key config/integration:** Standard machine/device args only.
- **Risks/study notes:** Confirms metadata is libvirt-only and non-QEMU-impacting.

### `metadata-duplicate.x86_64-latest.xml`
- **Purpose:** Canonical XML deduplicating metadata entries.
- **Key config/integration:** Final metadata retains one `app1:foo` and one `app2:bar`.
- **Risks/study notes:** Namespace/element dedup policy is subtle and compatibility-sensitive.

### `metadata-duplicate.xml`
- **Purpose:** Source XML intentionally containing repeated/duplicate metadata and bad indentation.
- **Key config/integration:** multiple repeated elements across namespaces.
- **Risks/study notes:** Parser robustness and metadata merge semantics test.

### `metadata.x86_64-latest.args`
- **Purpose:** CLI baseline for normal metadata case.
- **Key config/integration:** Same as comparable non-metadata VM.
- **Risks/study notes:** Confirms metadata does not leak into QEMU invocation.

### `metadata.x86_64-latest.xml`
- **Purpose:** Canonical XML preserving two metadata extension nodes.
- **Key config/integration:** `app1:foo` and `app2:bar` retained with attrs/text.
- **Risks/study notes:** Namespace retention correctness is key.

### `metadata.xml`
- **Purpose:** Source XML for metadata preservation test.
- **Key config/integration:** intentionally mis-indented metadata block.
- **Risks/study notes:** Tests formatting-insensitive XML content handling.

### `microvm-pci.x86_64-latest.err`
- **Purpose:** Negative test for unsupported PCI on `microvm`.
- **Key config/integration:** Error explicitly ties to machine type capability.
- **Risks/study notes:** Prevents invalid bus model config.

### `microvm-pci.xml`
- **Purpose:** Invalid source XML adding pci-root controller to microvm.
- **Key config/integration:** `<type ... machine='microvm'>` + pci controller.
- **Risks/study notes:** Simple capability mismatch test.

### `migrate-numa-unaligned.x86_64-latest.args`
- **Purpose:** Migration target CLI with complex unaligned NUMA memory sizes.
- **Key config/integration:** multiple `memory-backend-ram` objects, `-incoming fd:7`.
- **Risks/study notes:** Alignment/rounding must remain migration-compatible.

### `migrate-numa-unaligned.x86_64-latest.xml`
- **Purpose:** Canonical XML for NUMA migration case.
- **Key config/integration:** numatune with strict/preferred memnodes; large asymmetric numa cells.
- **Risks/study notes:** Sensitive to unit rounding and nodeset normalization (`0,2`).

### `migrate-numa-unaligned.xml`
- **Purpose:** Source XML with complex memnode expressions.
- **Key config/integration:** memnode nodeset uses exclusion syntax `0-2,^1`.
- **Risks/study notes:** Tests nodeset parser normalization.

### `migrate.x86_64-latest.args`
- **Purpose:** Basic migration receiver/sender arg generation fixture.
- **Key config/integration:** `-incoming tcp:10.0.0.1:5000`.
- **Risks/study notes:** No balloon in args despite XML config defaults; migration path focus.

### `migrate.x86_64-latest.xml`
- **Purpose:** Canonical XML for migrate case.
- **Key config/integration:** standard pc guest with balloon `none`.
- **Risks/study notes:** Confirms migration transport is runtime-only, not persisted in XML.

### `migrate.xml`
- **Purpose:** Source XML baseline for migration.
- **Key config/integration:** generic guest config without incoming URI.
- **Risks/study notes:** Separation of persistent domain config vs transient migration params.

### `misc-disable-s3.x86_64-latest.args`
- **Purpose:** CLI for disabling S3 suspend.
- **Key config/integration:** `-global PIIX4_PM.disable_s3=1`.
- **Risks/study notes:** ACPI power-state behavior changes for guest OS.

### `misc-disable-s3.x86_64-latest.xml`
- **Purpose:** Canonical XML for S3 disabled PM setting.
- **Key config/integration:** `<pm><suspend-to-mem enabled='no'/>`.
- **Risks/study notes:** Maps PM XML to chipset global property.

### `misc-disable-s3.xml`
- **Purpose:** Source XML with suspend-to-mem disabled.
- **Key config/integration:** PM block plus normal pc devices.
- **Risks/study notes:** Baseline for PM -> QEMU global translation.

### `misc-disable-suspends.x86_64-latest.args`
- **Purpose:** CLI disabling both S3 and S4.
- **Key config/integration:** `PIIX4_PM.disable_s3=1` and `disable_s4=1`.
- **Risks/study notes:** Combined PM settings should not conflict.

### `misc-disable-suspends.x86_64-latest.xml`
- **Purpose:** Canonical XML with both suspend modes disabled.
- **Key config/integration:** `<suspend-to-mem enabled='no'/>` + `<suspend-to-disk enabled='no'/>`.
- **Risks/study notes:** Confirms dual mapping to chipset globals.

### `misc-disable-suspends.xml`
- **Purpose:** Source XML for dual suspend-disable case.
- **Key config/integration:** PM block with both entries.
- **Risks/study notes:** Round-trip parity with latest expected.

### `misc-enable-s4.x86_64-latest.args`
- **Purpose:** CLI explicitly enabling S4 (or not disabling it).
- **Key config/integration:** `-global PIIX4_PM.disable_s4=0`.
- **Risks/study notes:** Important polarity check versus disable-suspends cases; verify paired XML fixture exists elsewhere in suite.

