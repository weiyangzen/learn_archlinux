# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/disk-usb-device.x86_64-latest.abi-update.QEMU_CAPS_DEVICE_USB_BOT-disabled.args

Source group: `group-029806-39ffdf73f952`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `disk-target-overflow.xml`
Purpose: negative test for oversized disk target name parsing.
Important symbols/config: `<target dev='hdaxxxxxxxxxx' bus='virtio'/>` (invalidly long/odd target), block qcow2 source.
Dependencies: libvirt disk target-name validation and bus/device-name mapping logic.
Integration role: guards parser/validator against overflow/incorrect target normalization before QEMU argv generation.
Risks: off-by-one/unchecked length could corrupt generated device IDs or bypass validation.
Study notes: trace where target dev length/format is validated for each bus type.

### `disk-transient.x86_64-latest.args`
Purpose: expected QEMU CLI for transient disks.
Important symbols/config: `-blockdev` chain, `-device ide-hd`, only transient IDE disk appears; virtio transient disk with `shareBacking='yes'` is omitted from runtime attach.
Dependencies: transient disk handling, blockdev graph, QEMU capability set.
Integration role: golden output for XML->argv conversion.
Risks: accidental persistence or wrong omission of transient devices.
Study notes: compare with paired XML to see which transient semantics materialize in launch args.

### `disk-transient.x86_64-latest.xml`
Purpose: normalized XML after processing transient disk config.
Important symbols/config: one `<transient shareBacking='yes'/>` virtio disk and one `<transient/>` IDE disk; explicit addresses/controllers.
Dependencies: XML normalization and address allocator.
Integration role: expected post-parse canonical form.
Risks: semantic drift in transient/shareBacking across bus types.
Study notes: verify runtime behavior matches normalization (what is launched vs retained for metadata).

### `disk-transient.xml`
Purpose: input XML for transient disk scenario.
Important symbols/config: minimal transient elements before canonicalization.
Dependencies: parser defaults (controller insertion, addresses, cpu model defaults).
Integration role: source fixture feeding canonical XML + args tests.
Risks: defaults may change with machine/capabilities and break stable expectations.
Study notes: diff against `*-latest.xml` to understand implicit defaults insertion.

### `disk-usb-device-model.x86_64-latest.args`
Purpose: expected CLI for explicit USB disk model selection.
Important symbols/config: mix of `usb-storage` and `usb-bot` + `scsi-hd/scsi-cd`, hub creation, readonly mapping.
Dependencies: QEMU USB BOT support, libvirt model-to-device translation.
Integration role: validates model-specific wiring in argv.
Risks: wrong transport stack (direct usb-storage vs usb-bot+scsi child) can break guest visibility.
Study notes: inspect how model influences generated `-device` tree.

### `disk-usb-device-model.x86_64-latest.xml`
Purpose: canonical XML preserving explicit USB disk models.
Important symbols/config: `model='usb-storage'` vs `model='usb-bot'`, device type disk/cdrom, readonly flags.
Dependencies: disk model schema support.
Integration role: reference normalized domain for model-specific USB disks.
Risks: model downgrade/upgrade during normalization could hide incompatibilities.
Study notes: map each disk to corresponding args lines.

### `disk-usb-device-model.xml`
Purpose: input fixture for USB model behavior.
Important symbols/config: model attributes set without explicit driver detail.
Dependencies: default driver/type inference.
Integration role: baseline user-facing config before expansion.
Risks: ambiguous defaults if model + device type interactions change.
Study notes: compare with normalized XML for inferred driver/type.

### `disk-usb-device.x86_64-latest.QEMU_CAPS_DEVICE_USB_BOT-disabled.args`
Purpose: expected CLI when USB_BOT capability is unavailable.
Important symbols/config: all disks forced to `usb-storage`, multiple hubs/ports, alias/serial/removable permutations.
Dependencies: capability gating (`QEMU_CAPS_DEVICE_USB_BOT` disabled).
Integration role: fallback path validation under reduced capabilities.
Risks: fallback regressions may emit unsupported usb-bot or lose metadata.
Study notes: validate each alias/serial/removable survives fallback.

### `disk-usb-device.x86_64-latest.QEMU_CAPS_DEVICE_USB_BOT-disabled.xml`
Purpose: canonical XML under BOT-disabled capability profile.
Important symbols/config: all `model='usb-storage'`, alias/serial/removable retained.
Dependencies: capability-aware canonicalization.
Integration role: expected normalized form paired with fallback args.
Risks: canonical XML may hide capability-specific runtime limitations if not clearly separated.
Study notes: compare with BOT-enabled variants for model switching.

### `disk-usb-device.x86_64-latest.abi-update.QEMU_CAPS_DEVICE_USB_BOT-disabled.args`
Purpose: ABI-update CLI snapshot for BOT-disabled case.
Important symbols/config: same fallback usb-storage graph; stable port/id layout.
Dependencies: ABI compatibility test harness expectations.
Integration role: ensures no ABI drift in generated device layout.
Risks: unintended ID/port renumbering breaks migration/ABI assumptions.
Study notes: diff with non-abi-update args to detect intentional vs accidental changes.

### `disk-usb-device.x86_64-latest.abi-update.QEMU_CAPS_DEVICE_USB_BOT-disabled.xml`
Purpose: ABI-update canonical XML with explicit USB addresses/hubs.
Important symbols/config: `<address type='usb' ...>` on each disk + explicit `<hub>` nodes.
Dependencies: ABI update mode materializing topology.
Integration role: documents stable bus topology contract.
Risks: missing/renumbered addresses can break device identity continuity.
Study notes: inspect how hub nodes map to `usb-hub` args.

### `disk-usb-device.x86_64-latest.abi-update.args`
Purpose: ABI-update CLI when BOT is available.
Important symbols/config: mixed `usb-storage` and `usb-bot` according to disk type/metadata; explicit hub topology.
Dependencies: BOT capability + ABI update logic.
Integration role: stable reference for upgrade-safe device graph.
Risks: model flip between releases can alter guest device naming.
Study notes: correlate each cdrom entry to usb-bot+scsi-cd emission.

### `disk-usb-device.x86_64-latest.abi-update.xml`
Purpose: ABI-update canonical XML with explicit usb addresses and mixed models.
Important symbols/config: usb-bot for selected cdroms; usb-storage for others; hubs explicit.
Dependencies: capability-driven model selection + ABI freezing.
Integration role: expected XML contract for migration-safe layouts.
Risks: inconsistent model selection rules across similar disks.
Study notes: identify deterministic rule for usb-bot assignment in this fixture.

### `disk-usb-device.x86_64-latest.args`
Purpose: default latest CLI for USB disk matrix.
Important symbols/config: all usb-storage here; two hubs; rich alias/serial/removable set.
Dependencies: active capability profile in this fixture.
Integration role: baseline golden args.
Risks: large matrix makes regressions easy to miss.
Study notes: spot-check representative permutations (readonly+serial, removable+alias).

### `disk-usb-device.x86_64-latest.xml`
Purpose: canonical XML for baseline USB disk matrix.
Important symbols/config: model usb-storage for all; aliases/serial/removable retained.
Dependencies: normalization pipeline.
Integration role: baseline normalized domain.
Risks: metadata loss during roundtrip.
Study notes: verify one-to-one metadata preservation from input.

### `disk-usb-device.xml`
Purpose: raw input USB disk matrix (without explicit model attrs).
Important symbols/config: many usb disks/cdroms with serial/alias/removable.
Dependencies: model inference based on capability and disk type.
Integration role: source fixture for multiple capability outputs.
Risks: inference rules are subtle and capability-dependent.
Study notes: compare against enabled/disabled/BOT outputs to infer policy.

### `disk-usb-pci.x86_64-latest.err`
Purpose: expected error message fixture.
Important symbols/config: `unexpected address type for usb disk`.
Dependencies: address-type validator for usb bus disks.
Integration role: negative-path assertion for invalid address kind.
Risks: message churn can break tests; validator gaps could permit invalid config.
Study notes: confirm exact check location for usb disk address constraints.

### `disk-usb-pci.xml`
Purpose: invalid config input using PCI address on USB disk.
Important symbols/config: usb disk with `<address type='pci'...>`.
Dependencies: XML validation against bus-specific address schemas.
Integration role: triggers the paired error fixture.
Risks: if parser tolerates it, downstream QEMU config may be inconsistent.
Study notes: review bus/address compatibility matrix.

### `disk-vhostuser-numa.x86_64-latest.args`
Purpose: CLI for vhost-user-blk with NUMA/shared memory backend.
Important symbols/config: `memory-backend-file share=true`, `-numa ... memdev`, two `vhost-user-blk-pci` devices, reconnect and advanced virtio flags.
Dependencies: vhost-user, shared memory requirements, NUMA binding.
Integration role: validates memory and vhost-user integration.
Risks: missing shared memory or wrong NUMA backend breaks vhost-user.
Study notes: trace how disk driver flags (`iommu/ats/packed/page-per-vq`) map to device options.

### `disk-vhostuser-numa.x86_64-latest.xml`
Purpose: canonical XML for vhost-user disks with NUMA config.
Important symbols/config: `<disk type='vhostuser'>`, reconnect timeout, driver feature flags, cpu numa cell `memAccess='shared'`.
Dependencies: vhostuser disk schema + CPU NUMA schema.
Integration role: normalized representation for complex host-memory coupling.
Risks: mismatched memory size between global and NUMA cell can confuse expectations.
Study notes: inspect why memory KiB in header differs from NUMA cell memory.

### `disk-vhostuser-numa.xml`
Purpose: input fixture for vhost-user + NUMA.
Important symbols/config: two vhostuser disks, second with advanced flags and reconnect, shared NUMA cell.
Dependencies: parser defaults and canonicalizer.
Integration role: source for latest normalization and args.
Risks: omission of explicit addresses relies on deterministic allocator.
Study notes: compare with latest XML for inserted controllers/addresses.

### `disk-vhostuser.x86_64-latest.args`
Purpose: CLI for vhost-user disks without explicit NUMA topology.
Important symbols/config: `memory-backend-memfd share=true`, two vhost-user disks, reconnect, virtio flags.
Dependencies: memfd shared backing requirement for vhost-user.
Integration role: verifies default shared memory path for vhost-user.
Risks: if shared memory backing not enforced, runtime failures likely.
Study notes: compare memfd-based path with file-backed NUMA variant.

### `disk-vhostuser.x86_64-latest.xml`
Purpose: canonical XML for basic vhost-user setup.
Important symbols/config: `<memoryBacking><source type='memfd'/><access mode='shared'/>`, disk flags `iommu/ats/packed`.
Dependencies: memory backing policy for vhost-user.
Integration role: expected normalized config.
Risks: accidental loss of shared memory backing flag.
Study notes: track differences vs `disk-vhostuser.xml` input.

### `disk-vhostuser.xml`
Purpose: input vhost-user fixture.
Important symbols/config: two vhostuser disks and memfd shared backing.
Dependencies: device->QEMU translation.
Integration role: baseline fixture.
Risks: reconnect semantics may be ignored if parser changes.
Study notes: verify explicit reconnect node is preserved.

### `disk-vhostvdpa.x86_64-latest.args`
Purpose: CLI for vhost-vdpa backed virtio-blk.
Important symbols/config: `-add-fd` + `virtio-blk-vhost-vdpa` blockdev, shared file-backed RAM.
Dependencies: vhost-vdpa support and FD passing machinery.
Integration role: tests uncommon vhostvdpa source translation.
Risks: FD-set numbering and opaque naming fragility.
Study notes: follow `source dev='/dev/vhost-vdpa-0'` to `-add-fd`/`path=/dev/fdset/0` transform.

### `disk-vhostvdpa.x86_64-latest.xml`
Purpose: canonical XML for vhostvdpa disk.
Important symbols/config: `<disk type='vhostvdpa'>`, cache none, virtio target.
Dependencies: vhostvdpa schema and shared memory backing semantics.
Integration role: normalized contract for vhostvdpa mapping.
Risks: backing/access defaults may change behavior.
Study notes: compare with non-latest input for auto-added runtime details.

### `disk-vhostvdpa.xml`
Purpose: input vhostvdpa fixture.
Important symbols/config: minimal vhostvdpa disk + shared memory backing.
Dependencies: parser and canonicalizer.
Integration role: source for latest output generation.
Risks: sparse config may conceal required backend constraints.
Study notes: check what defaults are injected in latest XML/args.

### `disk-virtio-ccw-many.s390x-latest.args`
Purpose: CLI for multiple s390 virtio-ccw disks with explicit/implicit devno mapping.
Important symbols/config: `virtio-blk-ccw devno=...`, varied CSSID/SSID/devno patterns, balloon ccw devno.
Dependencies: s390 ccw addressing logic and allocator.
Integration role: validates deterministic CCW address assignment across multiple disks.
Risks: address collisions/renumbering can break guest boot expectations.
Study notes: map each XML `<address type='ccw'>` to emitted `devno`.

### `disk-virtio-ccw-many.s390x-latest.xml`
Purpose: canonical XML for multi-disk ccw addressing.
Important symbols/config: normalized hex cssid/ssid/devno values for each disk.
Dependencies: address normalization and fill-in of missing ccw address.
Integration role: expected stable canonical addressing on s390x.
Risks: mixed decimal/hex inputs can normalize unexpectedly.
Study notes: inspect ordering rule for auto-assigned disk devnos.

### `disk-virtio-ccw-many.xml`
Purpose: input fixture with mixed explicit/partial ccw addresses.
Important symbols/config: full address, partial `<address type='ccw'/>`, and omitted address cases.
Dependencies: ccw defaulting/normalization.
Integration role: stress test of address parser and allocator.
Risks: partial address acceptance may hide invalid user input.
Study notes: review how empty ccw node is interpreted.

### `disk-virtio-ccw.s390x-latest.args`
Purpose: CLI for two s390 virtio-ccw disks with specific devnos.
Important symbols/config: two `virtio-blk-ccw` devices with `fe.0.0000` and `0.0.0007`.
Dependencies: ccw address conversion and assignment.
Integration role: simpler ccw golden case.
Risks: bootindex/device ordering mismatch if devno sorting changes.
Study notes: check relation between disk order and assigned IDs (`virtio-disk0/1`).

### `disk-virtio-ccw.s390x-latest.xml`
Purpose: canonical XML for dual ccw disks.
Important symbols/config: fully normalized ccw addresses, panic model s390 auto-add.
Dependencies: s390 machine defaults.
Integration role: expected normalized domain for latest capabilities.
Risks: auto-added panic/controller elements may vary by machine version.
Study notes: compare with input to identify machine-default insertions.

### `disk-virtio-ccw.xml`
Purpose: input dual-disk s390 ccw fixture.
Important symbols/config: one implicit, one explicit ccw address.
Dependencies: default address assignment.
Integration role: baseline for ccw inference behavior.
Risks: implicit address may not be stable across allocator changes.
Study notes: pin allocator logic used when one disk already has explicit devno.

### `disk-virtio-queues.x86_64-latest.args`
Purpose: CLI for virtio-blk queue tuning options.
Important symbols/config: `num-queues` and `queue-size` on different disks.
Dependencies: virtio-blk multi-queue support.
Integration role: verifies driver XML attributes map to device options.
Risks: invalid queue values or missing capability checks may pass silently.
Study notes: inspect validation bounds for queue-size/queues.

### `disk-virtio-queues.x86_64-latest.xml`
Purpose: canonical XML preserving queue tuning.
Important symbols/config: `<driver ... queues='4' queue_size='256'/>`.
Dependencies: schema for disk driver queue fields.
Integration role: canonical form for queue tuning tests.
Risks: attribute name translation mismatch (`queue_size` vs CLI `queue-size`).
Study notes: verify name mapping layer consistency.

### `disk-virtio-queues.xml`
Purpose: input fixture (already near canonical).
Important symbols/config: same queue fields and explicit PCI addresses.
Dependencies: parser roundtrip stability.
Integration role: regression guard for idempotent normalization.
Risks: unexpected canonical changes could indicate parser drift.
Study notes: compare byte-level with latest XML for no-op normalization.

### `disk-virtio-s390-zpci.s390x-latest.args`
Purpose: CLI for s390 virtio-pci disk with zPCI metadata.
Important symbols/config: separate `-device zpci uid/fid target=virtio-disk0` plus `virtio-blk-pci`.
Dependencies: zPCI support on s390 virtio-pci path.
Integration role: validates translation of `<zpci>` XML into dedicated QEMU device.
Risks: wrong target linkage between zpci and virtio device.
Study notes: trace how uid/fid hex in XML maps to decimal in args.

### `disk-virtio-s390-zpci.s390x-latest.xml`
Purpose: canonical XML for s390 zPCI addressing.
Important symbols/config: `<address type='pci'...><zpci uid='...' fid='...'/></address>`.
Dependencies: s390-specific PCI addressing extensions.
Integration role: reference for zPCI metadata persistence.
Risks: if zPCI attrs lost, migration or guest enumeration may break.
Study notes: inspect s390 machine support gates for virtio-pci+zPCI.

### `disk-virtio-s390-zpci.xml`
Purpose: input fixture for zPCI case.
Important symbols/config: explicit pci slot + nested zpci.
Dependencies: parser support for nested address data.
Integration role: source for latest expansion.
Risks: parser may accept but ignore nested zpci without tests like this.
Study notes: ensure roundtrip keeps exact uid/fid widths.

### `disk-virtio-scsi-reservations.x86_64-latest.args`
Purpose: CLI for SCSI persistent reservation handling.
Important symbols/config: `pr-manager-helper` objects, blockdev `pr-manager=...`, `migrate-pr=true`, virtio-scsi `num_queues=8`.
Dependencies: QEMU PR helper support; virtio-scsi queue scaling.
Integration role: validates reservation policy mapping from XML source blocks.
Risks: misbinding PR manager can cause fencing/data-corruption issues.
Study notes: distinguish managed (`yes`) vs unmanaged+migration reservation behavior.

### `disk-virtio-scsi-reservations.x86_64-latest.xml`
Purpose: canonical XML for reservations on SCSI LUNs.
Important symbols/config: `<reservations managed='yes'/>` and managed='no' migration='yes' with unix source.
Dependencies: disk source reservation schema.
Integration role: captures storage HA semantics in domain definition.
Risks: migration flag mishandling could break live migration safety.
Study notes: map each reservation mode to generated PR helper object strategy.

### `disk-virtio-scsi-reservations.xml`
Purpose: input fixture for same reservation scenario.
Important symbols/config: already detailed reservation XML.
Dependencies: parser preservation.
Integration role: mostly idempotence + argv mapping guard.
Risks: subtle defaults in controller queues may shift.
Study notes: verify controller driver `queues='8'` aligns with vcpu count in fixture.

### `disk-virtio.x86_64-latest.args`
Purpose: baseline mixed IDE + virtio block disk CLI.
Important symbols/config: IDE boot/root disks + two virtio-blk disks, host_device and file backends.
Dependencies: bus-specific device generation.
Integration role: foundational disk mapping regression test.
Risks: bus assignment errors can alter guest device names/boot order.
Study notes: use as baseline when debugging disk regressions elsewhere.

### `disk-virtio.x86_64-latest.xml`
Purpose: canonical XML for mixed IDE/virtio setup.
Important symbols/config: explicit addresses for virtio disks and IDE drive addresses.
Dependencies: address allocator and controller defaults.
Integration role: normalized companion to baseline args.
Risks: controller model changes may invalidate expected addresses.
Study notes: compare with input where virtio addresses were implicit.

### `disk-virtio.xml`
Purpose: input baseline mixed-disk fixture.
Important symbols/config: two IDE + two virtio disks; minimal controllers.
Dependencies: defaults insertion.
Integration role: source baseline for normalization.
Risks: defaults/capability drift affects many downstream tests.
Study notes: track this fixture when broad qemuxml changes happen.

### `downscript.x86_64-latest.args`
Purpose: CLI fixture proving network interface script/downscript behavior with extra devices.
Important symbols/config: tap netdev + virtio-net, 9p fsdevs, virtio-serial, disk; downscript not explicitly in CLI (managed externally by libvirt networking).
Dependencies: libvirt network script handling around tap setup.
Integration role: regression for preserving interface script metadata while generating standard netdev/device args.
Risks: script/downscript may be dropped or mishandled during XML transformations.
Study notes: pair with XML to understand which network script settings affect QEMU CLI vs host-side orchestration.

### `downscript.x86_64-latest.xml`
Purpose: canonical XML including interface script and downscript.
Important symbols/config: `<script path='...'>`, `<downscript path='...'>`, virtio net model/address.
Dependencies: interface schema + host networking helpers.
Integration role: persistent config representation for host hook scripts.
Risks: security and portability concerns with arbitrary script paths.
Study notes: identify where libvirt validates or sanitizes script paths.

### `downscript.xml`
Purpose: input fixture for same network script scenario.
Important symbols/config: already explicit script/downscript + auxiliary devices.
Dependencies: parser roundtrip.
Integration role: idempotence and mapping check.
Risks: script fields often restricted by deployment policy; tests may not cover policy layer.
Study notes: ensure changes in net backend code don’t strip these elements.

### `encrypted-disk-usage.x86_64-latest.args`
Purpose: CLI for encrypted qcow2 disk using secret by usage lookup.
Important symbols/config: master secret object, derived encryption secret object, blockdev `encrypt:{format:luks,key-secret:...}`.
Dependencies: secret management and qemu block crypto support.
Integration role: validates secret usage-based resolution path.
Risks: secret leakage/log exposure; wrong key binding causes boot failure.
Study notes: contrast with UUID-based encrypted fixture.

### `encrypted-disk-usage.x86_64-latest.xml`
Purpose: canonical XML with `<encryption ...><secret usage='...'>`.
Important symbols/config: `engine='qemu'`, secret type passphrase by usage string.
Dependencies: libvirt secret lookup by usage.
Integration role: persistent declarative crypto configuration.
Risks: usage string collisions in secret store.
Study notes: inspect secret resolution priority (uuid vs usage).

### `encrypted-disk-usage.xml`
Purpose: input fixture for usage-based encrypted disk.
Important symbols/config: same encryption subtree.
Dependencies: parser.
Integration role: baseline for roundtrip and argv generation.
Risks: changing default encryption engine semantics.
Study notes: verify no normalization drift from input.

### `encrypted-disk.x86_64-latest.args`
Purpose: CLI for encrypted disk using secret UUID path.
Important symbols/config: same block crypto chain; secret object generated from resolved UUID secret.
Dependencies: libvirt secret storage.
Integration role: tests UUID-based secret resolution.
Risks: unavailable UUID should fail clearly; stale secret rotation concerns.
Study notes: compare runtime args parity with usage-based variant.

### `encrypted-disk.x86_64-latest.xml`
Purpose: canonical XML for UUID-based encrypted disk.
Important symbols/config: `<secret uuid='...'>`.
Dependencies: secret UUID schema and lookup.
Integration role: explicit secret identity configuration.
Risks: UUID portability across hosts.
Study notes: evaluate migration implications when secret UUID absent remotely.

### `encrypted-disk.xml`
Purpose: input encrypted disk fixture with generic `<encryption format='luks'>`.
Important symbols/config: no explicit engine in input.
Dependencies: default engine insertion.
Integration role: source for canonicalized engine attribute.
Risks: default engine changes could alter compatibility.
Study notes: watch for engine default transitions in libvirt versions.

### `eoi-disabled.x86_64-latest.args`
Purpose: CLI test for APIC PV-EOI disabled.
Important symbols/config: `-cpu qemu64,kvm-pv-eoi=off`.
Dependencies: CPU feature toggles from `<apic eoi='off'/>`.
Integration role: verifies feature propagation to CPU flags.
Risks: flag inversion bugs (`on` vs `off`) affect interrupt performance/behavior.
Study notes: compare with enabled counterpart.

### `eoi-disabled.x86_64-latest.xml`
Purpose: canonical XML with APIC EOI off.
Important symbols/config: `<features><apic eoi='off'/>`.
Dependencies: feature mapping layer.
Integration role: normalized feature source for CPU CLI emission.
Risks: defaults may mask explicit off if normalization collapses.
Study notes: ensure explicit off remains explicit across roundtrip.

### `eoi-disabled.xml`
Purpose: input for EOI-off scenario.
Important symbols/config: feature set without explicit cpu model.
Dependencies: default cpu model insertion.
Integration role: source fixture.
Risks: feature validity depends on accel/machine.
Study notes: track CPU model auto-insert behavior in latest XML.

### `eoi-enabled.x86_64-latest.args`
Purpose: CLI test for APIC PV-EOI enabled.
Important symbols/config: `kvm-pv-eoi=on`.
Dependencies: same as disabled variant.
Integration role: positive counterpart ensuring explicit enable path.
Risks: host accel differences may ignore flag silently.
Study notes: keep paired assertions with disabled test.

### `eoi-enabled.x86_64-latest.xml`
Purpose: canonical XML with EOI on.
Important symbols/config: `<apic eoi='on'/>`.
Dependencies: feature serializer.
Integration role: expected canonical feature expression.
Risks: if default equals on, explicitness may be dropped unexpectedly.
Study notes: verify preserved explicit attribute.

### `eoi-enabled.xml`
Purpose: input EOI-on fixture.
Important symbols/config: basic features and devices.
Dependencies: parser/default injection.
Integration role: baseline source.
Risks: same as disabled input.
Study notes: compare canonical diff vs input.

### `event_idx.x86_64-latest.args`
Purpose: CLI for virtio event_idx tuning on disk/net.
Important symbols/config: `virtio-blk-pci event_idx=true`, `virtio-net-pci event_idx=false`.
Dependencies: virtio driver option mapping for block and net.
Integration role: regression for per-device event_idx translation.
Risks: wrongly applying default to all virtio devices.
Study notes: inspect independent handling in disk vs interface driver blocks.

### `event_idx.x86_64-latest.xml`
Purpose: canonical XML with disk/interface event_idx settings.
Important symbols/config: disk driver `event_idx='on'`, interface driver `event_idx='off'`.
Dependencies: XML->QEMU bool conversion.
Integration role: expected normalized config with mixed values.
Risks: tri-state handling (`on/off/default`) bugs.
Study notes: verify “off” remains explicit in args generation.

### `event_idx.xml`
Purpose: input fixture for event_idx.
Important symbols/config: same explicit on/off settings.
Dependencies: roundtrip persistence.
Integration role: source fixture.
Risks: controller defaulting changes may alter unrelated XML shape.
Study notes: focus on event_idx fields amid noisy defaults.

### `fd-memory-no-numa-topology.x86_64-latest.args`
Purpose: CLI for file-backed shared preallocated RAM without NUMA cells.
Important symbols/config: `memory-backend-file ... share=true prealloc=true`, machine `memory-backend=pc.ram`.
Dependencies: memory backing translation.
Integration role: validates memory backend creation absent CPU NUMA definition.
Risks: accidental NUMA requirement could reject valid configs.
Study notes: compare with NUMA-topology variants.

### `fd-memory-no-numa-topology.x86_64-latest.xml`
Purpose: canonical XML for shared file-backed memory + CPU topology only.
Important symbols/config: `<memoryBacking><source type='file'/><access mode='shared'/><allocation mode='immediate'/>`.
Dependencies: memory backing schema.
Integration role: normalization target.
Risks: topology/memory alignment assumptions with high vCPU counts.
Study notes: inspect why no `<cpu><numa>` is acceptable here.

### `fd-memory-no-numa-topology.xml`
Purpose: input identical to latest canonical form.
Important symbols/config: explicit topology and shared file backing.
Dependencies: idempotent normalization.
Integration role: stability fixture.
Risks: none beyond default injection drift.
Study notes: good control case for memory changes.

### `fd-memory-numa-topology.x86_64-latest.args`
Purpose: CLI with per-node file-backed memory and explicit NUMA node.
Important symbols/config: `ram-node0` + `-numa node ... memdev=ram-node0`.
Dependencies: CPU NUMA cell translation.
Integration role: validates memdev-based NUMA generation.
Risks: cpuset mismatch between vcpu topology and numa cpus list.
Study notes: compare to no-numa case for backend differences.

### `fd-memory-numa-topology.x86_64-latest.xml`
Purpose: canonical XML adding `<cpu><numa><cell .../>`.
Important symbols/config: cell cpus `0-7`, memory `14680064`.
Dependencies: NUMA schema + memory backing semantics.
Integration role: expected normalized NUMA+backing config.
Risks: inconsistent memory totals across cells.
Study notes: check memory accounting between `<memory>` and cell memory.

### `fd-memory-numa-topology.xml`
Purpose: input fixture for single NUMA node.
Important symbols/config: shared file backing + one NUMA cell.
Dependencies: parser.
Integration role: baseline.
Risks: low.
Study notes: idempotence check.

### `fd-memory-numa-topology2.x86_64-latest.args`
Purpose: CLI for two NUMA nodes with mixed shared/private memAccess.
Important symbols/config: two memory-backend-file objects with different `share` values; split cpu ranges.
Dependencies: per-cell memAccess->backend share mapping.
Integration role: validates mixed memory access semantics.
Risks: wrong mapping (`private` vs `shared`) can change migration/interop behavior.
Study notes: verify cpus list compression (`0-7,16-19`) handling.

### `fd-memory-numa-topology2.x86_64-latest.xml`
Purpose: canonical XML for two-cell mixed memAccess.
Important symbols/config: cell0 default/private, cell1 `memAccess='shared'`.
Dependencies: NUMA serializer.
Integration role: expected declarative view of mixed backend share.
Risks: ambiguous default memAccess for cell0.
Study notes: inspect defaults when memAccess omitted.

### `fd-memory-numa-topology2.xml`
Purpose: input fixture for mixed two-cell NUMA.
Important symbols/config: same as latest.
Dependencies: roundtrip.
Integration role: baseline.
Risks: none major.
Study notes: good comparison with topology3 complexity.

### `fd-memory-numa-topology3.x86_64-latest.args`
Purpose: CLI for three NUMA cells with mixed shared/private backends and sparse CPU assignment.
Important symbols/config: three memdevs, complex `cpus=` ranges per node.
Dependencies: advanced NUMA CPU set parser and backend mapping.
Integration role: stress test for multi-node memory backend generation.
Risks: overlap/gap in CPU mappings; wrong share flags.
Study notes: validate non-contiguous CPU ranges serialization.

### `fd-memory-numa-topology3.x86_64-latest.xml`
Purpose: canonical XML for complex 3-cell NUMA.
Important symbols/config: cell0 default, cell1 shared, cell2 private memAccess.
Dependencies: canonical memAccess inference.
Integration role: normalized reference for complex NUMA scenarios.
Risks: implicit/default memAccess may be misunderstood in tooling.
Study notes: check if cell0 default corresponds to domain-level access mode.

### `fd-memory-numa-topology3.xml`
Purpose: input fixture identical to canonical.
Important symbols/config: complex cells and topology.
Dependencies: parser stability.
Integration role: regression baseline.
Risks: low.
Study notes: use for parser regression bisecting.

### `fd-memory-numa-topology4-old-machine.x86_64-10.2.0.args`
Purpose: old-machine-version CLI for preallocated NUMA memory without explicit memdev objects.
Important symbols/config: `-mem-prealloc` + `-numa ... mem=1024`.
Dependencies: machine-version-specific memory CLI style.
Integration role: compatibility fixture across QEMU versions.
Risks: accidental modernization of old-machine syntax breaks back-compat tests.
Study notes: compare with latest-machine variant using memdev objects.

### `fd-memory-numa-topology4-old-machine.x86_64-10.2.0.xml`
Purpose: canonical XML tied to old machine model.
Important symbols/config: machine `pc-i440fx-5.0`, NUMA cell with `discard='yes'`.
Dependencies: firmware/machine capability matrix for discard handling.
Integration role: expected XML for old-version behavior.
Risks: version-gated defaults may drift with test harness capabilities.
Study notes: inspect why total memory exceeds NUMA cell memory (overhead/default regions).

### `fd-memory-numa-topology4-old-machine.xml`
Purpose: input for old-machine compatibility case.
Important symbols/config: same as latest canonical.
Dependencies: stable old-machine normalization.
Integration role: baseline.
Risks: low.
Study notes: ensure version pinning remains explicit in tests.

### `fd-memory-numa-topology4.x86_64-latest.args`
Purpose: latest-machine CLI for same topology using memdev object.
Important symbols/config: `memory-backend-ram id=ram-node0 prealloc=true` + `-numa ... memdev=ram-node0`.
Dependencies: modern memdev NUMA mode.
Integration role: ensures modern path differs correctly from old-machine fixture.
Risks: mismatch with old fixture may be mistaken as regression.
Study notes: treat with paired old-machine case for version-aware debugging.

### `fd-memory-numa-topology4.x86_64-latest.xml`
Purpose: canonical XML for latest-machine equivalent.
Important symbols/config: machine `pc`, same NUMA cell/discard semantics.
Dependencies: current machine default behavior.
Integration role: modern golden reference.
Risks: discard handling semantics could vary by backend type.
Study notes: compare to old-machine XML; mostly machine string and CLI style differences.

### `fd-memory-numa-topology4.xml`
Purpose: input fixture for latest-machine topology4.
Important symbols/config: same as canonical.
Dependencies: roundtrip stability.
Integration role: baseline.
Risks: minimal.
Study notes: use as no-op normalization check.

### `fips-enabled.x86_64-latest.args`
Purpose: CLI fixture under FIPS-oriented environment; disk on IDE.
Important symbols/config: otherwise standard args; no explicit FIPS flag in QEMU CLI.
Dependencies: external FIPS policy likely affects libvirt internals, not CLI shape.
Integration role: regression ensuring config remains valid under FIPS constraints.
Risks: hidden dependency on host crypto policy may cause flaky behavior elsewhere.
Study notes: investigate where FIPS is actually enforced (secret handling, crypto backend).

### `fips-enabled.x86_64-latest.xml`
Purpose: canonical XML for FIPS-enabled scenario.
Important symbols/config: unusual `vcpu cpuset='1-4,8-20,525'`, explicit cpu model, IDE controller insertion.
Dependencies: cpuset parser/validator.
Integration role: checks unrelated normalization remains stable in FIPS test context.
Risks: cpuset with high index may exceed host CPUs in real deployments.
Study notes: confirm this fixture focuses on parse/generate, not runtime schedulability.

### `fips-enabled.xml`
Purpose: input fixture for same case.
Important symbols/config: reduced controllers, same cpuset.
Dependencies: defaults insertion.
Integration role: source for canonicalization.
Risks: cpuset validation strictness changes could break fixture.
Study notes: compare with latest XML for inserted controller/address details.

### `firmware-auto-bios-not-stateless.x86_64-latest.err`
Purpose: expected failure when BIOS auto-selection conflicts with `loader stateless='no'`.
Important symbols/config: “Unable to find 'bios' firmware compatible…”.
Dependencies: firmware auto-selector constraint solver.
Integration role: negative validation for BIOS stateless requirements.
Risks: overly permissive selection may produce invalid boot setups.
Study notes: map stateless semantics between BIOS and EFI paths.

### `firmware-auto-bios-not-stateless.x86_64-latest.xml`
Purpose: expanded XML snapshot for failing BIOS selection case.
Important symbols/config: `os firmware='bios'`, `<loader stateless='no' format='raw'/>`, q35 machine details.
Dependencies: firmware metadata matching.
Integration role: diagnostic context for expected error.
Risks: error message coupling to selection algorithm details.
Study notes: inspect firmware descriptor requirements for BIOS loader attributes.

### `firmware-auto-bios-not-stateless.xml`
Purpose: minimal input that triggers above error.
Important symbols/config: bios + non-stateless loader.
Dependencies: parser + firmware selection.
Integration role: concise negative fixture.
Risks: if defaults change, might stop failing.
Study notes: keep aligned with firmware metadata fixtures.

### `firmware-auto-bios-nvram.x86_64-latest.err`
Purpose: expected error when NVRAM requested with BIOS firmware.
Important symbols/config: BIOS does not support varstore/NVRAM.
Dependencies: firmware capability validation.
Integration role: explicit guardrail test.
Risks: missing validation could allow nonsensical BIOS+NVRAM configs.
Study notes: verify same check exists for both nvram and varstore forms.

### `firmware-auto-bios-nvram.xml`
Purpose: invalid input bios + `<nvram>`.
Important symbols/config: bios firmware with nvram path.
Dependencies: os firmware validator.
Integration role: triggers error fixture.
Risks: none beyond validation drift.
Study notes: compare with EFI nvram fixtures.

### `firmware-auto-bios-rw.x86_64-latest.err`
Purpose: expected failure for BIOS auto-select with `loader readonly='no'`.
Important symbols/config: no compatible bios firmware found.
Dependencies: firmware compatibility filtering.
Integration role: negative test for writable BIOS loader incompatibility.
Risks: acceptance of writable BIOS loader may be unsafe/unsupported.
Study notes: check why writable loader incompatible in firmware descriptors.

### `firmware-auto-bios-rw.x86_64-latest.xml`
Purpose: expanded failing case context.
Important symbols/config: `loader readonly='no' format='raw'`, q35 controllers/watchdog.
Dependencies: same selector.
Integration role: provides full normalized state at failure.
Risks: mismatch between normalized defaults and selector assumptions.
Study notes: verify if loader `type` default influences matching.

### `firmware-auto-bios-rw.xml`
Purpose: minimal invalid input for BIOS writable loader.
Important symbols/config: bios + loader readonly no.
Dependencies: validation path.
Integration role: source for error test.
Risks: low.
Study notes: check if explicit loader path would alter result.

### `firmware-auto-bios-stateless.x86_64-latest.args`
Purpose: successful BIOS autoselection with stateless loader.
Important symbols/config: `-bios /usr/share/seabios/bios-256k.bin`.
Dependencies: firmware auto-discovery database.
Integration role: positive counterpart to failing BIOS cases.
Risks: firmware path/package changes may churn golden args.
Study notes: inspect how firmware features `secure-boot/enrolled-keys` are forced off.

### `firmware-auto-bios-stateless.x86_64-latest.xml`
Purpose: canonical successful BIOS autoconfig.
Important symbols/config: loader `type='rom' stateless='yes' format='raw'`, features disabled.
Dependencies: firmware metadata resolution.
Integration role: expected resolved firmware state.
Risks: reliance on host firmware metadata path stability.
Study notes: compare with generic `firmware-auto-bios` where stateless not explicitly requested.

### `firmware-auto-bios-stateless.xml`
Purpose: input requesting stateless BIOS.
Important symbols/config: `<loader stateless='yes'/>`.
Dependencies: selector.
Integration role: source fixture.
Risks: low.
Study notes: normalization fills full loader path/type/format.

### `firmware-auto-bios.x86_64-latest.args`
Purpose: default BIOS auto-selection success case.
Important symbols/config: same seabios `-bios` path.
Dependencies: firmware auto-selection default policy.
Integration role: baseline BIOS auto test.
Risks: firmware package changes can invalidate static path expectations.
Study notes: compare with stateless variant to see implied defaults.

### `firmware-auto-bios.x86_64-latest.xml`
Purpose: canonical BIOS auto-resolved XML.
Important symbols/config: `<loader type='rom' format='raw'>...`.
Dependencies: selector resolution.
Integration role: expected resolved config from minimal input.
Risks: resolution may vary by firmware metadata ordering.
Study notes: verify deterministic choice with multiple BIOS candidates.

### `firmware-auto-bios.xml`
Purpose: minimal BIOS auto input.
Important symbols/config: only `os firmware='bios'`.
Dependencies: auto-resolution engine.
Integration role: foundational auto-firmware fixture.
Risks: broadest case, most sensitive to metadata ordering changes.
Study notes: use as first triage case for firmware selection regressions.

### `firmware-auto-efi-aarch64.aarch64-latest.abi-update.args`
Purpose: ABI-update CLI for aarch64 EFI using qcow2 pflash images.
Important symbols/config: blockdev qcow2 for loader and nvram; machine `virt-10.0`.
Dependencies: aarch64 EFI firmware descriptors, pflash blockdev support.
Integration role: stable ABI snapshot for aarch64 firmware plumbing.
Risks: firmware file format/path drift.
Study notes: compare with non-abi-update raw variant.

### `firmware-auto-efi-aarch64.aarch64-latest.abi-update.xml`
Purpose: canonical aarch64 EFI XML (qcow2 formats).
Important symbols/config: loader/nvram formats qcow2 with templates.
Dependencies: firmware metadata including template paths.
Integration role: expected resolved firmware configuration.
Risks: template path mismatch can break first-boot varstore init.
Study notes: verify templateFormat consistency with actual file suffixes.

### `firmware-auto-efi-aarch64.aarch64-latest.args`
Purpose: aarch64 EFI CLI using raw pflash and nvram.
Important symbols/config: raw loader blockdev + raw nvram file.
Dependencies: firmware candidate chosen for raw format set.
Integration role: primary latest-path golden for this arch.
Risks: raw vs qcow2 selection may vary across environments.
Study notes: inspect criteria selecting raw candidate over qcow2.

### `firmware-auto-efi-aarch64.aarch64-latest.xml`
Purpose: canonical aarch64 EFI resolved to raw formats.
Important symbols/config: loader raw path; nvram raw template/path.
Dependencies: firmware descriptor data.
Integration role: normalized output for default aarch64 EFI selection.
Risks: format drift breaks expected args/roundtrip.
Study notes: pair with abi-update fixture to understand intentional format changes.

### `firmware-auto-efi-aarch64.xml`
Purpose: minimal input for aarch64 EFI auto-selection.
Important symbols/config: `os firmware='efi'` only.
Dependencies: firmware auto-selector.
Integration role: baseline arch-specific auto-resolve case.
Risks: highly dependent on firmware inventory.
Study notes: useful for selector ranking logic.

### `firmware-auto-efi-enrolled-keys-aarch64.aarch64-8.2.0.err`
Purpose: expected failure on older QEMU missing uefi-vars device.
Important symbols/config: “uefi-vars device is not supported”.
Dependencies: QEMU capability detection.
Integration role: version-gated negative test.
Risks: incorrect capability probing may attempt unsupported device.
Study notes: track min QEMU version for varstore backend.

### `firmware-auto-efi-enrolled-keys-aarch64.aarch64-latest.args`
Purpose: successful latest aarch64 enrolled-keys flow using JSON varstore.
Important symbols/config: `-bios ...QEMU_EFI.qemuvars.fd` + `uefi-vars-sysbus jsonfile=...`.
Dependencies: uefi-vars device support.
Integration role: verifies secure/enrolled-key mode path on aarch64.
Risks: JSON varstore schema/path errors.
Study notes: compare with pflash nvram-based EFI flows.

### `firmware-auto-efi-enrolled-keys-aarch64.aarch64-latest.xml`
Purpose: canonical XML for enrolled-keys+secure-boot on aarch64.
Important symbols/config: firmware features both yes; `<varstore template=... path=...>`.
Dependencies: varstore schema + secure firmware metadata.
Integration role: declarative secure EFI state for aarch64.
Risks: enabling enrolled-keys implies secure-boot; validator coupling required.
Study notes: verify implied secure-boot behavior from enrolled-keys.

### `firmware-auto-efi-enrolled-keys-aarch64.xml`
Purpose: minimal input requesting enrolled-keys on aarch64.
Important symbols/config: only enrolled-keys feature set.
Dependencies: auto-inference of secure-boot and firmware artifacts.
Integration role: tests feature implication logic.
Risks: if implication removed, config may become invalid/ambiguous.
Study notes: compare resulting canonical features with input intent.

### `firmware-auto-efi-enrolled-keys-no-secboot.x86_64-latest.err`
Purpose: expected validator error for inconsistent feature combo.
Important symbols/config: enrolled-keys cannot be enabled when secure-boot disabled.
Dependencies: firmware feature constraint validator.
Integration role: semantic consistency guard.
Risks: missing check yields impossible security state.
Study notes: confirm same rule across architectures.

### `firmware-auto-efi-enrolled-keys-no-secboot.xml`
Purpose: invalid input demonstrating above contradiction.
Important symbols/config: enrolled-keys yes + secure-boot no.
Dependencies: feature validation.
Integration role: negative fixture.
Risks: low.
Study notes: none beyond constraint awareness.

### `firmware-auto-efi-enrolled-keys.x86_64-latest.args`
Purpose: x86_64 secure EFI with enrolled keys.
Important symbols/config: secboot code/vars pflash, `cfi.pflash01 secure=on`, q35+smm on.
Dependencies: secure OVMF artifacts and SMM requirement.
Integration role: positive secure EFI golden path.
Risks: missing SMM/secure global can undermine secure boot.
Study notes: verify coupling between secure loader and `smm state='on'`.

### `firmware-auto-efi-enrolled-keys.x86_64-latest.xml`
Purpose: canonical XML for secure boot + enrolled keys.
Important symbols/config: firmware features yes/yes, loader `secure='yes'`, secboot template.
Dependencies: OVMF secure variant metadata.
Integration role: resolved secure EFI config contract.
Risks: template mismatch (secboot vars) could break boot or key enrollment.
Study notes: compare with no-enrolled-keys and no-secboot variants.

### `firmware-auto-efi-enrolled-keys.xml`
Purpose: minimal input enabling enrolled-keys.
Important symbols/config: single firmware feature.
Dependencies: auto-implied secure-boot.
Integration role: tests feature inference.
Risks: inference differences by firmware inventory.
Study notes: verify canonical output sets secure-boot yes.

### `firmware-auto-efi-format-loader-qcow2-nvram-path.x86_64-latest.args`
Purpose: EFI selection where loader format qcow2 and explicit nvram path.
Important symbols/config: both pflash code/vars as qcow2 blockdev.
Dependencies: qcow2 pflash support and template matching.
Integration role: validates explicit nvram path preservation with auto template.
Risks: wrong backing handling for qcow2 pflash images.
Study notes: compare with same case without explicit path.

### `firmware-auto-efi-format-loader-qcow2-nvram-path.x86_64-latest.xml`
Purpose: canonical resolved XML for above case.
Important symbols/config: loader/nvram format and templateFormat qcow2.
Dependencies: format-aware firmware matching.
Integration role: expected normalization with secure defaults.
Risks: path accepted but template/format mismatch in some inventories.
Study notes: ensure nvram path format aligns with loader family.

### `firmware-auto-efi-format-loader-qcow2-nvram-path.xml`
Purpose: minimal input specifying loader qcow2 + nvram path.
Important symbols/config: `<loader format='qcow2'/>`, `<nvram>path</nvram>`.
Dependencies: auto-filling loader/nvram templates and security features.
Integration role: source fixture.
Risks: ambiguous when multiple qcow2 firmware families exist.
Study notes: inspect selection precedence rules.

### `firmware-auto-efi-format-loader-qcow2-rom.x86_64-latest.err`
Purpose: expected validation error for incompatible loader type/format.
Important symbols/config: qcow2 invalid for `type='rom'`.
Dependencies: loader format/type validator.
Integration role: negative guardrail.
Risks: accepting this leads unusable firmware config.
Study notes: verify only pflash supports qcow2 here.

### `firmware-auto-efi-format-loader-qcow2-rom.xml`
Purpose: invalid input demonstrating above.
Important symbols/config: loader `type='rom' format='qcow2'`.
Dependencies: validator.
Integration role: error trigger.
Risks: low.
Study notes: none.

### `firmware-auto-efi-format-loader-qcow2.x86_64-latest.args`
Purpose: EFI auto-selection keyed by loader qcow2 format.
Important symbols/config: qcow2 code/vars pflash blocks.
Dependencies: firmware metadata with qcow2 assets.
Integration role: positive format-driven selection.
Risks: fallback to raw candidate would violate expectation.
Study notes: compare with raw-format fixtures.

### `firmware-auto-efi-format-loader-qcow2.x86_64-latest.xml`
Purpose: canonical qcow2 secure EFI output.
Important symbols/config: loader/nvram qcow2 + secure/enrolled enabled.
Dependencies: secure qcow2 OVMF availability.
Integration role: normalized reference.
Risks: unavailable secboot qcow2 artifacts on host.
Study notes: observe how auto policy enables secure features by chosen firmware.

### `firmware-auto-efi-format-loader-qcow2.xml`
Purpose: minimal input selecting qcow2 loader format.
Important symbols/config: `<loader format='qcow2'/>`.
Dependencies: auto-resolve.
Integration role: source fixture.
Risks: multiple candidates may differ by size (4M etc).
Study notes: check deterministic candidate choice.

### `firmware-auto-efi-format-loader-raw.aarch64-latest.abi-update.args`
Purpose: aarch64 ABI-update raw-format EFI.
Important symbols/config: raw pflash loader + raw nvram path extension `.raw`.
Dependencies: aarch64 raw firmware assets.
Integration role: ABI snapshot for raw mapping.
Risks: filename extension assumptions.
Study notes: compare with non-abi-update `.fd` output.

### `firmware-auto-efi-format-loader-raw.aarch64-latest.abi-update.xml`
Purpose: canonical aarch64 raw EFI with `.raw` nvram path.
Important symbols/config: template/raw formats explicit.
Dependencies: path/format canonicalizer.
Integration role: ABI-stable normalized output.
Risks: path normalization differences between `.fd` and `.raw`.
Study notes: treat as ABI-variant expectation, not generic behavior.

### `firmware-auto-efi-format-loader-raw.aarch64-latest.args`
Purpose: default aarch64 raw EFI args.
Important symbols/config: same raw loader, nvram file `.fd`.
Dependencies: firmware asset conventions.
Integration role: primary raw-format golden on aarch64.
Risks: ABI differences can confuse if compared against abi-update fixtures.
Study notes: isolate by test name suffix (`abi-update` vs regular).

### `firmware-auto-efi-format-loader-raw.aarch64-latest.xml`
Purpose: canonical aarch64 raw EFI output (non-abi-update).
Important symbols/config: loader raw; nvram raw `.fd`.
Dependencies: same as above.
Integration role: normalized reference.
Risks: low.
Study notes: compare with abi-update for naming differences only.

### `firmware-auto-efi-format-loader-raw.xml`
Purpose: minimal input requiring raw loader format on aarch64.
Important symbols/config: `<loader format='raw'/>`.
Dependencies: firmware selector.
Integration role: source fixture.
Risks: ambiguous if multiple raw firmware candidates.
Study notes: inspect selected template path.

### `firmware-auto-efi-format-mismatch-nvramtemplate.x86_64-latest.err`
Purpose: expected failure when loader/nvram template formats conflict.
Important symbols/config: cannot find compatible EFI firmware.
Dependencies: cross-field format compatibility check.
Integration role: negative validation.
Risks: if unchecked, mixed formats produce broken boot.
Study notes: check validation order (before/after firmware candidate matching).

### `firmware-auto-efi-format-mismatch-nvramtemplate.x86_64-latest.xml`
Purpose: expanded failing XML context.
Important symbols/config: loader format raw + nvram templateFormat qcow2.
Dependencies: compatibility solver.
Integration role: diagnostic fixture.
Risks: message can mask which field caused mismatch.
Study notes: add targeted validator tests if debugging.

### `firmware-auto-efi-format-mismatch-nvramtemplate.xml`
Purpose: minimal mismatch input.
Important symbols/config: conflicting format hints.
Dependencies: validator.
Integration role: error trigger.
Risks: low.
Study notes: none.

### `firmware-auto-efi-format-mismatch.x86_64-latest.args`
Purpose: successful args where nvram format qcow2 intentionally differs from loader raw but template raw.
Important symbols/config: raw loader blockdev + qcow2 nvram blockdev.
Dependencies: allowed format combinations when explicit nvram format provided.
Integration role: tests nuanced compatibility rules.
Risks: easy to misinterpret as mismatch bug; rules are subtle.
Study notes: distinguish “template format mismatch” (invalid) vs “nvram storage format differs” (may be valid).

### `firmware-auto-efi-format-mismatch.x86_64-latest.xml`
Purpose: canonical XML for above nuanced combination.
Important symbols/config: loader format raw, nvram templateFormat raw, nvram format qcow2.
Dependencies: conversion/creation support for nvram backing.
Integration role: documents permitted mixed-format scenario.
Risks: host tooling may not support converting template to different target format.
Study notes: verify actual varstore initialization path handles this.

### `firmware-auto-efi-format-mismatch.xml`
Purpose: minimal input for mixed loader/raw + nvram qcow2 case.
Important symbols/config: loader raw, nvram qcow2.
Dependencies: auto template matching.
Integration role: source fixture for nuanced acceptance.
Risks: behavior depends on firmware metadata richness.
Study notes: compare with mismatch-nvramtemplate error case.

### `firmware-auto-efi-format-nvram-qcow2-network-nbd.x86_64-latest.args`
Purpose: EFI nvram hosted on network NBD in qcow2.
Important symbols/config: nvram `-blockdev driver=nbd` + qcow2 format wrapper.
Dependencies: network block backend support for pflash varstore.
Integration role: tests non-file nvram source path.
Risks: network availability/latency and security for firmware varstore.
Study notes: inspect how `<nvram type='network'>` maps to blockdev graph.

### `firmware-auto-efi-format-nvram-qcow2-network-nbd.x86_64-latest.xml`
Purpose: canonical XML for network nvram.
Important symbols/config: `<nvram type='network' format='qcow2'><source protocol='nbd'>...`.
Dependencies: network source schema.
Integration role: normalized non-local nvram representation.
Risks: unsupported protocols may pass parse but fail runtime.
Study notes: verify host/port parsing and TLS/auth gaps (not shown here).

### `firmware-auto-efi-format-nvram-qcow2-network-nbd.xml`
Purpose: minimal input for network nvram case.
Important symbols/config: protocol nbd host/port.
Dependencies: auto firmware resolution + nvram source processing.
Integration role: source fixture.
Risks: environment-specific reachability not tested here.
Study notes: keep separated from local-file nvram tests.

### `firmware-auto-efi-format-nvram-qcow2-path.x86_64-latest.args`
Purpose: EFI with explicit qcow2 nvram file path.
Important symbols/config: qcow2 loader and nvram path blockdevs.
Dependencies: qcow2 varstore support.
Integration role: path-preservation test.
Risks: path ownership/permissions not represented in XML tests.
Study notes: compare with default var path fixture.

### `firmware-auto-efi-format-nvram-qcow2-path.x86_64-latest.xml`
Purpose: canonical XML for explicit qcow2 nvram path.
Important symbols/config: nvram path + templateFormat qcow2.
Dependencies: same.
Integration role: normalized output.
Risks: low.
Study notes: path should remain user-specified.

### `firmware-auto-efi-format-nvram-qcow2-path.xml`
Purpose: input with nvram format qcow2 and explicit path.
Important symbols/config: `<nvram format='qcow2'>...`.
Dependencies: auto template selection.
Integration role: source.
Risks: none major.
Study notes: verify preserved literal path.

### `firmware-auto-efi-format-nvram-qcow2.x86_64-latest.args`
Purpose: EFI qcow2 nvram at default location.
Important symbols/config: qcow2 loader/vars default paths.
Dependencies: default nvram path generation.
Integration role: baseline qcow2 nvram fixture.
Risks: path template policy changes.
Study notes: compare with `-path` variant.

### `firmware-auto-efi-format-nvram-qcow2.x86_64-latest.xml`
Purpose: canonical XML for default qcow2 nvram.
Important symbols/config: same as path variant but default var path.
Dependencies: domain-name-based var path creation.
Integration role: normalized expected default.
Risks: naming collisions in nvram store.
Study notes: check path construction logic in test harness.

### `firmware-auto-efi-format-nvram-qcow2.xml`
Purpose: minimal input setting nvram format qcow2.
Important symbols/config: `<nvram format='qcow2'/>`.
Dependencies: selector picks matching firmware/template.
Integration role: source fixture.
Risks: if no qcow2 template available, should fail.
Study notes: good candidate for capability-based skip behavior.

### `firmware-auto-efi-format-nvram-raw-loader-path.x86_64-latest.args`
Purpose: explicit loader path with raw nvram format request.
Important symbols/config: loader resolves to qcow2 secure image; nvram raw file.
Dependencies: mixed-format acceptance and template conversion.
Integration role: tests explicit loader path influence with nvram format override.
Risks: incompatible user-chosen loader path could conflict with requested nvram format.
Study notes: compare with nvramtemplate-path raw case.

### `firmware-auto-efi-format-nvram-raw-loader-path.x86_64-latest.xml`
Purpose: canonical mixed-format output for above.
Important symbols/config: loader qcow2 secure, nvram format raw, template qcow2.
Dependencies: format conversion policy.
Integration role: documents accepted heterogenous format scenario.
Risks: conversion semantics unclear; potential runtime incompatibility.
Study notes: identify where libvirt converts/creates raw varstore from qcow2 template.

### `firmware-auto-efi-format-nvram-raw-loader-path.xml`
Purpose: minimal mixed-format input with explicit loader path.
Important symbols/config: loader path to qcow2 image, nvram format raw.
Dependencies: resolver compatibility logic.
Integration role: source fixture.
Risks: loader path validity strongly environment-dependent.
Study notes: this tests policy more than runtime.

### `firmware-auto-efi-format-nvram-raw-nvramtemplate-path.x86_64-latest.args`
Purpose: mixed-format case with explicit nvram template path and raw output format.
Important symbols/config: qcow2 loader, raw nvram file.
Dependencies: template path handling with format override.
Integration role: validates template path persistence under conversion.
Risks: template path format/declared format inconsistencies.
Study notes: compare with loader-path variant; both end in same resolved output.

### `firmware-auto-efi-format-nvram-raw-nvramtemplate-path.x86_64-latest.xml`
Purpose: canonical output for above.
Important symbols/config: template qcow2 path + nvram format raw.
Dependencies: same conversion logic.
Integration role: expected normalization.
Risks: low if conversion handled.
Study notes: ensure explicit template path not replaced by auto default unexpectedly.

### `firmware-auto-efi-format-nvram-raw-nvramtemplate-path.xml`
Purpose: minimal input with nvram template path and raw format.
Important symbols/config: `<nvram template='...qcow2' format='raw'/>`.
Dependencies: compatibility/selection engine.
Integration role: source fixture.
Risks: potential mismatch if template path and selected loader family diverge.
Study notes: check strictness of template-loader family matching.

### `firmware-auto-efi-format-nvram-raw.x86_64-latest.abi-update.args`
Purpose: ABI-update raw EFI varstore path.
Important symbols/config: raw code + raw vars blockdev.
Dependencies: ABI-stable firmware mapping.
Integration role: frozen snapshot for compatibility.
Risks: path/layout drift.
Study notes: compare to non-abi-update identical behavior.

### `firmware-auto-efi-format-nvram-raw.x86_64-latest.abi-update.xml`
Purpose: canonical ABI-update XML raw/raw.
Important symbols/config: secure+enrolled yes with raw artifacts.
Dependencies: secure OVMF raw assets.
Integration role: resolved firmware contract.
Risks: none special.
Study notes: mostly duplicate of latest non-abi variant.

### `firmware-auto-efi-format-nvram-raw.x86_64-latest.args`
Purpose: default raw EFI nvram args.
Important symbols/config: same as abi-update.
Dependencies: raw varstore support.
Integration role: baseline raw-format fixture.
Risks: low.
Study notes: treat with paired XML as control case.

### `firmware-auto-efi-format-nvram-raw.x86_64-latest.xml`
Purpose: canonical raw/raw secure EFI output.
Important symbols/config: loader raw secboot fd + nvram raw vars fd.
Dependencies: OVMF raw secure set.
Integration role: normalized baseline.
Risks: host firmware inventory dependence.
Study notes: contrasts with qcow2 format suite.

### `firmware-auto-efi-format-nvram-raw.xml`
Purpose: minimal input selecting raw nvram format.
Important symbols/config: `<nvram format='raw'/>`.
Dependencies: auto-resolution.
Integration role: source fixture.
Risks: low.
Study notes: none.

### `firmware-auto-efi-format-nvramtemplate-qcow2.x86_64-latest.args`
Purpose: selection driven by nvram template format qcow2.
Important symbols/config: resolves to qcow2 secure firmware set.
Dependencies: templateFormat constraint in selector.
Integration role: ensures templateFormat steers candidate choice.
Risks: ignored templateFormat could choose wrong firmware.
Study notes: compare with loader-format-driven qcow2 tests.

### `firmware-auto-efi-format-nvramtemplate-qcow2.x86_64-latest.xml`
Purpose: canonical XML for qcow2 templateFormat request.
Important symbols/config: loader/nvram/template all qcow2.
Dependencies: same.
Integration role: resolved expected state.
Risks: low.
Study notes: check determinism if multiple qcow2 templates exist.

### `firmware-auto-efi-format-nvramtemplate-qcow2.xml`
Purpose: minimal input setting `templateFormat='qcow2'`.
Important symbols/config: no loader/nvram path specified.
Dependencies: auto selector infers full artifacts.
Integration role: source fixture.
Risks: broad auto behavior sensitivity.
Study notes: useful for templateFormat-only selection logic.

### `firmware-auto-efi-loader-insecure.x86_64-latest.args`
Purpose: EFI loader explicitly insecure (`secure=no`) path.
Important symbols/config: uses non-secboot OVMF_CODE.fd, no secure pflash global.
Dependencies: secure flag propagation and firmware choice.
Integration role: validates secure-off flow.
Risks: accidentally selecting secure firmware despite request.
Study notes: compare with loader-secure and no-secboot fixtures.

### `firmware-auto-efi-loader-insecure.x86_64-latest.xml`
Purpose: canonical insecure loader XML.
Important symbols/config: firmware features off/off, loader `secure='no'`.
Dependencies: resolver honoring explicit insecure request.
Integration role: expected resolved insecure EFI.
Risks: user may disable secure unintentionally if defaults not explicit.
Study notes: verify template switches to non-secboot vars.

### `firmware-auto-efi-loader-insecure.xml`
Purpose: minimal input requesting insecure loader.
Important symbols/config: `<loader secure='no'/>`.
Dependencies: feature inference.
Integration role: source fixture.
Risks: low.
Study notes: ensure canonical output sets secure-boot feature off.

### `firmware-auto-efi-loader-path-nonstandard.x86_64-latest.err`
Purpose: expected failure for custom loader path not matching known firmware inventory.
Important symbols/config: unable to find compatible EFI firmware.
Dependencies: firmware catalog matching.
Integration role: negative test for strict path/candidate validation.
Risks: over-strict behavior may reject legitimate custom firmware in real deployments.
Study notes: examine policy for allowing arbitrary firmware paths vs catalog-bound auto mode.

### `firmware-auto-efi-loader-path-nonstandard.x86_64-latest.xml`
Purpose: expanded failing context for nonstandard loader path.
Important symbols/config: explicit `/path/to/OVMF_CODE.fd`.
Dependencies: selector with path constraint.
Integration role: diagnostic snapshot.
Risks: user confusion when explicit path still requires matching metadata.
Study notes: clarify difference between fully manual firmware config and auto mode.

### `firmware-auto-efi-loader-path-nonstandard.xml`
Purpose: minimal input for nonstandard path failure.
Important symbols/config: loader path explicit, type pflash.
Dependencies: same.
Integration role: error trigger.
Risks: low.
Study notes: none.

### `firmware-auto-efi-loader-path.x86_64-latest.args`
Purpose: successful loader path case with standard known OVMF path.
Important symbols/config: raw OVMF_CODE.fd + matching vars.
Dependencies: known firmware metadata entry.
Integration role: positive path-constrained selector test.
Risks: distro path changes can fail test unexpectedly.
Study notes: cross-check against packaging updates.

### `firmware-auto-efi-loader-path.x86_64-latest.xml`
Purpose: canonical output for standard loader path.
Important symbols/config: secure/enrolled both off; raw vars template.
Dependencies: metadata for non-secure OVMF.
Integration role: resolved firmware config baseline.
Risks: if secure defaults change, this may shift.
Study notes: compare with insecure loader case (similar outcome, different input intent).

### `firmware-auto-efi-loader-path.xml`
Purpose: minimal input with standard loader path.
Important symbols/config: loader readonly/type without format.
Dependencies: format inference.
Integration role: source fixture.
Risks: format inference errors.
Study notes: ensure inferred `format='raw'` remains stable.

### `firmware-auto-efi-loader-secure.x86_64-latest.abi-update.args`
Purpose: ABI-update secure EFI path using qcow2 secboot artifacts.
Important symbols/config: secure pflash globals + qcow2 artifacts.
Dependencies: secure firmware selection, ABI update profile.
Integration role: frozen secure EFI snapshot.
Risks: artifact format change (raw<->qcow2) can break ABI expectations.
Study notes: compare with non-abi-update secure case.

### `firmware-auto-efi-loader-secure.x86_64-latest.abi-update.xml`
Purpose: canonical secure EFI XML (qcow2).
Important symbols/config: secure/enrolled yes, qcow2 loader/nvram.
Dependencies: metadata set for 4M qcow2 secboot.
Integration role: expected ABI-update canonical state.
Risks: none beyond metadata churn.
Study notes: paired with args for strict regression diffing.

### `firmware-auto-efi-loader-secure.x86_64-latest.args`
Purpose: secure EFI path using raw secboot artifacts.
Important symbols/config: OVMF_CODE.secboot.fd + secure global on.
Dependencies: secure firmware selection.
Integration role: main secure-loader positive test.
Risks: forgetting secure global would silently weaken security.
Study notes: compare with loader-insecure and no-secboot.

### `firmware-auto-efi-loader-secure.x86_64-latest.xml`
Purpose: canonical secure EFI XML raw variant.
Important symbols/config: secure/enrolled yes, raw secboot loader/vars.
Dependencies: secure OVMF raw metadata.
Integration role: normalized secure output.
Risks: low.
Study notes: ABI-update variant differs mainly in chosen artifact format/path.

### `firmware-auto-efi-loader-secure.xml`
Purpose: minimal input requiring secure loader.
Important symbols/config: `<loader secure='yes'/>`.
Dependencies: feature implication and firmware candidate filtering.
Integration role: source fixture for secure auto-resolve.
Risks: if no secure firmware installed, should fail (not shown here).
Study notes: verify secure implies enrolled-keys in these fixtures.

### `firmware-auto-efi-loongarch64.loongarch64-latest.abi-update.args`
Purpose: ABI-update EFI flow for loongarch64 with pflash loader+nvram.
Important symbols/config: loongarch `-cpu la464`, raw pflash blockdev pair.
Dependencies: loongarch EFI firmware descriptors.
Integration role: compatibility snapshot for emerging arch support.
Risks: arch-specific firmware path changes likely.
Study notes: compare with non-abi variant (largely identical).

### `firmware-auto-efi-loongarch64.loongarch64-latest.abi-update.xml`
Purpose: canonical loongarch64 EFI XML.
Important symbols/config: loader `/usr/share/edk2/loongarch64/QEMU_EFI.fd`, nvram template `QEMU_VARS.fd`.
Dependencies: loongarch firmware metadata.
Integration role: normalized output for arch-specific auto firmware.
Risks: limited upstream stability on newer architectures.
Study notes: validate CPU model fallback (`la464`) coupling.

### `firmware-auto-efi-loongarch64.loongarch64-latest.args`
Purpose: latest loongarch64 EFI args (non-abi-update).
Important symbols/config: same pflash raw setup.
Dependencies: same.
Integration role: primary golden for this arch.
Risks: low.
Study notes: keep alongside abi-update for drift detection.

### `firmware-auto-efi-loongarch64.loongarch64-latest.xml`
Purpose: canonical loongarch64 EFI output.
Important symbols/config: same as abi-update XML.
Dependencies: same.
Integration role: normalized reference.
Risks: low.
Study notes: idempotence expected.

### `firmware-auto-efi-loongarch64.xml`
Purpose: minimal loongarch64 EFI auto input.
Important symbols/config: only firmware type and arch/machine.
Dependencies: firmware auto selector.
Integration role: source fixture.
Risks: inventory dependence.
Study notes: good smoke test for new-arch firmware discovery.

### `firmware-auto-efi-no-enrolled-keys.x86_64-latest.args`
Purpose: secure boot on, enrolled keys off.
Important symbols/config: secboot code with non-enrolled vars template (`OVMF_VARS.fd`).
Dependencies: feature combination mapping to artifact pair.
Integration role: validates nuanced secure-boot without pre-enrolled keys.
Risks: wrong vars template can unexpectedly preload keys.
Study notes: compare with full enrolled-keys secure fixture.

### `firmware-auto-efi-no-enrolled-keys.x86_64-latest.xml`
Purpose: canonical XML for secure yes / enrolled no.
Important symbols/config: feature flags differ; loader secure yes.
Dependencies: firmware feature constraints.
Integration role: resolved config for selective key enrollment policy.
Risks: confusion between secure capability and enrolled key state.
Study notes: verify chosen vars template intentionally non-secboot-vars.

### `firmware-auto-efi-no-enrolled-keys.xml`
Purpose: minimal input disabling enrolled-keys.
Important symbols/config: `<feature enabled='no' name='enrolled-keys'/>`.
Dependencies: auto implication for secure-boot.
Integration role: source fixture.
Risks: policy may infer secure-boot still on.
Study notes: check canonical secure-boot result.

### `firmware-auto-efi-no-secboot.x86_64-latest.args`
Purpose: EFI explicit secure-boot off.
Important symbols/config: non-secure OVMF code/vars, no pflash secure global.
Dependencies: secure-boot feature control.
Integration role: positive no-secure path.
Risks: accidental secure artifact selection.
Study notes: compare with loader-insecure (similar outcome from different input dimension).

### `firmware-auto-efi-no-secboot.x86_64-latest.xml`
Purpose: canonical no-secure EFI output.
Important symbols/config: both secure-boot and enrolled-keys off.
Dependencies: feature compatibility rules.
Integration role: resolved baseline insecure EFI.
Risks: if enrolled-keys left on, config would be invalid.
Study notes: ensures auto clears enrolled-keys too.

### `firmware-auto-efi-no-secboot.xml`
Purpose: minimal input disabling secure-boot.
Important symbols/config: one firmware feature toggle.
Dependencies: feature dependency handling.
Integration role: source fixture.
Risks: low.
Study notes: canonical output should also disable enrolled-keys.

### `firmware-auto-efi-nvram-file.x86_64-latest.args`
Purpose: EFI with explicit file-type nvram source path.
Important symbols/config: pflash1 bound to `/path/to/guest_VARS.fd`.
Dependencies: nvram `type='file'` source mapping.
Integration role: validates file-backed nvram source serialization.
Risks: path trust/permissions; no integrity checks shown.
Study notes: compare with regular path-only nvram style.

### `firmware-auto-efi-nvram-file.x86_64-latest.xml`
Purpose: canonical XML for `nvram type='file'` with `<source file=...>`.
Important symbols/config: explicit `type='file' format='raw'` and template info.
Dependencies: nvram source subelement schema.
Integration role: normalized representation for structured nvram source.
Risks: tooling may only handle legacy text-content nvram path.
Study notes: ensure both syntaxes interoperate.

### `firmware-auto-efi-nvram-file.xml`
Purpose: minimal input using structured nvram file source.
Important symbols/config: `<nvram type='file'><source file='...'/></nvram>`.
Dependencies: parser and auto template selection.
Integration role: source fixture.
Risks: low.
Study notes: verify canonicalization fills template/format fields predictably.

