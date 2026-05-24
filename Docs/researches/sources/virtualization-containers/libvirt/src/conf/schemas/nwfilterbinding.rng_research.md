# Research: sources/virtualization-containers/libvirt/src/conf/schemas/nwfilterbinding.rng

Source group: `group-029597-df8c0742df57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/conf/schemas/interface.rng`
- **Purpose:** RELAX NG schema for host interface XML (`<interface>`), covering `ethernet`, `bridge`, `bond`, and `vlan`.
- **Important symbols/config:** `start v:serial="4"` schema versioning; reusable blocks (`basic-ethernet-content`, `bond-element`, `interface-addressing`); `v:since` gates for backward-compatible evolution.
- **Dependencies:** Includes `basictypes.rng`; relies on shared scalar/type refs (`deviceName`, `macAddr`, `virYesNo`, IP/prefix types).
- **Integration role:** Validates interface XML consumed by libvirt networking/interface management APIs and virsh flows.
- **Risks:** Multiple `FIXME` notes (VLAN model, ethtool options, richer bond/bridge/DHCP/route knobs) indicate schema/feature gaps; permissive optionality can allow semantically weak configs.
- **Study notes:** Track how `bare-*` subinterfaces are embedded under bridge/bond; compare with runtime capability checks in parser/driver code.

## `sources/virtualization-containers/libvirt/src/conf/schemas/meson.build`
- **Purpose:** Build/install manifest for schema files.
- **Important symbols/config:** `schema_files` list is authoritative packaging set; `install_data(..., install_dir: pkgdatadir / 'schemas')`.
- **Dependencies:** Meson build system.
- **Integration role:** Ensures shipped libvirt installs all schema artifacts used for validation.
- **Risks:** Missing new schema from this list causes runtime/schema drift despite source presence.
- **Study notes:** When adding schema files, update this list and verify install path consumers.

## `sources/virtualization-containers/libvirt/src/conf/schemas/network.rng`
- **Purpose:** Schema for libvirt virtual network XML (`<network>`).
- **Important symbols/config:** Large `interleave` model for name/bridge/forward/portgroup/DNS/IP/DHCP/routes/extensions; supports forwarding modes (`nat`, `route`, `bridge`, `hostdev`, etc.) and namespaced `dnsmasq` options.
- **Dependencies:** Includes `basictypes.rng` and `networkcommon.rng`.
- **Integration role:** Core validator for network definitions used by virtual network driver.
- **Risks:** High optionality and combinatorial branches can validate configs that still fail operationally; mixed IPv4/IPv6/DHCP/forward interactions are complexity hotspots.
- **Study notes:** Map schema branches to actual driver behavior for each `forward@mode`.

## `sources/virtualization-containers/libvirt/src/conf/schemas/networkcommon.rng`
- **Purpose:** Shared network schema fragments reused across network-related grammars.
- **Important symbols/config:** `virtualPortProfile`, `bandwidth`, `vlan`, `route`, `macTableManager`, `mtu`, `portOptions`, protocol/port/address-family scalar types.
- **Dependencies:** Consumed by `network.rng` and `networkport.rng`; uses basic types from includers.
- **Integration role:** Centralizes reusable constraints and keeps network schemas consistent.
- **Risks:** Shared definitions create wide blast radius for behavior changes.
- **Study notes:** Verify consumers when modifying `vlan`, `bandwidth`, or `route` semantics.

## `sources/virtualization-containers/libvirt/src/conf/schemas/networkport.rng`
- **Purpose:** Schema for standalone network port objects (`<networkport>`).
- **Important symbols/config:** Required `uuid`, `owner`, `mac`; optional `group`, RX filter trust, virtualport profile, QoS/VLAN/port options, and `plug` mode (`network`, `bridge`, `direct`, `hostdev-pci`).
- **Dependencies:** Includes `basictypes.rng`, `networkcommon.rng`.
- **Integration role:** Validates network port allocations/bindings separate from full network definitions.
- **Risks:** Plug-mode-specific attributes are strict; mis-specified combinations likely schema-rejected.
- **Study notes:** Compare `plug` semantics with domain interface attachment paths.

## `sources/virtualization-containers/libvirt/src/conf/schemas/nodedev.rng`
- **Purpose:** Schema for host node device inventory XML (`<device>` with many `<capability>` variants).
- **Important symbols/config:** Extensive capability taxonomy (PCI/USB/net/SCSI/storage/DRM/mdev/ccw/css/vDPA/AP/VPD); nested capability elements and typed attributes.
- **Dependencies:** Includes `basictypes.rng`; many internal type defs in-file.
- **Integration role:** Contracts for node device introspection, enumeration, and mediated-device workflows.
- **Risks:** Very large surface area increases maintenance risk; regex/type constraints may lag kernel/device reality.
- **Study notes:** Focus first on frequently used caps (`pci`, `net`, `scsi_host`, `mdev_types`) before niche architectures.

## `sources/virtualization-containers/libvirt/src/conf/schemas/nwfilter.rng`
- **Purpose:** Schema for nwfilter rule language (`<filter>`, `<rule>`, `<filterref>`).
- **Important symbols/config:** Protocol-specific rule elements (`ip`, `tcp`, `ipv6`, `icmpv6`, etc.); rule attrs (`action`, `direction`, `priority`, `statematch`); variable substitution via `$name[...]`.
- **Dependencies:** Includes `basictypes.rng` and `nwfilter_params.rng`.
- **Integration role:** Validates firewall-style filtering policies attached to virtual NICs.
- **Risks:** Complex regex/type rules and many optional attrs can be error-prone; semantic correctness still depends on backend translation (iptables/ebtables/nft path).
- **Study notes:** Review common attribute blocks (`common-ip-*`, `common-port-*`) to understand reuse and protocol parity.

## `sources/virtualization-containers/libvirt/src/conf/schemas/nwfilter_params.rng`
- **Purpose:** Shared parameter schema for `<filterref>`.
- **Important symbols/config:** `filterref-node-attributes` with `filter` NCName and repeated `<parameter name=... value=...>`.
- **Dependencies:** Included by `nwfilter.rng` and `nwfilterbinding.rng`.
- **Integration role:** Defines substitution parameter contract for filter templates.
- **Risks:** Tight value regex (`[a-zA-Z0-9_\.:]+`) may exclude legitimate values needing broader character support.
- **Study notes:** Check whether runtime accepts broader chars than schema allows.

## `sources/virtualization-containers/libvirt/src/conf/schemas/nwfilterbinding.rng`
- **Purpose:** Schema for binding a filter to a concrete interface context.
- **Important symbols/config:** `<filterbinding>` requires `owner` (name+uuid), `portdev`, `mac`, `filterref`; optional `linkdev`.
- **Dependencies:** Includes `basictypes.rng`, `nwfilter_params.rng`.
- **Integration role:** Connects abstract filter definitions to specific port devices.
- **Risks:** Minimal structure means operational failures depend on external object existence/consistency (owner UUID, device names).
- **Study notes:** Cross-check with networkport/domain interface lifecycles.

## `sources/virtualization-containers/libvirt/src/conf/schemas/privatedata.rng`
- **Purpose:** Scaffold for private/internal XML extension points.
- **Important symbols/config:** `privateDataStorageSource` and `privateDataDeviceDisk` default to `<privateData><notAllowed/></privateData>`; intended override via `combine="choice"`.
- **Dependencies:** None beyond RNG mechanics.
- **Integration role:** Safe placeholder so public schemas reject private payload unless explicitly extended internally.
- **Risks:** Misconfigured overrides can accidentally expose/accept unintended private XML.
- **Study notes:** Trace which internal schemas actually override these hooks.

## `sources/virtualization-containers/libvirt/src/conf/schemas/secret.rng`
- **Purpose:** Schema for secret metadata XML.
- **Important symbols/config:** `<secret>` attrs `ephemeral`/`private`; optional `uuid`, `description`, and typed `<usage>` (`volume`, `ceph`, `iscsi`, `tls`, `vtpm`).
- **Dependencies:** Includes `basictypes.rng`.
- **Integration role:** Validates secret definitions used by storage/network/auth components.
- **Risks:** Usage type taxonomy is fixed; adding backends requires schema extension and compatibility handling.
- **Study notes:** Distinguish metadata schema here from secret value storage APIs.

## `sources/virtualization-containers/libvirt/src/conf/schemas/storagecommon.rng`
- **Purpose:** Shared storage schema building blocks.
- **Important symbols/config:** Encryption (`format`, `engine`, `<secret>`, cipher/ivgen), reconnect/unix socket reservations, storage format enums, permissions, extension hooks (`storageStartupPolicy`, `storageSourceExtra` via `notAllowed`).
- **Dependencies:** Designed to be included with `basictypes.rng`; used by storage pool/volume schemas.
- **Integration role:** Common contract layer reducing duplication across storage grammars.
- **Risks:** Changing shared enums/constraints can break multiple schema consumers.
- **Study notes:** Pay attention to `notAllowed` extension points and encryption secret semantics.

## `sources/virtualization-containers/libvirt/src/conf/schemas/storagepool.rng`
- **Purpose:** Schema for storage pool definitions across many backend types.
- **Important symbols/config:** `<pool type=...>` branches (`dir`, `fs`, `netfs`, `logical`, `iscsi`, `rbd`, `zfs`, etc.); source/target variants; optional namespaced extensions (`mount_opts`, `config_opts`).
- **Dependencies:** Includes `basictypes.rng`, `storagecommon.rng`.
- **Integration role:** Primary validator for pool create/define XML.
- **Risks:** Large type matrix and backend-specific fields are maintenance-heavy; subtle optionality can permit incomplete definitions.
- **Study notes:** Build a backend-to-required-elements table for quick troubleshooting.

## `sources/virtualization-containers/libvirt/src/conf/schemas/storagepoolcaps.rng`
- **Purpose:** Schema for reporting storage pool capability metadata.
- **Important symbols/config:** Repeated `<pool>` with `type`, `supported`, optional `poolOptions`/`volOptions`, enums and default formats.
- **Dependencies:** Includes `basictypes.rng`.
- **Integration role:** Describes what pool/volume options are supported by a host/driver.
- **Risks:** Generic `<text/>` usage is flexible but weakly typed.
- **Study notes:** Treat as capability-report schema, not user pool-definition schema.

## `sources/virtualization-containers/libvirt/src/conf/schemas/storagevol.rng`
- **Purpose:** Schema for storage volume XML (`<volume>`).
- **Important symbols/config:** Optional volume `type`; required `name`, `sizing`, `target`; optional `key`, `source`, `backingStore`; target supports format/permissions/timestamps/encryption/compat/features.
- **Dependencies:** Includes `basictypes.rng`, `storagecommon.rng`.
- **Integration role:** Validates volume create/inspect definitions and metadata.
- **Risks:** Multiple format domains (`formatfile`, `formatdev`, `formatdisk`) can be confusing; schema validity may not guarantee backend compatibility.
- **Study notes:** Compare `sizing` here (`capacity/allocation/physical`) vs pool sizing semantics.

## `sources/virtualization-containers/libvirt/src/conf/schemas/sysinfo.rng`
- **Purpose:** Top-level schema for `<sysinfo>` injection/config.
- **Important symbols/config:** Two modes: `type="smbios"` with grouped SMBIOS sections, or `type="fwcfg"` with repeated fwcfg entries.
- **Dependencies:** Includes `sysinfocommon.rng`.
- **Integration role:** Validates guest-visible firmware/system info configuration.
- **Risks:** Mode split is strict; wrong element set for selected type is invalid.
- **Study notes:** Start with `sysinfocommon.rng` name constraints to understand allowed keys.

## `sources/virtualization-containers/libvirt/src/conf/schemas/sysinfocommon.rng`
- **Purpose:** Shared sysinfo group/type definitions used by sysinfo schemas.
- **Important symbols/config:** Defines allowed `entry@name` vocabularies per SMBIOS section (`bios`, `system`, `baseBoard`, `processor`, `memory`, etc.); fwcfg `entry` supports inline value or file.
- **Dependencies:** Included by `sysinfo.rng`.
- **Integration role:** Normalizes sysinfo key space and value typing.
- **Risks:** Enumerated names can lag platform/vendor needs; invalid keys fail schema even if semantically useful.
- **Study notes:** For extensions/new fields, update these choice lists and check consumer parsing logic.

