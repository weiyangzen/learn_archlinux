# Research: sources/virtualization-containers/libvirt/docs/formatnetworkport.rst

Source group: `group-029536-f303011cca5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/docs/formatdomaincaps.rst`
- Purpose: Defines the `domainCapabilities` XML returned by `virConnectGetDomainCapabilities` (since 1.2.7) so management layers can discover hypervisor-specific domain options before generating domain XML.
- Important symbols/config: Root fields `path/domain/machine/arch`, global capability flags (`vcpu`, `iothread`, `memoryBacking`), device capability blocks (`devices/* supported='yes|no'` + `<enum>` values), and feature blocks (`features/*`, including `gic`, `sev`, `sgx`, `hyperv`, `launchSecurity`).
- Important versioned additions: Firmware autoselection/feature tuning (`firmwareFeatures`, `varstore`, `iommufd`) and CPU metadata (`blockers`, `deprecated`, `vendor`, `canonical`, migratable enums) include many `since` gates that matter for compatibility logic.
- Dependencies: Tightly linked to domain XML schema docs (`formatdomain.html`) and runtime hypervisor+host state (QEMU version, machine type, firmware inventory, CPU model exposure, passthrough backend support).
- Integration role: Primary runtime capability contract for orchestrators/schedulers to choose valid CPU, firmware, device, and security combinations per host+hypervisor.
- Risks: Treating omitted elements as unsupported (wrong); assuming enum values are portable across hosts; misusing loader details instead of firmware autoselection; ignoring `since` constraints; interpreting Secure Boot support from loader `secure=yes` without checking `firmwareFeatures/enrolledKeys`.
- Study notes: Build parsers around explicit presence/absence + `supported` attributes; cache per `(emulator path, machine, arch, domain type)`; prefer autoselection paths (`<os firmware='...'>`) over hardcoded firmware binaries.

## `sources/virtualization-containers/libvirt/docs/formatnetwork.rst`
- Purpose: Specifies libvirt `network` XML for defining virtual network behavior (bridge creation/use, forwarding mode, DHCP/DNS, QoS, VLAN, portgroups, routing).
- Important symbols/config: Root metadata (`name`, `uuid`, `metadata`, `ipv6`, `trustGuestRxFilters`, `title`, `description`), connectivity (`bridge`, `forward`, `mtu`, `domain`), addressing (`ip`, `dhcp`, `route`, `dns`), and policy features (`bandwidth`, `vlan`, `port isolated`, `portgroup`).
- Forwarding modes: `nat`, `route`, `open`, `bridge`, `private`, `vepa`, `passthrough`, `hostdev` have materially different firewalling, host integration, and interface-pool semantics.
- Dependencies: Linux bridge/macvtap/Open vSwitch/SR-IOV capabilities, firewalld integration, dnsmasq behavior, optional `systemd-resolved` for `domain register='yes'`, and domain interface XML linkage.
- Integration role: Core network control plane for domains using `interface type='network'`; feeds DNS/DHCP and traffic policy defaults into per-interface runtime config.
- Risks: Misconfigured `forward` mode can overexpose traffic; unsupported QoS/VLAN combinations fail define/start; bridge `macTableManager='libvirt'` can break VLAN/multicast/MAC-change patterns; static routes and gateway assumptions can silently blackhole traffic.
- Study notes: Map features to forward mode support first, then validate precedence rules (`interface` > `portgroup` > `network`) for VLAN/bandwidth/trust settings.

## `sources/virtualization-containers/libvirt/docs/formatnetworkport.rst`
- Purpose: Defines `networkport` XML (since 5.5.0) representing a concrete attachment record between a VM NIC and a virtual network.
- Important symbols/config: Identity/ownership (`uuid`, `owner uuid/name`, `group`, `mac`), common controls (`bandwidth`, `rxfilters trustGuest`, `port isolated`, `virtualport`), and `plug` variants (`network`, `bridge`, `direct`, `hostdev-pci`).
- Dependencies: Depends on network definitions (portgroups, bridge/direct/hostdev behavior), domain interface models (esp. virtio for `trustGuest` support), Linux bridge/macvtap/VFIO backend capabilities.
- Integration role: Per-port state object used by libvirt networking to track and apply effective policy/attachment details independent of full domain XML.
- Risks: Incorrect `plug` type/attributes lead to broken attachment; `managed='no'` in `hostdev-pci` shifts safety burden to external tooling; invalid MAC (host-reserved prefix rules) can conflict with host-side behavior.
- Study notes: Treat this as the “resolved port contract” layer between abstract network and domain NIC.

## `sources/virtualization-containers/libvirt/docs/formatnode.rst`
- Purpose: Documents node device XML used by `virNodeDevice*` APIs to model host hardware inventory and passthrough-relevant capabilities.
- Important symbols/config: Base fields (`name`, `path`, `parent`, `driver`, `devnode`) plus typed `capability` trees (`pci`, `net`, `scsi_host`, `mdev`, `css`, `vdpa`, `ap_*`, etc.), including nested capability types (`virt_functions`, `mdev_types`, `vpd`).
- Dependencies: Host device managers (udev/sysfs), kernel exposure of IOMMU/SR-IOV/PCIe/VPD/mdev metadata, architecture-specific subsystems (notably s390 CCW/CSS/AP matrix).
- Integration role: Discovery substrate for generating valid `<hostdev>` domain XML, mediated device orchestration, and storage/network pool association.
- Risks: Availability/shape of fields varies by kernel/driver; using stale assumptions about SR-IOV/IOMMU grouping can cause unsafe passthrough; read-only informational fields may be mistaken as configurable.
- Study notes: For passthrough planning, prioritize `iommuGroup`, SR-IOV capability subtrees, and `mdev_types` availability over human-readable names.

## `sources/virtualization-containers/libvirt/docs/formatnwfilter.rst`
- Purpose: Defines network filter XML for mandatory host-side traffic policy on VM interfaces, including reusable filter trees and parameterized anti-spoofing logic.
- Important symbols/config: Root `<filter name chain priority>`, `<filterref>` DAG composition, `<rule action direction priority statematch>`, protocol-specific matcher elements, reserved variables (`MAC`, `IP`, `IPV6`, `DHCPSERVER`, `CTRL_IP_LEARNING`), and chain taxonomy (`root/mac/stp/vlan/arp/rarp/ipv4/ipv6`).
- Dependencies: Linux-only implementation over `ebtables` + `iptables` + `ip6tables` + conntrack modules (e.g., ftp helper), plus interface types (`network`/`bridge`/bridged `ethernet`) and VM lifecycle operations.
- Integration role: Fine-grained per-interface security policy layer; reusable baseline filters like `clean-traffic` are intended building blocks for anti-spoofing and exposure control.
- Risks: Missing referenced filters blocks VM start/hotplug; migration requires equivalent filter trees on target host; VLAN-tagged traffic has protocol-chain caveats; misordered rule priorities or conntrack assumptions can create bypasses or break expected traffic.
- Study notes: Start from predefined filters, then extend with explicit allowlists and terminal drop rules; document variable expectations to avoid runtime instantiation failures.

## `sources/virtualization-containers/libvirt/docs/formatsecret.rst`
- Purpose: Specifies `secret` XML and usage bindings for credentials/passphrases used by libvirt subsystems.
- Important symbols/config: Top-level attributes `ephemeral` and `private`, identity (`uuid`, `description`), and usage typing (`volume`, `ceph`, `iscsi`, `tls`, `vtpm`) with per-type selector element (`volume`, `name`, `target`).
- Dependencies: Consumed by domain/storage XML (`disk auth`, storage pool auth, LUKS encryption, TLS key passphrases, vTPM state encryption) and secret APIs/virsh commands (`secret-define`, `secret-set-value`).
- Integration role: Central credential indirection mechanism so domain/storage definitions reference secret IDs/usages rather than embedding plaintext credentials.
- Risks: Insecure/deprecated CLI argument method can leak secrets via process listing; wrong usage/type mapping breaks auth at runtime; misunderstanding `private`/`ephemeral` semantics can violate security or persistence expectations.
- Study notes: Prefer interactive or file-based `secret-set-value --plain`; track lifecycle of per-resource secrets (especially per-volume LUKS secrets) to avoid orphaned credentials.

## `sources/virtualization-containers/libvirt/docs/formatsnapshot.rst`
- Purpose: Defines `domainsnapshot` XML for disk-only, memory-only (via save/managedsave APIs), and full-system snapshots managed by libvirt snapshot APIs.
- Important symbols/config: Snapshot metadata (`name`, `description`, `creationTime`, `state`, `parent`), memory handling (`memory snapshot='no|internal|external' file=...`), and per-disk snapshot policy (`disks/disk name snapshot type source driver`).
- Notable semantics: External snapshot rewires active disk to new delta image; `manual` disk snapshot mode (since 8.2.0) pauses/deactivates storage for out-of-hypervisor snapshots; `snapshotDeleteInProgress` marks incomplete/unsafe metadata state.
- Dependencies: Hypervisor support differences (qemu vs others), storage backend format capabilities (internal vs external), domain XML disk definitions/security labels, and snapshot tree metadata consistency.
- Integration role: Recovery/versioning mechanism integrated with domain lifecycle (`virDomainSnapshotCreateXML`, `virDomainRevertToSnapshot`) and storage chain management.
- Risks: Crash-consistency on running guests unless coordinated externally; memory snapshot without disk consistency can corrupt on restore; tampering with redefine metadata or deletion-in-progress markers can cause image-chain corruption.
- Study notes: Treat snapshot metadata and disk chain state as a single consistency unit; for external snapshots, explicitly manage file naming/driver type and verify post-snapshot domain XML rewrites.

