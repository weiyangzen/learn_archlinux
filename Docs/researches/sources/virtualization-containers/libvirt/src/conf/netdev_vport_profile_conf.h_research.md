# Research: sources/virtualization-containers/libvirt/src/conf/netdev_vport_profile_conf.h

Source group: `group-029588-ba8fdbf60918`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/conf/domain_nwfilter.c`
- **Purpose:** Builds, creates, and deletes nwfilter bindings for domain NICs.
- **Important symbols/config:** `virNWFilterBindingDefForNet()`, `virDomainConfNWFilterInstantiate()`, `virDomainConfNWFilterTeardown()`, `virDomainConfVMNWFilterTeardown()`, `ignoreExists` behavior.
- **Dependencies:** `virGetConnectNWFilter()`, `virNWFilterBindingLookupByPortDev()`, `virNWFilterBindingCreateXML()`, `virNWFilterBindingDelete()`, `virNWFilterBindingDefFormat()`, hash copy helpers for filter params.
- **Integration role:** Called by domain lifecycle/network plumbing to sync libvirt domain NIC filter config into nwfilter binding objects.
- **Risks:** Existence check is lookup-based (race window before create); teardown ignores delete errors; behavior depends on `ifname` stability and `net->filter` presence.
- **Study notes:** Good place to trace how `<filterref>` + params from domain XML become concrete nwfilter runtime bindings.

## `sources/virtualization-containers/libvirt/src/conf/domain_nwfilter.h`
- **Purpose:** Public conf-layer API for nwfilter binding instantiate/teardown.
- **Important symbols/config:** `virDomainConfNWFilterInstantiate`, `virDomainConfNWFilterTeardown`, `virDomainConfVMNWFilterTeardown`.
- **Dependencies:** Domain network/domain object types from conf layer.
- **Integration role:** Thin contract consumed by drivers/domain orchestration code.
- **Risks:** No behavior documentation in header; callers must understand preconditions (`net->filter`, `ifname`, UUID/name validity).
- **Study notes:** Pair with `.c` for error semantics (`0/-1` only).

## `sources/virtualization-containers/libvirt/src/conf/domain_postparse.c`
- **Purpose:** Post-parse normalization and semantic fixups after XML parse, before final validation/driver use.
- **Important symbols/config:** `virDomainDefPostParse()`, `virDomainDeviceDefPostParseOne()`, device-specific post-parsers (disk/hostdev/input/video/memory/etc.), feature gates via `xmlopt->config.features`.
- **Dependencies:** Heavy on `domain_conf` helpers, `virDomainXMLOption` callbacks, bitmap/hash utilities, architecture macros, UUID/memory helpers.
- **Integration role:** Central pipeline stage that fills defaults, resolves implicit values, assigns addresses/indexes, and applies generic policy before driver-specific callbacks/validation.
- **Risks:** Large mutation surface can hide implicit behavior (bus defaults, auto CID, address assignment, boot defaults); callback return handling (`ret == 1` + `ALLOW_POST_PARSE_FAIL`) is subtle.
- **Study notes:** Read top-level `virDomainDefPostParse()` flow first, then helper families: memory, boot/timer, device defaults, feature enforcement.

## `sources/virtualization-containers/libvirt/src/conf/domain_postparse.h`
- **Purpose:** Exposes post-parse entry points for single device and full domain definitions.
- **Important symbols/config:** `virDomainDeviceDefPostParseOne()`, `virDomainDefPostParse()`.
- **Dependencies:** `domain_conf.h`, `virconftypes.h`.
- **Integration role:** Shared API used by parsers and driver code paths needing normalized defs.
- **Risks:** Caller must pass consistent `parseFlags/xmlopt/parseOpaque`; wrong flags change behavior materially.
- **Study notes:** Interface is minimal; most semantics live in `.c`.

## `sources/virtualization-containers/libvirt/src/conf/domain_validate.c`
- **Purpose:** Global/domain/device validation of parsed domain config, including cross-device and cross-field consistency checks.
- **Important symbols/config:** `virDomainDefValidate()`, `virDomainDeviceDefValidate()`, `virDomainActualNetDefValidate()`, large helper set for disks, memory, IOMMU, OS/firmware, aliases, hostdev, net, input, graphics, TPM, etc.
- **Dependencies:** `domain_conf`, netdev bandwidth validation, cgroup limits, host memory helpers, secret/WWN utilities, XML option callbacks.
- **Integration role:** Final generic gate to reject invalid-but-parseable configurations at define/startup/hotplug boundaries.
- **Risks:** High complexity and broad policy scope; some checks are hypervisor-agnostic assumptions that may drift; ordering matters (post-parse defaults vs validation rules).
- **Study notes:** Start with `virDomainDefValidate()` and `virDomainDeviceDefValidateInternal()` dispatch tables; then deep-dive disk/memory/net validators (largest rule density).

## `sources/virtualization-containers/libvirt/src/conf/domain_validate.h`
- **Purpose:** Public validation API surface for domain/device/network runtime validation helpers.
- **Important symbols/config:** `virDomainDefValidate`, `virDomainDeviceDefValidate`, `virDomainActualNetDefValidate`, `virDomainDeviceValidateAliasForHotplug`, disk/OS helper validators.
- **Dependencies:** `domain_conf.h`, `virconftypes.h`, GLib object includes.
- **Integration role:** Shared header for validation use across conf and driver layers.
- **Risks:** Exposes both full and helper validators; misuse can duplicate or bypass intended validation order.
- **Study notes:** Treat helper APIs (`...SourceLUNValidate`, `...StartupPolicy`) as building blocks for specialized flows.

## `sources/virtualization-containers/libvirt/src/conf/interface_conf.c`
- **Purpose:** Parses/formats host interface XML definitions (ethernet/bridge/bond/vlan), including nested interface trees and protocol config.
- **Important symbols/config:** `virInterfaceDefParseXML/String`, `virInterfaceDefFormat`, per-subtype parsers (`ParseBridge/Bond/Vlan`), protocol parsing (`ipv4/ipv6`, DHCP/autoconf).
- **Dependencies:** libxml XPath helpers (`virXPath*`, `virXMLProp*`), `virBuffer` formatting, interface link helpers.
- **Integration role:** Core conf serializer/deserializer for libvirt interface objects and interface driver interactions.
- **Risks:** Recursive parsing/ownership is intricate; partial-parse cleanup handled manually; one error path returns `0` for invalid STP value in bridge parse (easy to miss in maintenance).
- **Study notes:** Model is strongly XML-driven; track parent type restrictions in `virInterfaceDefParseXML()` to understand legal nested topologies.

## `sources/virtualization-containers/libvirt/src/conf/interface_conf.h`
- **Purpose:** Defines interface config model structs/enums and parse/format/free APIs.
- **Important symbols/config:** `virInterfaceType`, bond monitor/validation enums, `virInterfaceDef` + nested bridge/bond/vlan/protocol/IP structs.
- **Dependencies:** libxml types, device/link defs, enum helpers.
- **Integration role:** Data contract shared by XML parser/formatter and higher-level interface management objects.
- **Risks:** Several fields are plain `int` storing enum-like values; invalid states possible unless parser/validator discipline is kept.
- **Study notes:** Useful schema map before reading parser code.

## `sources/virtualization-containers/libvirt/src/conf/meson.build`
- **Purpose:** Build manifest for `src/conf`; groups source sets and builds `virt_conf` static library.
- **Important symbols/config:** `domain_conf_sources`, `netdev_conf_sources`, `interface_conf_sources`, `virt_conf_lib = static_library('virt_conf', ...)`.
- **Dependencies:** `src_dep`; subdir `schemas`.
- **Integration role:** Wiring point that includes postparse/validate/nwfilter/interface/netdev modules into libvirt conf library.
- **Risks:** Missing file entries silently exclude functionality from build; grouping impacts linkage and maintenance boundaries.
- **Study notes:** Use this file to map module ownership and compilation units quickly.

## `sources/virtualization-containers/libvirt/src/conf/moment_conf.c`
- **Purpose:** Base-class object lifecycle for domain “moment” definitions (snapshot/checkpoint common layer).
- **Important symbols/config:** `virClassForDomainMomentDef()`, `virDomainMomentDefDispose()`, `virDomainMomentDefPostParse()` defaulting `creationTime` and `name`.
- **Dependencies:** libvirt object/class framework (`virClass`, `VIR_ONCE_GLOBAL_INIT`), domain def free helpers.
- **Integration role:** Shared object foundation reused by snapshot/checkpoint subsystems.
- **Risks:** Default name is timestamp string (collision potential under concurrent creation in same second unless handled elsewhere).
- **Study notes:** Small but foundational; mostly object plumbing and default field initialization.

## `sources/virtualization-containers/libvirt/src/conf/moment_conf.h`
- **Purpose:** Declares `virDomainMomentDef` object structure and public class/postparse hooks.
- **Important symbols/config:** fields `name/description/parent_name/creationTime`, `dom`, `inactiveDom`.
- **Dependencies:** `virobject`, `domain_conf` types.
- **Integration role:** Canonical in-memory representation for snapshot/checkpoint shared metadata.
- **Risks:** Dual `dom`/`inactiveDom` semantics require careful caller discipline across online/offline cases.
- **Study notes:** Comments explain intended active/inactive pairing clearly; use as semantics reference.

## `sources/virtualization-containers/libvirt/src/conf/netdev_bandwidth_conf.c`
- **Purpose:** Parses, formats, and validates `<bandwidth>` XML (inbound/outbound rate controls).
- **Important symbols/config:** `virNetDevBandwidthParse()`, `virNetDevBandwidthFormat()`, `virNetDevBandwidthValidate()`, support probes (`virNetDevSupportsBandwidth`, `...SupportsFloor`).
- **Dependencies:** XML property helpers, `virNetDevBandwidth` model, tc-derived limit checks.
- **Integration role:** Reused by domain/network interface configuration and validators.
- **Risks:** Semantic constraints are strict (`peak/burst` require `average`, floor context-sensitive); classID acceptance depends on call context.
- **Study notes:** Keep track of units and limits (`speedLimit`, `sizeLimit`) when debugging overflow/config errors.

## `sources/virtualization-containers/libvirt/src/conf/netdev_bandwidth_conf.h`
- **Purpose:** API declaration for bandwidth parse/format/validate/support checks.
- **Important symbols/config:** `virNetDevBandwidthParse`, `virNetDevBandwidthFormat`, `virNetDevBandwidthValidate`, capability predicates.
- **Dependencies:** bandwidth model, XML, buffers, domain/network enums.
- **Integration role:** Shared utility header across net/device/domain config code.
- **Risks:** Caller-owned memory and optional `class_id` behavior require careful handling.
- **Study notes:** `allowFloor` parameter is key to context-specific parser behavior.

## `sources/virtualization-containers/libvirt/src/conf/netdev_vlan_conf.c`
- **Purpose:** Parses and formats `<vlan>` config including multi-tag trunking and native VLAN mode.
- **Important symbols/config:** `virNetDevVlanParse()`, `virNetDevVlanFormat()`, `virNativeVlanMode` enum mapping.
- **Dependencies:** XML helpers, viralloc, error reporting.
- **Integration role:** Shared VLAN XML codec used by network/interface/domain network definitions.
- **Risks:** Validation is rule-heavy (`trunk='yes'` for multi-tag, native mode uniqueness); malformed combos rejected early.
- **Study notes:** `nTags` drives implied trunk behavior before explicit `trunk` override validation.

## `sources/virtualization-containers/libvirt/src/conf/netdev_vlan_conf.h`
- **Purpose:** VLAN parse/format API declaration.
- **Important symbols/config:** `virNetDevVlanParse`, `virNetDevVlanFormat`.
- **Dependencies:** VLAN struct type, XML and buffer helpers.
- **Integration role:** Small shared interface for VLAN serialization logic.
- **Risks:** No standalone validator export; correctness depends on parser use.
- **Study notes:** Minimal header; behavior details live in `.c`.

## `sources/virtualization-containers/libvirt/src/conf/netdev_vport_profile_conf.c`
- **Purpose:** Parses/formats `<virtualport>` profile definitions and parameters for multiple vport types.
- **Important symbols/config:** `virNetDevVPortProfileParse()`, `virNetDevVPortProfileFormat()`, flags `VIR_VPORT_XML_*`, default UUID generation logic.
- **Dependencies:** `virnetdevvportprofile` helpers (`CheckComplete`, `CheckNoExtras`), XML parsing, UUID utilities.
- **Integration role:** Shared virtual port profile codec used by network/device configs (e.g., OVS/802.1Qbh/Qbg contexts).
- **Risks:** Behavior varies significantly by flags and type; auto-generated IDs can mask missing user input if not requiring all attributes.
- **Study notes:** Distinguish type-specific allowed attributes from “type none” permissive mode when troubleshooting parsing issues.

## `sources/virtualization-containers/libvirt/src/conf/netdev_vport_profile_conf.h`
- **Purpose:** Declares vport profile parser/formatter and parser-mode flags.
- **Important symbols/config:** `virNetDevVPortXMLFlags` (`GENERATE_MISSING_DEFAULTS`, `REQUIRE_ALL_ATTRIBUTES`, `REQUIRE_TYPE`), parse/format prototypes.
- **Dependencies:** vport profile model, XML, buffer helpers.
- **Integration role:** Contract for callers choosing strictness/defaulting strategy during parse.
- **Risks:** Incorrect flag combination can under-validate or over-reject configs.
- **Study notes:** Flags are the main policy lever; audit call sites to understand effective behavior.

