# Research: sources/virtualization-containers/libvirt/src/hyperv/hyperv_network_driver.h

Source group: `group-029605-fd34d44b6891`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/hyperv/hyperv_driver.c`
- **Purpose:** Main libvirt Hyper-V hypervisor driver; implements connection lifecycle, domain lifecycle, device attach, XML conversion, screenshots, block info, snapshots, guest-info, and driver registration.
- **Important symbols/config:** `hypervHypervisorDriver`, `hypervConnectDriver`, `hypervDomainDefParserConfig`, `hypervConnectOpen/Close`, `hypervDomainDefineXMLFlags`, `hypervDomainGetXMLDesc`, `hypervDomainSnapshot*`, `hypervDomainGetGuestInfo`.
- **Dependencies:** Heavy use of `hyperv_wmi.*` helpers/macros (`hypervGetWmiClass`, method invocation), openwsman XML APIs, libvirt domain/network config types, and constants from `hyperv_driver.h` / `hyperv_wmi_classes.h`.
- **Integration role:** Orchestrates translation between libvirt APIs/data structures and Hyper-V WMI/WS-Man objects (`Msvm_*`, `Win32_*`), including multi-step resource creation (controller -> parent device -> logical disk).
- **Risks:** 
  - Large amount of hand-built WQL/object paths; correctness depends on careful escaping and class-version assumptions.
  - Version-conditional behavior (`g_str_has_prefix(priv->version, "6.")`) can drift as host versions evolve.
  - `hypervDomainSendKey()` only populates translated keycodes when input codeset is not Win32, which can produce incorrect key values for Win32 input.
  - `hypervGetProcessorsByName()` checks `processorList` instead of `*processorList` after query (null-result handling likely weak).
  - Uses only basic auth in `hypervInitConnection()` (explicit FIXME).
- **Study notes:** Best learning path is `connectOpen -> hypervInvoke/hypervGetWmiClass -> domainDefineXMLFlags -> attach storage/net/serial -> domainGetXMLDesc` to see full round-trip model mapping.

## FILE: `sources/virtualization-containers/libvirt/src/hyperv/hyperv_driver.h`
- **Purpose:** Hyper-V driver-local constants and public registration declaration.
- **Important symbols/config:** Controller/disk limits (`HYPERV_MAX_*`), VM generation subtype strings (`HYPERV_VM_GEN1/GEN2`), ResourceSubType strings for SCSI/disk/DVD/floppy/network resources, `hypervRegister()`.
- **Dependencies:** Included by core/network driver code to keep subtype strings and topology limits consistent.
- **Integration role:** Central contract for Hyper-V-specific constants used in resource creation/parsing logic.
- **Risks:** Hard-coded limits/subtype literals must match Hyper-V provider expectations.
- **Study notes:** Keep this file open while reading storage/network attach code; most resource-type decisions key off these macros.

## FILE: `sources/virtualization-containers/libvirt/src/hyperv/hyperv_network_driver.c`
- **Purpose:** Implements libvirt network-driver surface for Hyper-V virtual switches.
- **Important symbols/config:** `hypervNetworkDriver`, `hypervConnectListAllNetworks`, `hypervNetworkLookupByUUID/Name`, `hypervNetworkGetXMLDesc`.
- **Dependencies:** Uses `Msvm_VirtualEthernetSwitch` WMI class via `hypervGetWmiClass`; maps to `virNetworkPtr`.
- **Integration role:** Exposes Hyper-V switches as libvirt networks (read/list/lookup semantics only).
- **Risks:** Assumes Hyper-V networks are always active/persistent/autostart; XML emitted is minimal (`forward=none`) and may omit richer switch details.
- **Study notes:** Compare with domain NIC attach/parsing in `hyperv_driver.c` to see how switch names bridge domain/network layers.

## FILE: `sources/virtualization-containers/libvirt/src/hyperv/hyperv_network_driver.h`
- **Purpose:** Declares exported Hyper-V network driver object.
- **Important symbols/config:** `extern virNetworkDriver hypervNetworkDriver;`
- **Dependencies:** Consumed by `hyperv_driver.c` connect-driver registration.
- **Integration role:** Thin linkage point between network driver implementation and top-level driver registration.
- **Risks:** None beyond ABI/API wiring.
- **Study notes:** Minimal; mostly confirms split architecture (hypervisor driver + network driver).

## FILE: `sources/virtualization-containers/libvirt/src/hyperv/hyperv_private.h`
- **Purpose:** Defines per-connection private state for Hyper-V driver.
- **Important symbols/config:** `struct _hypervPrivate { parsedUri, client, caps, xmlopt, version }`.
- **Dependencies:** Ties together URI parsing, openwsman client, capabilities, XML options.
- **Integration role:** Shared context object passed through almost all driver/WMI operations.
- **Risks:** Lifetime/order of cleanup is critical (handled by `hypervFreePrivate`).
- **Study notes:** Track this struct first when following control flow; it explains where driver-wide state lives.

## FILE: `sources/virtualization-containers/libvirt/src/hyperv/hyperv_util.c`
- **Purpose:** Utility helpers for Hyper-V URI parsing and cleanup.
- **Important symbols/config:** `hypervParseUri()`, `hypervFreeParsedUri()`, default transport=`https`, accepted values `http|https`.
- **Dependencies:** Uses libvirt URI param structs and error reporting.
- **Integration role:** Early connection setup step (`hypervConnectOpen`) that normalizes transport semantics.
- **Risks:** Unknown query params are ignored (warn-only), which may hide user typos.
- **Study notes:** Small but important for security posture (`https` default) and behavior of `connectIsEncrypted/connectIsSecure`.

## FILE: `sources/virtualization-containers/libvirt/src/hyperv/hyperv_util.h`
- **Purpose:** Declares parsed-URI struct and utility function prototypes.
- **Important symbols/config:** `hypervParsedUri { char *transport; }`, parse/free APIs.
- **Dependencies:** Included by private state and driver setup paths.
- **Integration role:** Header-level contract for transport parsing.
- **Risks:** Struct currently tiny; extensions must preserve cleanup discipline.
- **Study notes:** Pairs directly with `hyperv_util.c`; no hidden behavior.

## FILE: `sources/virtualization-containers/libvirt/src/hyperv/hyperv_wmi.c`
- **Purpose:** Core WMI/WS-Man transport layer: query enumeration/pull, method invocation, parameter serialization (simple/EPR/embedded), async job polling, and common WMI helpers.
- **Important symbols/config:** `hypervEnumAndPull`, `hypervInvokeMethod`, `hypervCreateInvokeParamsList`, `hypervAdd*Param`, `hypervResponseGetOutputParam`, `hypervVerifyResponse`, `HYPERV_JOB_TIMEOUT_MS`.
- **Dependencies:** openwsman SOAP/XML APIs, serializer metadata from `hyperv_wmi_classes.*`, libvirt buffers/errors/hash/types.
- **Integration role:** Shared substrate under both hypervisor and network drivers; almost all external actions go through this file.
- **Risks:** 
  - Complex XML tree extraction and manual namespace handling are brittle to schema/provider response changes.
  - Timeout behavior differs between generic invoke path (bounded) and legacy request-state-change helper (poll loop without explicit global timeout).
  - Embedded-parameter serialization correctness depends on generated type metadata matching current WMI schema.
- **Study notes:** Understand `hypervInvokeMethod()` deeply; it is the key abstraction for all mutation operations.

## FILE: `sources/virtualization-containers/libvirt/src/hyperv/hyperv_wmi.h`
- **Purpose:** Public interface for WMI layer types, constants, macros, return-code enums, and helper prototypes.
- **Important symbols/config:** `hypervGetWmiClass` macro contract (caller must provide `priv` + `query`), selectors (`MSVM_*_SELECTOR`), snapshot consistency/type constants, invoke param structs/enums.
- **Dependencies:** Includes private state and generated class metadata headers.
- **Integration role:** Defines the programming model used by higher layers to issue WMI queries/invocations.
- **Risks:** Macro-based API (`hypervGetWmiClass`) is convenient but easy to misuse if required local symbols are absent or shadowed.
- **Study notes:** Keep this beside `hyperv_wmi.c`; many call sites in `hyperv_driver.c` rely on implicit macro preconditions.

## FILE: `sources/virtualization-containers/libvirt/src/hyperv/hyperv_wmi_classes.c`
- **Purpose:** Instantiates serializer type info and pulls in generated WMI class definitions.
- **Important symbols/config:** `SER_TYPEINFO_*` macros and inclusion of `hyperv_wmi_classes.generated.c`.
- **Dependencies:** Build-time generated artifacts define actual class/property mappings.
- **Integration role:** Supplies runtime deserialization metadata consumed by query/invoke plumbing.
- **Risks:** Strong coupling to generated file correctness and generation pipeline.
- **Study notes:** Real schema surface is mostly in generated files; this file is the glue layer.

## FILE: `sources/virtualization-containers/libvirt/src/hyperv/hyperv_wmi_classes.h`
- **Purpose:** Defines WMI class metadata structures, constants, enums, namespaces, and includes generated typedefs/prototypes.
- **Important symbols/config:** `hypervWmiClassInfo`, `hypervCimType`, `ROOT_CIMV2`, `ROOT_VIRTUALIZATION_V2`, WQL filter snippets (`MSVM_COMPUTERSYSTEM_WQL_*`), key state/resource enums.
- **Dependencies:** Consumed by WMI transport and higher-level driver logic for state mapping and resource typing.
- **Integration role:** Canonical type/enum vocabulary linking Hyper-V WMI schema to driver logic.
- **Risks:** Enum/value mismatches with provider behavior can silently mis-map state (e.g., active/inactive filters, requested/enabled state conversions).
- **Study notes:** This is the semantic map of Hyper-V WMI; use it to validate all magic numbers and filter predicates in driver code.

