# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/mshv-x86_64-q35-headless.x86_64-latest+mshv.args

Source group: `group-029812-f7c9485febe7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `misc-enable-s4.x86_64-latest.xml`
Purpose: normalized expected domain with S4 enabled.  
Key points: `<pm><suspend-to-disk enabled='yes'/>`, explicit CPU/audio/controller expansion. Dependency: QEMU power-management capability. Risk: host/guest may accept XML but not actually support suspend-to-disk runtime.

### `misc-enable-s4.xml`
Purpose: source test XML for S4 enablement parsing/formatting.  
Key points: minimal controller defs plus S4 flag. Integration: compared against `*-latest.xml` canonicalization. Risk: differences mostly from auto-filled defaults, easy to misread as behavioral change.

### `misc-no-reboot.x86_64-latest.args`
Purpose: expected QEMU CLI when `<on_reboot>destroy</on_reboot>`.  
Key points: `-no-shutdown` and `-global ICH9-LPC.noreboot=off` not used; reboot policy is handled by libvirt lifecycle, plus `-machine ... acpi=off`. Risk: reboot semantics vary with chipset/global flags.

### `misc-no-reboot.x86_64-latest.xml`
Purpose: canonical XML for no-reboot policy.  
Key points: `<on_reboot>destroy</on_reboot>`, explicit CPU/model and audio none. Integration: source for args generation. Risk: operator may expect guest reboot but libvirt destroys domain.

### `misc-no-reboot.xml`
Purpose: compact input XML for reboot-destroy behavior.  
Key points: lifecycle policy only, minimal devices. Risk: defaults (CPU/controllers) added later can obscure the core intent.

### `misc-uuid.x86_64-latest.args`
Purpose: expected CLI UUID propagation test.  
Key points: `-uuid c7a5...`, ACPI on, memory/CPU normalization. Dependency: QEMU accepts fixed UUID. Risk: UUID mismatch breaks migration/state tooling expectations.

### `misc-uuid.x86_64-latest.xml`
Purpose: canonical XML for UUID + ACPI domain.  
Key points: `<uuid>...`, `<features><acpi/>`, explicit CPU model. Risk: test couples UUID and feature normalization in one fixture.

### `misc-uuid.xml`
Purpose: input XML validating UUID persistence through formatting.  
Key points: includes ACPI, omits explicit CPU that appears in latest XML. Risk: normalization side effects can mask UUID-only regressions.

### `missing-machine.x86_64-latest.err`
Purpose: negative expected error for unsupported arch/emulator pairing.  
Key points: x86_64 emulator cannot run `arch='alpha'`. Integration: validates capability checks before launch. Risk: error text stability is part of test contract.

### `missing-machine.xml`
Purpose: invalid source domain triggering arch/machine resolution failure.  
Key points: `<type arch='alpha'>` with `/usr/bin/qemu-system-x86_64`. Risk: cpuset and other fields are irrelevant noise to this failure path.

### `mlock-off.x86_64-latest.args`
Purpose: verify unlocked memory maps to `-overcommit mem-lock=off`.  
Key points: no `<memoryBacking><locked/>`; CLI has mem-lock off. Risk: platform policies (RLIMIT_MEMLOCK) can change runtime behavior despite config.

### `mlock-off.x86_64-latest.xml`
Purpose: canonical unlocked-memory domain.  
Key points: no memoryBacking lock element, lean device set. Integration: baseline opposite of `mlock-on`. Risk: accidental default changes could flip lock semantics silently.

### `mlock-off.xml`
Purpose: minimal input for unlocked memory case.  
Key points: intentionally sparse to test default expansion. Risk: sparse inputs can hide unrelated default drift.

### `mlock-on.x86_64-latest.args`
Purpose: verify locked memory emits `-overcommit mem-lock=on`.  
Key points: memory backend unchanged except lock policy. Dependency: QEMU overcommit option. Risk: host may reject lock at runtime even if CLI is correct.

### `mlock-on.x86_64-latest.xml`
Purpose: canonical XML for memory locking.  
Key points: `<memoryBacking><locked/></memoryBacking>`. Integration: formatting + arg generation counterpart to mlock-off. Risk: lock impacts host memory pressure; high operational risk if misused.

### `mlock-on.xml`
Purpose: compact input for lock-enabled test.  
Key points: lock marker present, minimal devices. Risk: easy to misattribute failures to device defaults instead of memlock policy.

### `mshv-x86_64-q35-headless.x86_64-latest+mshv.args`
Purpose: expected CLI for Hyper-V (`mshv`) acceleration on q35 headless VM.  
Key points: `-accel mshv`, multiple pcie-root-ports, virtio blk/rng/balloon/watchdog. Dependency: QEMU built with mshv support. Risk: high capability sensitivity across builds.

### `mshv-x86_64-q35-headless.x86_64-latest+mshv.xml`
Purpose: canonical hyperv-domain XML when mshv is supported.  
Key points: `domain type='hyperv'`, q35 topology, timers/hpet off, watchdog reset. Integration: rich fixture for capability-driven XML->CLI mapping. Risk: many moving parts increase brittleness.

### `mshv-x86_64-q35-headless.x86_64-latest.err`
Purpose: negative expected error when hyperv virt type unsupported.  
Key points: explicit virt-type capability check. Risk: environment-dependent; test assumes emulator lacks hyperv in this mode.

### `mshv-x86_64-q35-headless.xml`
Purpose: source XML for mshv scenario.  
Key points: hyperv type, rng/console/disk minimal declarations. Risk: same XML can pass/fail depending on mocked capabilities.

### `mtp-usb-device.x86_64-latest.args`
Purpose: verify MTP filesystem devices map to `usb-mtp` QEMU devices.  
Key points: two `usb-mtp` devices, readonly flag reflected, USB controller required. Risk: filesystem path semantics and readonly enforcement can diverge.

### `mtp-usb-device.x86_64-latest.xml`
Purpose: canonical XML for MTP-backed `<filesystem>` devices.  
Key points: `<driver type='mtp'>`, source dirs, one readonly target. Integration: tests filesystem-to-USB-MTP translation path. Risk: unusual mapping (filesystem->USB) is easy to regress.

### `mtp-usb-device.xml`
Purpose: compact input MTP fixture.  
Key points: two mount filesystems plus xhci/uhci choice left for normalization. Risk: path validity not validated by this static fixture.

### `multifunction-pci-device.x86_64-latest.args`
Purpose: validate multifunction PCI addressing for many SCSI controllers.  
Key points: slot `0x4` uses functions `0..7`; explicit `multifunction` toggles in `-device`. Risk: address collisions are easy if normalization is wrong.

### `multifunction-pci-device.x86_64-latest.xml`
Purpose: canonical XML showing dense multifunction PCI layout.  
Key points: 9 lsilogic controllers and one SCSI disk. Integration: stress test for PCI allocator/formatter. Risk: function ordering and `multifunction` bit handling are fragile.

### `multifunction-pci-device.xml`
Purpose: source XML for multifunction SCSI controller case.  
Key points: explicit PCI addresses provided directly in input. Risk: small XML edits can invalidate entire topology.

### `name-escape.x86_64-latest.args`
Purpose: stress escaping of commas/equal signs across QEMU args.  
Key points: escaped `-name guest=foo=1,,bar=2`, escaped paths/chardev/gl rendernode, cert/db strings with commas. Risk: quoting/escaping bugs can become command-injection or launch failures.

### `name-escape.x86_64-latest.xml`
Purpose: canonical XML containing comma-rich names/paths/options.  
Key points: smartcard cert list, serial/file paths with commas, iSCSI IQN with comma, vnc/spice sockets. Integration: end-to-end escaping fixture. Risk: very high parser/formatter edge-case density.

### `name-escape.xml`
Purpose: source XML for escaping scenario.  
Key points: includes comment for case behavior and mixed compact forms. Risk: whitespace/format differences can obscure real escaping regressions.

### `net-bandwidth.x86_64-latest.args`
Purpose: check network bandwidth XML maps to netdev/device while preserving generic tap setup.  
Key points: legacy rtl8139, tap netdev, dual boot devices. Risk: QEMU CLI has no direct bandwidth token; enforcement likely external, so mapping may be indirect.

### `net-bandwidth.x86_64-latest.xml`
Purpose: canonical network interface with inbound/outbound bandwidth limits.  
Key points: `<bandwidth>` with average/peak/burst in/out values. Integration: validates parsing and persistence of bandwidth subelements. Risk: runtime QoS behavior depends on host networking backend.

### `net-bandwidth.xml`
Purpose: source XML for full bandwidth attributes.  
Key points: same limit model, fewer canonical defaults. Risk: mismatch between declarative limits and actual tc/bridge enforcement not covered.

### `net-bandwidth2.x86_64-latest.args`
Purpose: variant focusing on inbound floor semantics.  
Key points: tap + rtl8139; no explicit bandwidth token in CLI. Risk: floor may be unsupported in some backends, only kept in libvirt metadata.

### `net-bandwidth2.x86_64-latest.xml`
Purpose: canonical XML for `<inbound floor='200'/>` case.  
Key points: isolates minimum bandwidth field from peak/burst. Risk: operator could assume hard enforcement that backend cannot deliver.

### `net-bandwidth2.xml`
Purpose: input fixture for bandwidth floor-only.  
Key points: compact interface definition with floor value. Risk: easy to regress because CLI delta is minimal/non-obvious.

### `net-client.x86_64-latest.args`
Purpose: validate `interface type='client'` to socket connect netdev.  
Key points: `-netdev {"type":"socket","connect":"192.168.0.1:5558"}`. Risk: remote endpoint availability not validated by fixture.

### `net-client.x86_64-latest.xml`
Purpose: canonical client socket interface XML.  
Key points: `<interface type='client'><source address port/>`. Integration: translation coverage for socket client mode. Risk: ambiguous with server/mcast/udp sibling schemas.

### `net-client.xml`
Purpose: source XML for client-socket NIC.  
Key points: minimal declaration, model defaulted in latest output. Risk: default model drift can change expected args.

### `net-coalesce.x86_64-latest.args`
Purpose: coalesce/rx-frames fixture with multiple virtio NICs.  
Key points: first NIC has coalesce in XML but CLI mostly identical across NICs. Risk: backend may ignore coalesce for some drivers.

### `net-coalesce.x86_64-latest.xml`
Purpose: canonical coalesce representation.  
Key points: first NIC has `<coalesce><rx><frames max='7'/>`; others normalize away invalid/empty variants. Risk: normalization rules (`0`, empty) are subtle.

### `net-coalesce.xml`
Purpose: source XML with valid/zero/empty coalesce combinations.  
Key points: deliberately includes edge values `max='0'` and empty `<rx>`. Risk: behavior expectations depend on canonicalization policy.

### `net-eth-hostip.x86_64-latest.args`
Purpose: ethernet tap interface with host IP/route metadata.  
Key points: CLI still uses tap fd; host IP/route not explicit in qemu netdev. Risk: users may expect QEMU-side routing setup that actually belongs to scripts.

### `net-eth-hostip.x86_64-latest.xml`
Purpose: canonical XML for ethernet source IP/route annotations.  
Key points: `<source><ip .../><route .../></source>`, script path included. Risk: these fields are host-network orchestration dependent.

### `net-eth-hostip.xml`
Purpose: source XML for host-ip/route on ethernet interface.  
Key points: explicit ipv4 peer+route gateway metadata. Risk: portability low across non-scripted environments.

### `net-eth-ifname.x86_64-latest.args`
Purpose: validate unmanaged target interface naming.  
Key points: tap netdev + rtl8139; target device name not visible in CLI. Risk: hidden dependency on libvirt tap naming layer.

### `net-eth-ifname.x86_64-latest.xml`
Purpose: canonical ethernet interface with `<target dev='nic02'/>`.  
Key points: script + explicit target name. Risk: collisions if target exists.

### `net-eth-ifname.xml`
Purpose: input fixture for explicit interface name assignment.  
Key points: minimal ethernet definition with target dev. Risk: host-specific naming constraints not tested here.

### `net-eth-names.x86_64-latest.args`
Purpose: multiple ethernet NIC models on same guest.  
Key points: two tap netdevs, `rtl8139` + `e1000`. Risk: model-specific defaults/feature flags may diverge.

### `net-eth-names.x86_64-latest.xml`
Purpose: canonical dual-ethernet model mapping.  
Key points: distinct MACs and PCI slots. Integration: ensures model string persistence and ordering. Risk: accidental MAC/model duplication in edits.

### `net-eth-names.xml`
Purpose: source XML for model-name coverage.  
Key points: first interface without model defaults to rtl8139 in latest. Risk: implicit defaults can surprise reviewers.

### `net-eth-unmanaged-tap.x86_64-latest.args`
Purpose: validate `managed='no'` tap + vhost path.  
Key points: `-netdev tap ... vhost=true` and virtio-net device. Risk: requires precreated tap/vhost FDs externally.

### `net-eth-unmanaged-tap.x86_64-latest.xml`
Purpose: canonical unmanaged tap ethernet interface.  
Key points: `<target dev='mytap0' managed='no'/>`, virtio model. Risk: launch fails if device absent or ownership wrong.

### `net-eth-unmanaged-tap.xml`
Purpose: source fixture for unmanaged tap behavior.  
Key points: keeps target+managed flag explicit. Risk: operationally brittle outside controlled test harness.

### `net-eth.x86_64-latest.args`
Purpose: baseline ethernet tap interface generation.  
Key points: single rtl8139 via tap netdev and ifup script semantics. Risk: baseline used by many tests; drift causes broad breakage.

### `net-eth.x86_64-latest.xml`
Purpose: canonical baseline ethernet XML.  
Key points: script `/etc/qemu-ifup`, rtl8139 model, full PCI addressing. Risk: default script path assumptions may not hold on all distros.

### `net-eth.xml`
Purpose: compact baseline ethernet input.  
Key points: minimal but explicit MAC/script/model. Risk: controller defaults injected in canonical output.

### `net-hostdev-bootorder.x86_64-latest.args`
Purpose: hostdev NIC with explicit boot ordering vs disk.  
Key points: `vfio-pci ... bootindex=1` and disk bootindex=2. Risk: boot order conflicts if firmware/device support differs.

### `net-hostdev-bootorder.x86_64-latest.xml`
Purpose: canonical hostdev interface boot-order fixture.  
Key points: `<interface type='hostdev'>` with `<boot order='1'/>`. Integration: maps interface boot tags to vfio bootindex. Risk: uncommon but critical for PXE-on-hostdev flows.

### `net-hostdev-bootorder.xml`
Purpose: source XML for hostdev boot priority behavior.  
Key points: disk and hostdev both include boot order. Risk: ordering semantics depend on firmware implementation.

### `net-hostdev-fail.x86_64-latest.err`
Purpose: expected validation error for illegal hostdev tap backend.  
Key points: hostdev NIC cannot use custom tap path. Risk: strict schema/capability gate; message text pinned.

### `net-hostdev-fail.x86_64-latest.xml`
Purpose: canonical invalid XML snapshot for failure path.  
Key points: hostdev + `backend tap='/dev/mytap'` + virtio model. Risk: multiple invalid extras could hide primary failure reason.

### `net-hostdev-fail.xml`
Purpose: source invalid fixture with additional unsupported knobs.  
Key points: includes filterref/queues/backend tap on hostdev interface. Risk: good for rejection coverage; bad as feature reference.

### `net-hostdev-multidomain.x86_64-latest.args`
Purpose: ensure nonzero PCI domain hostdev maps to vfio host string.  
Key points: `host":"2424:21:1c.6"`. Risk: domain formatting bugs can bind wrong hardware.

### `net-hostdev-multidomain.x86_64-latest.xml`
Purpose: canonical multidomain hostdev interface with VLAN/802.1Qbg.  
Key points: domain `0x2424`, virtualport params retained. Risk: high sensitivity to PCI address parsing.

### `net-hostdev-multidomain.xml`
Purpose: source fixture for multidomain PCI address parsing.  
Key points: same hostdev metadata in compact form. Risk: easy confusion between hostdev address vs guest PCI address.

### `net-hostdev-vfio-multidomain.x86_64-latest.args`
Purpose: vfio variant of multidomain parsing case.  
Key points: `host":"0021:de:1f.1"` in CLI. Risk: leading-zero formatting consistency is critical.

### `net-hostdev-vfio-multidomain.x86_64-latest.xml`
Purpose: canonical XML for vfio multidomain hostdev NIC.  
Key points: PCI domain `0x0021`, VLAN+virtualport retained. Risk: hex normalization differences can cause false diffs.

### `net-hostdev-vfio-multidomain.xml`
Purpose: source multidomain vfio hostdev fixture.  
Key points: compact hostdev with 802.1Qbg metadata. Risk: same as above; parser must preserve domain width correctly.

### `net-hostdev-vfio.x86_64-latest.args`
Purpose: baseline vfio hostdev NIC mapping.  
Key points: `vfio-pci host=0000:06:12.1`. Risk: hardware binding/environment prerequisites outside XML scope.

### `net-hostdev-vfio.x86_64-latest.xml`
Purpose: canonical hostdev vfio interface with VLAN/virtualport/model.  
Key points: managed yes, PCI source address, guest PCI placement. Risk: model setting on hostdev may not affect real hardware behavior.

### `net-hostdev-vfio.xml`
Purpose: source baseline vfio hostdev fixture.  
Key points: same semantic fields with fewer defaults. Risk: tests parse/format, not host VFIO viability.

### `net-hostdev.x86_64-latest.args`
Purpose: another baseline hostdev interface case (domain 0000:03:07.1).  
Key points: vfio-pci device plus standard disk/USB/audio scaffolding. Risk: overlaps with vfio fixture; duplication can confuse maintenance.

### `net-hostdev.x86_64-latest.xml`
Purpose: canonical hostdev interface expected output.  
Key points: VLAN tag 42 and 802.1Qbg parameters. Integration: generic hostdev translation coverage. Risk: virtualport params are easy to regress.

### `net-hostdev.xml`
Purpose: source hostdev fixture in minimal form.  
Key points: managed hostdev + VLAN + virtualport + rtl8139 model. Risk: model on hostdev remains a nuanced semantic area.

### `net-isolated-port.x86_64-latest.args`
Purpose: q35 topology test for isolated network port attribute.  
Key points: root-ports, virtio-net on dedicated port, watchdog/qxl, `port isolated` represented in XML. Risk: isolation may depend on network backend support.

### `net-isolated-port.x86_64-latest.xml`
Purpose: canonical q35 XML with `<port isolated='yes'/>`.  
Key points: PCIe root-port fanout, sata disk, virtio network isolated port. Risk: complex topology increases chance of unrelated diff noise.

### `net-isolated-port.xml`
Purpose: compact source for isolated port networking.  
Key points: only essential network/video/pcie elements declared. Risk: implicit defaults in latest output are substantial.

### `net-linkstate.x86_64-latest.args`
Purpose: verify link up/down XML accepted while CLI unchanged for user-net.  
Key points: two user netdevs and virtio-net devices. Risk: link state may be applied via monitor/runtime not obvious in launch args.

### `net-linkstate.x86_64-latest.xml`
Purpose: canonical XML preserving per-interface `<link state='...'>`.  
Key points: one `up`, one `down`. Integration: parse/format fidelity test. Risk: runtime effect backend-dependent.

### `net-linkstate.xml`
Purpose: source link-state fixture.  
Key points: minimal user interfaces with explicit link states. Risk: semantics easy to misunderstand as static-only metadata.

### `net-many-models.x86_64-latest.args`
Purpose: model-string coverage across many NIC emulations.  
Key points: includes unknown model `idontexist`, vmxnet3, netfront, virtio, ne2k_pci, pcnet. Risk: unsupported model should be preserved/tested without early rejection.

### `net-many-models.x86_64-latest.xml`
Purpose: canonicalized model list (including case-normalized virtio).  
Key points: USB controller model none, explicit pci placements. Risk: normalization of model names can mask input-case bugs.

### `net-many-models.xml`
Purpose: source NIC model matrix, incl. case-insensitive `ViRtIo`.  
Key points: explicitly tests parser model compare behavior. Risk: duplicate MACs across interfaces intentionally unrealistic.

### `net-mcast.x86_64-latest.args`
Purpose: multicast socket networking mapping test.  
Key points: `-netdev socket,mcast=192.0.0.1:5558`. Risk: multicast availability/environment not validated here.

### `net-mcast.x86_64-latest.xml`
Purpose: canonical `interface type='mcast'` representation.  
Key points: source address+port, rtl8139 model. Risk: easily confused with server/client socket types.

### `net-mcast.xml`
Purpose: source multicast interface fixture.  
Key points: minimal mcast + MAC. Risk: backend semantics are platform/network dependent.

### `net-midonet.x86_64-latest.args`
Purpose: bridge interface with Midonet virtualport metadata.  
Key points: tap/vhost netdev plus virtio model. Risk: virtualport data may be ignored without matching integration.

### `net-midonet.x86_64-latest.xml`
Purpose: canonical bridge+`virtualport type='midonet'` XML.  
Key points: interfaceid parameter retained. Integration: SDN plugin metadata preservation test. Risk: integration correctness depends on external networking stack.

### `net-midonet.xml`
Purpose: source midonet fixture.  
Key points: bridge source `midonet`, virtio model, virtualport parameter. Risk: no runtime validation of midonet daemon interaction.

### `net-mtu.x86_64-latest.args`
Purpose: verify MTU and sndbuf mapping for virtio NICs.  
Key points: `host_mtu` on device; second netdev includes `sndbuf`. Risk: mismatch between XML `<mtu>` and backend capability.

### `net-mtu.x86_64-latest.xml`
Purpose: canonical XML with per-interface `<mtu>` and `<tune><sndbuf>`.  
Key points: first NIC MTU 1500, second MTU 9000 + sndbuf 1600. Risk: jumbo MTU may fail on host path though config parses.

### `net-mtu.xml`
Purpose: source MTU/tune fixture.  
Key points: near-canonical already; good regression anchor. Risk: small numeric changes have big operational impact.

### `net-openvswitch.x86_64-latest.args`
Purpose: OVS network source/virtualport/vlan translation scenario.  
Key points: tap netdev used; OVS semantics encoded in XML metadata. Risk: launch args don’t expose all OVS semantics directly.

### `net-openvswitch.x86_64-latest.xml`
Purpose: canonical OVS interface with trunk tags and profile.  
Key points: `<vlan trunk='yes'>` tags 42/48/456 and virtualport params. Risk: trunk/tag handling correctness depends on bridge integration layer.

### `net-openvswitch.xml`
Purpose: source OVS fixture.  
Key points: network source token includes `openvswitch-net;plug-bridge-basic`. Risk: semicolon-encoded network names are parser-sensitive.

### `net-server.x86_64-latest.args`
Purpose: server socket network interface mapping.  
Key points: `-netdev socket,listen=192.168.0.1:5558`. Risk: bind failures are runtime/env, not schema-level.

### `net-server.x86_64-latest.xml`
Purpose: canonical `interface type='server'` XML.  
Key points: source address/port retained with rtl8139 model. Risk: overlapping semantics with client/mcast/udp cases.

### `net-server.xml`
Purpose: source server-socket fixture.  
Key points: minimal server endpoint declaration. Risk: absent model in source can hide default changes.

### `net-udp.x86_64-latest.args`
Purpose: UDP socket mode mapping coverage.  
Key points: `udp=remote` plus `localaddr=` fields in netdev. Risk: asymmetric local/remote errors easy in formatting.

### `net-udp.x86_64-latest.xml`
Purpose: canonical `interface type='udp'` with nested local source.  
Key points: `<source ...><local .../></source>`. Risk: nested structure can be lost in round-trip if parser is weak.

### `net-udp.xml`
Purpose: source UDP interface fixture.  
Key points: explicit remote + local endpoint pair. Risk: ambiguous if address families differ (not shown here).

### `net-usb.x86_64-latest.args`
Purpose: USB network adapter mapping test.  
Key points: xHCI controller and `usb-net` device on USB bus. Risk: USB NIC model support depends on QEMU build.

### `net-usb.x86_64-latest.xml`
Purpose: canonical XML for user-mode USB NIC.  
Key points: `<model type='usb-net'/>`, qemu-xhci ports=1. Risk: uncommon deployment path, potential low test coverage elsewhere.

### `net-usb.xml`
Purpose: source USB NIC fixture.  
Key points: compact XML with mixed quote styles. Risk: formatting noise may distract from semantic changes.

### `net-user-addr.x86_64-latest.args`
Purpose: user-mode stack with explicit IPv4/IPv6 subnet config.  
Key points: `-netdev user,net=...,ipv6-prefix=...,ipv6-prefixlen=64`. Risk: prefix vs host-address semantics easy to misinterpret.

### `net-user-addr.x86_64-latest.xml`
Purpose: canonical user interface IP declaration.  
Key points: two `<ip>` entries (v4/v6) on user interface. Risk: expresses network prefixes, not guest static IP assignment.

### `net-user-addr.xml`
Purpose: source fixture for user-net address fields.  
Key points: already close to canonical form. Risk: potential confusion for operators expecting DHCP-style config.

### `net-user-passt.x86_64-7.2.0.args`
Purpose: old-machine variant of passt backend (stream netdev, no reconnect-ms).  
Key points: `-machine pc-i440fx-7.2`, `-netdev type=stream` to passt socket. Risk: version-specific differences must stay isolated.

### `net-user-passt.x86_64-7.2.0.passt0.args`
Purpose: expected external `passt` process invocation for one interface.  
Key points: interface/hostname/FQDN/IPs/routes + tcp/udp forward ranges and excludes. Risk: CLI quoting/grammar for port ranges is fragile.

### `net-user-passt.x86_64-7.2.0.xml`
Purpose: canonical XML for user+passt backend on 7.2 machine.  
Key points: `<backend type='passt' ...>`, rich `<portForward>` rules. Risk: large rule-set increases parser edge cases.

### `net-user-passt.x86_64-latest.args`
Purpose: latest passt user-mode QEMU invocation with reconnect support.  
Key points: stream netdev includes `reconnect-ms=5000`. Risk: reconnect behavior differences across QEMU versions.

### `net-user-passt.x86_64-latest.passt0.args`
Purpose: expected passt helper command for latest case (same functional rule set).  
Key points: one-off socket/pid/interface/log/hostname/fqdn/address/gateway/port forwards. Risk: command ordering/quoting strictness in tests.

### `net-user-passt.x86_64-latest.xml`
Purpose: canonical latest XML for user+passt backend.  
Key points: identical logical rules to 7.2 fixture, canonical machine-independent form. Risk: dual fixtures can drift semantically.

### `net-user-passt.xml`
Purpose: source XML for user passt backend.  
Key points: rich port forward and backend metadata. Risk: very dense; hard to isolate failures quickly.

### `net-user-slirp-portforward.x86_64-latest.err`
Purpose: expected rejection of `<portForward>` with non-passt user backend.  
Key points: explicit rule: only passt backend (or vhostuser+passt path). Risk: prevents silently ignored port-forward configs.

### `net-user-slirp-portforward.xml`
Purpose: invalid source XML to test above validation.  
Key points: user interface + portForward but no passt backend. Risk: minimal fixture keeps failure attribution clear.

### `net-user.x86_64-latest.args`
Purpose: baseline user-mode networking (slirp) CLI emission.  
Key points: `-netdev {"type":"user"}` with rtl8139. Risk: baseline relied on by many derived fixtures.

### `net-user.x86_64-latest.xml`
Purpose: canonical user-mode interface XML.  
Key points: one user NIC with model/PCI defaults expanded. Risk: any default change propagates widely.

### `net-user.xml`
Purpose: compact source for plain user networking.  
Key points: simple MAC+model on user interface. Risk: easy to overlook if broken because output looks trivial.

### `net-vdpa-multiqueue.x86_64-latest.args`
Purpose: validate vDPA interface with multiqueue.  
Key points: `-netdev vhost-vdpa ... queues=2`, virtio-net `mq=true vectors=6`. Risk: queue/vector math must stay consistent.

### `net-vdpa-multiqueue.x86_64-latest.xml`
Purpose: canonical XML for vDPA multiqueue.  
Key points: `<interface type='vdpa'>`, `<driver queues='2'/>`. Risk: requires kernel/device support; parse-only fixture may pass while runtime fails.

### `net-vdpa-multiqueue.xml`
Purpose: source XML for vDPA queue count mapping.  
Key points: explicit `/dev/vhost-vdpa-0` and queues=2. Risk: device path environment-specific.

### `net-vdpa.x86_64-latest.args`
Purpose: baseline single-queue vDPA mapping.  
Key points: `add-fd` plus `-netdev vhost-vdpa` without queue count. Risk: fdset plumbing errors are easy and severe.

### `net-vdpa.x86_64-latest.xml`
Purpose: canonical vDPA interface without explicit queues.  
Key points: virtio model + source dev mapping. Risk: implicit queue defaults may vary by implementation.

### `net-vdpa.xml`
Purpose: compact source vDPA fixture.  
Key points: minimal vdpa interface. Risk: missing explicit model in source can hide normalization drift.

### `net-vhostuser-fail.x86_64-latest.err`
Purpose: expected validation error for illegal custom tap backend on vhostuser.  
Key points: same prohibition pattern as hostdev fail case. Risk: keeps unsupported combinations from silently launching.

### `net-vhostuser-fail.x86_64-latest.xml`
Purpose: canonical invalid vhostuser fixture for fail-path assertion.  
Key points: shared memory present, but backend tap makes config invalid. Risk: multiple options may complicate debugging if message changes.

### `net-vhostuser-fail.xml`
Purpose: source invalid vhostuser config.  
Key points: includes filterref + queues + backend tap. Risk: useful for broad rejection coverage; not a valid template.

### `net-vhostuser-multiq.x86_64-latest.args`
Purpose: multi-interface vhost-user matrix incl reconnect and multiqueue.  
Key points: socket server/client, reconnect-ms variants, one interface queues=4 mapped to mq/vectors. Risk: high combinatorial complexity.

### `net-vhostuser-multiq.x86_64-latest.xml`
Purpose: canonical vhostuser matrix XML.  
Key points: source modes (server/client), reconnect on/off, mixed server socket NIC. Risk: subtle reconnect timeout semantics can regress.

### `net-vhostuser-multiq.xml`
Purpose: source vhostuser matrix in compact form.  
Key points: demonstrates all mode/reconnect combinations. Risk: fixture breadth makes targeted failures harder to localize.

### `net-vhostuser-passt-no-shmem.x86_64-latest.err`
Purpose: expected validation error requiring shared memory for vhostuser/passt.  
Key points: rejects interface without `<memoryBacking><access mode='shared'/>`. Risk: critical guardrail; otherwise runtime failure is likely.

### `net-vhostuser-passt-no-shmem.xml`
Purpose: invalid source XML for vhostuser passt without shared memory.  
Key points: includes three passt-backed vhostuser interfaces with varied options. Risk: multiple interfaces can hide first-failure source.

### `net-vhostuser-passt.x86_64-latest.args`
Purpose: expected QEMU CLI for vhostuser+passt with shared memory.  
Key points: memory-backend-file share=true, three vhost-user chardev/netdev pairs with reconnect-ms. Risk: socket lifecycle coordination is fragile.

### `net-vhostuser-passt.x86_64-latest.passt0.args`
Purpose: passt helper command for first vhostuser passt NIC (full options).  
Key points: `--vhost-user`, interface/IP/routes/forwards, IPv6 gateway route. Risk: parser/serializer for range expressions is high risk.

### `net-vhostuser-passt.x86_64-latest.passt1.args`
Purpose: passt helper for minimal second NIC.  
Key points: only socket/pid with vhost-user one-off. Risk: validates defaults when optional fields absent.

### `net-vhostuser-passt.x86_64-latest.passt2.args`
Purpose: passt helper for third NIC with only interface binding.  
Key points: `--interface eth43` plus socket/pid. Risk: confirms per-interface passt process synthesis.

### `net-vhostuser-passt.x86_64-latest.xml`
Purpose: canonical valid vhostuser+passt multi-interface XML.  
Key points: shared memory required, rich portForward on first NIC, plain passt on others. Risk: largest network fixture here; regression surface is broad.

### `net-vhostuser-passt.xml`
Purpose: source XML for vhostuser passt scenario.  
Key points: near-canonical full definition. Risk: ordering of ip/route/source may differ but semantics should persist.

### `net-vhostuser.x86_64-latest.args`
Purpose: baseline vhostuser (non-passt) mapping with shared memory.  
Key points: two vhost-user unix sockets and one regular server socket NIC. Risk: shared memory dependency easy to forget.

### `net-vhostuser.x86_64-latest.xml`
Purpose: canonical baseline vhostuser XML.  
Key points: server/client modes by socket source mode. Integration: foundational fixture for vhostuser parsing. Risk: socket mode inversion bugs are common.

### `net-vhostuser.xml`
Purpose: source baseline vhostuser fixture.  
Key points: mixed vhostuser+server interface definitions. Risk: resembles multiq fixture; accidental duplication drift possible.

### `net-virtio-ccw.s390x-latest.args`
Purpose: s390x virtio-ccw address mapping test.  
Key points: `qemu-system-s390x`, `virtio-net-ccw`, explicit `devno` for NICs and balloon. Risk: ccw address formatting (hex/decimal) easily regresses.

### `net-virtio-ccw.s390x-latest.xml`
Purpose: canonical s390x XML with normalized ccw addresses.  
Key points: `address type='ccw' cssid/ssid/devno` normalized hex, panic model s390 auto-added. Risk: architecture-specific defaults may surprise cross-arch tooling.

### `net-virtio-ccw.xml`
Purpose: source ccw fixture with mixed numeric forms.  
Key points: one NIC explicit ccw `devno='0x0'`, balloon address in decimal. Risk: tests normalization correctness across numeric bases.

### `net-virtio-device.x86_64-latest.args`
Purpose: virtio NIC device-property mapping for tx mode.  
Key points: CLI uses `virtio-net-pci,tx="bh"` for XML `txmode='iothread'`. Risk: semantic mapping between libvirt and QEMU names can break silently.

### `net-virtio-device.x86_64-latest.xml`
Purpose: canonical XML showing `<driver txmode='iothread'/>`.  
Key points: virtio user NIC plus standard device set. Risk: txmode behavior is performance-sensitive.

### `net-virtio-device.xml`
Purpose: source fixture for txmode translation.  
Key points: minimal virtio driver subsection. Risk: no explicit CPU/model in source means extra canonical noise.

### `net-virtio-disable-offloads.x86_64-latest.args`
Purpose: verify host/guest offload disable flags map to virtio-net booleans.  
Key points: `csum/gso/tso/ufo/...=false` on device. Risk: offload flags affect performance and checksum behavior significantly.

### `net-virtio-disable-offloads.x86_64-latest.xml`
Purpose: canonical XML with `<driver><host ... off/><guest ... off/></driver>`.  
Key points: complete host+guest offload matrix captured. Risk: partial flag loss can be hard to detect without this fixture.

### `net-virtio-disable-offloads.xml`
Purpose: source offload-disable fixture.  
Key points: same host/guest offload fields in compact form. Risk: typo in one attribute changes resulting CLI materially.

### `net-virtio-netdev.x86_64-latest.args`
Purpose: baseline virtio model from standard interface path.  
Key points: user netdev + virtio-net-pci device generation. Risk: near-duplicate with `net-virtio-device`; maintainers may conflate intent.

### `net-virtio-netdev.x86_64-latest.xml`
Purpose: canonical XML for simple virtio user NIC.  
Key points: full controller expansion and PCI address assignment. Risk: memory value differs from many peers (`219100`) and can trigger noisy diffs.

### `net-virtio-netdev.xml`
Purpose: compact source for basic virtio interface generation.  
Key points: intentionally omits many explicit controllers/addresses. Risk: canonical output changes if default topology logic changes.

### `net-virtio-network-portgroup.x86_64-latest.args`
Purpose: network+portgroup resolution across three interfaces (virtio/rtl8139).  
Key points: one vhost tap for virtio, two tap interfaces for rtl8139. Risk: portgroup/virtualport metadata mostly external to QEMU args.

### `net-virtio-network-portgroup.x86_64-latest.xml`
Purpose: canonical XML preserving portgroup, trustGuestRxFilters, VLAN, and virtualport variants.  
Key points: mixed 802.1Qbg/default/802.1Qbh parameter sets. Risk: many policy fields with no direct CLI projection; regression may be subtle.

### `net-virtio-network-portgroup.xml`
Purpose: source fixture for network portgroup inheritance and overrides.  
Key points: includes `portid` hints that canonical output may resolve differently. Risk: behavior depends on network definition lookup in test harness.

### `net-virtio-rss.x86_64-latest.args`
Purpose: RSS and RSS hash reporting feature mapping for virtio NICs.  
Key points: first NIC `rss=true`, second `hash=true`, third `rss=false,hash=true`. Risk: option naming changed across QEMU versions; compatibility-sensitive.

### `net-virtio-rss.x86_64-latest.xml`
Purpose: canonical XML for RSS driver flags per interface.  
Key points: `<driver rss='on'/>`, `<driver rss_hash_report='on'/>`, and mixed off/on case. Risk: architecture line (`arch='i686'` with x86_64 emulator) is unusual and worth double-check in broader suite context.

