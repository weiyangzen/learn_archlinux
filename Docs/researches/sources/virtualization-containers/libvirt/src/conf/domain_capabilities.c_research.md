# Research: sources/virtualization-containers/libvirt/src/conf/domain_capabilities.c

Source group: `group-029586-84c503a7b41b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/conf/domain_addr.c`
**Purpose**
- Implements address management for multiple guest device buses: PCI (including s390 zPCI extensions), CCW, virtio-serial, and USB.
- Handles validation, reservation, auto-assignment, release, and topology growth.

**Important symbols/configuration**
- zPCI ID flow: `virDomainZPCIAddressAssign*`, `Reserve*`, `Release*`, `EnsureAddr`.
- PCI compatibility/validation: `virDomainPCIAddressFlagsCompatible`, `virDomainPCIAddressValidate`.
- PCI bus modeling: `virDomainPCIAddressBusSetModel` maps controller model to slot ranges + connect flags.
- Auto-growth: `virDomainPCIAddressSetGrow` adds buses/controllers based on requested device connect type.
- Allocation core: `virDomainPCIAddressGetNextAddr` + `virDomainPCIAddressReserveAddrInternal`.
- Extra address families:
  - CCW: `virDomainCCWAddressAssign`, `virDomainCCWAddressSetCreateFromDomain`.
  - Virtio-serial: `virDomainVirtioSerialAddr*`.
  - USB tree/hubs: `virDomainUSBAddress*`.

**Dependencies**
- Uses GLib containers/allocators (`GHashTable`, `g_new0`, `g_strdup*`), vir bitmap/hash helpers, `virDomainDeviceInfoIterate`, and domain model enums/types from `domain_conf.h`.
- Error/logging via `virReportError`, `VIR_DEBUG`.

**Integration role**
- Core allocator/validator used by domain definition build, hotplug flows, and controller/device synthesis logic.
- Central place where machine topology constraints are enforced before passing config to hypervisor drivers.

**Risks**
- High behavioral complexity (different rules for `fromConfig`, `dryRun`, hotplug, integrated devices, aggregate slots, isolation groups).
- Auto-growth path for mixed PCI/PCIe is subtle (`needDMIToPCIBridge` vs `needPCIeToPCIBridge`) and easy to regress.
- zPCI ID uniqueness relies on hash-table state correctness across reserve/release.
- Multifunction and isolation-group semantics can produce surprising outcomes when user-specified addresses conflict.

**Study notes**
- Read in this order: PCI flags compatibility -> bus model setup -> next-address search -> reserve internal -> extension (zPCI) -> CCW -> virtio-serial -> USB recursion.
- Track which call paths treat failures as XML errors vs internal errors (`fromConfig` switch).

---

## `sources/virtualization-containers/libvirt/src/conf/domain_addr.h`
**Purpose**
- Public data model and API surface for domain address management.

**Important symbols/configuration**
- PCI limits: `VIR_PCI_ADDRESS_SLOT_LAST`, `VIR_PCI_ADDRESS_FUNCTION_LAST`.
- Connect/type flags: `virDomainPCIConnectFlags`, plus masks `VIR_PCI_CONNECT_TYPES_MASK`, `VIR_PCI_CONNECT_TYPES_ENDPOINT`.
- Core structs:
  - `virDomainPCIAddressSlot`, `virDomainPCIAddressBus`, `virDomainPCIAddressSet`.
  - `virDomainZPCIAddressIds`.
  - `virDomainCCWAddressSet`.
  - `virDomainVirtioSerialAddrSet` / controller.
  - USB hub/tree structs and `VIR_DOMAIN_USB_HUB_PORTS`.
- APIs for validate/reserve/ensure/release across PCI/CCW/virtio-serial/USB.

**Dependencies**
- Includes `domain_conf.h`; heavily tied to domain enums and address structs.

**Integration role**
- Defines the cross-module contract consumed by drivers and config builders for deterministic address handling.

**Risks**
- Bitflag API is dense; misuse of connect flags can silently alter placement behavior.
- `virDomainPCIAddressSet` policy toggles (`dryRun`, multiple roots, pcie-to-pci support) materially change allocator results.

**Study notes**
- Keep header open while reading `domain_addr.c`; function names map closely to subsystems.

---

## `sources/virtualization-containers/libvirt/src/conf/domain_audit.c`
**Purpose**
- Emits structured audit records for VM lifecycle and resource/device operations.

**Important symbols/configuration**
- Common encoder: `virDomainAuditGenericDev`.
- Device-specific audit entry points: disk/fs/net/chardev/rng/hostdev/redirdev/tpm/shmem/input.
- Cgroup audit: `virDomainAuditCgroup`, `virDomainAuditCgroupMajor`, `virDomainAuditCgroupPath`.
- Resource/lifecycle: `virDomainAuditMemory`, `virDomainAuditVcpu`, `virDomainAuditIOThread`, `virDomainAuditStart/Stop/Init`.
- Linux device major:minor extraction helper: `virDomainAuditGetRdev`.

**Dependencies**
- `viraudit.h` (`VIR_AUDIT`, encoding helpers), `viruuid.h`, `virlog.h`, `vircgroup` interfaces, `stat(2)`.

**Integration role**
- Central compliance/forensics hook layer for domain operations, called by control paths around attach/detach/start/stop and ACL changes.

**Risks**
- Some resources intentionally skipped (e.g., non-local storage, iSCSI hostdev) to avoid misleading logs; analysts must know these exclusions.
- OOM during encoding drops audit entries with warnings.
- Unknown enum variants generally warn and return (no record).

**Study notes**
- `virDomainAuditStart` is a good coverage map of what gets audited at boot.
- Follow how `reason` strings are propagated (`start/attach/detach/open/allow/deny/update`).

---

## `sources/virtualization-containers/libvirt/src/conf/domain_audit.h`
**Purpose**
- Declares the audit API used by domain management code.

**Important symbols/configuration**
- Prototypes for lifecycle, device/resource, and cgroup audit functions.
- Non-null annotations define expected caller contracts.

**Dependencies**
- Includes `domain_conf.h` and `vircgroup.h`.

**Integration role**
- Thin public interface for `domain_audit.c`; upstream control-plane code should call these at operation boundaries.

**Risks**
- Correctness depends on callers supplying consistent `reason` strings and success flags.

**Study notes**
- Pair each prototype with implementation in `domain_audit.c` to understand emitted record schema.

---

## `sources/virtualization-containers/libvirt/src/conf/domain_capabilities.c`
**Purpose**
- Owns domain capabilities object lifecycle and XML formatting for `<domainCapabilities>` output.

**Important symbols/configuration**
- Enum plumbing: `VIR_ENUM_IMPL(...)` for CPU usability + feature names.
- Object classes/init: `virDomainCapsOnceInit`, `VIR_ONCE_GLOBAL_INIT`.
- Memory management: dispose/free helpers for caps, CPU models, SEV/SGX/Hyper-V feature structs.
- CPU model handling: add/get/copy/sort (`virDomainCapsCPUModels*`).
- Enum bitset helpers: `virDomainCapsEnumSet`, `virDomainCapsEnumClear`.
- Formatting macros: `FORMAT_PROLOGUE`, `FORMAT_EPILOGUE`, `ENUM_PROCESS`.
- Main serializer: `virDomainCapsFormat`.

**Dependencies**
- `domain_capabilities.h`, `domain_conf.h`, vir object system, `virBuffer` XML formatting utilities, string helpers.

**Integration role**
- Backend drivers populate `virDomainCaps`; this module serializes canonical capability XML consumed by libvirt clients/tooling.

**Risks**
- Enum support bitset is `unsigned int`; width constraints must match enum maxima.
- Formatting is manual and extensive; new fields require synchronized updates to structs + formatters.
- `supported=ABSENT` suppresses nodes entirely, which can affect client expectations.

**Study notes**
- Read top-down: object lifecycle, enum helpers, per-subsection formatters, then `virDomainCapsFormat`.
- Hyper-V/SEV/SGX/GIC formatting paths are feature-rich and common extension points.

---

## `sources/virtualization-containers/libvirt/src/conf/domain_capabilities.h`
**Purpose**
- Defines the in-memory capability schema and APIs used to build/serialize domain capabilities.

**Important symbols/configuration**
- Core structures: `virDomainCaps`, `virDomainCapsEnum`, device capability structs, feature capability structs.
- Enum-width guards: `STATIC_ASSERT_ENUM(...)` ensures enum values fit bitmask storage.
- CPU capability model structs (`virDomainCapsCPUModel`, `virDomainCapsCPUModels`) and usability enum.
- Feature list enum: `virDomainCapsFeature` (e.g., iothreads, vmcoreinfo, backup, tdx).
- Helper macros: `VIR_DOMAIN_CAPS_ENUM_IS_SET`, `VIR_DOMAIN_CAPS_ENUM_SET`.
- Public APIs: constructors/copy/sort, enum set/clear, formatter, free helpers.

**Dependencies**
- `internal.h`, `domain_conf.h`, `virenum.h`, vir object/autoptr infrastructure.

**Integration role**
- Contract between hypervisor-specific capability probes and generic XML output code.

**Risks**
- Any new enum/device/feature requires coordinated updates across this header, formatter implementation, and enum string tables.
- Bitmask-based enum encoding can fail on overflow if constraints drift.

**Study notes**
- Use this as the schema reference first, then inspect `domain_capabilities.c` for serialization behavior.

