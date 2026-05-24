# Research: sources/virtualization-containers/libvirt/src/conf/object_event_private.h

Source group: `group-029591-5a4ec97aec43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/conf/nwfilter_conf.c`
- **Purpose:** Core XML parser/formatter for `<filter>` and `<rule>` definitions in libvirt nwfilter; converts XML into `virNWFilterDef`/`virNWFilterRuleDef` and back.
- **Important symbols/config:** `VIR_ENUM_IMPL(...)` mappings for action/direction/protocol/chain suffix; attribute tables (`virXMLAttr2Struct`) per protocol; validators/formatters (`checkIPProtocolID`, `dscpValidator`, `tcpFlagsValidator`, `ipsetFlagsValidator`); rule fixups (`virNWFilterRuleDefFixup`) and validation (`virNWFilterRuleValidate`).
- **Dependencies:** `nwfilter_conf.h` data model, `nwfilter_params.h` variable-access parser, `virxml/virbuffer/virsocketaddr/virmacaddr` helpers, UUID and file helpers.
- **Integration role:** Feeds nwfilter driver runtime with normalized rule objects; persists config via `virNWFilterSaveConfig`; supports include/filterref parameter parsing.
- **Risks:** Very high parsing complexity (bitmask datatype loop + custom validators) can hide edge-case bugs; fixup logic is protocol-branch-heavy and easy to desync when adding fields/protocols; silent defaults (priority/chain behavior) can surprise users.
- **Study notes:** Track flow `virNWFilterDefParse -> virNWFilterRuleParse -> virNWFilterRuleDetailsParse -> Validate/Fixup`; attribute tables are the schema source of truth; protocol classification helpers must stay aligned with enum ordering.

## FILE: `sources/virtualization-containers/libvirt/src/conf/nwfilter_conf.h`
- **Purpose:** Declares nwfilter config data model, enums, constants, and parse/format API.
- **Important symbols/config:** `attrDatatype` bitmask enum, `nwItemDesc` tagged union, per-protocol header structs, protocol enum ordering contract, priority constants, chain-name and ipset constraints (`VALID_CHAINNAME`, `VALID_IPSETNAME`, max lengths).
- **Dependencies:** Core libvirt types (`virsocketaddr`, `virmacaddr`, `virxml`, `virbuffer`), var access types from `nwfilter_params.h`.
- **Integration role:** Shared contract between parser, formatter, and backend translators (iptables/ebtables generation paths).
- **Risks:** Enum ordering assumptions are hard-coded elsewhere (explicit comment warns this); platform compatibility hacks for `ETHERTYPE_*` can mask portability issues.
- **Study notes:** When adding a protocol/field, update enum, attribute tables in `.c`, and protocol family helpers.

## FILE: `sources/virtualization-containers/libvirt/src/conf/nwfilter_ipaddrmap.c`
- **Purpose:** Thread-safe cache mapping interface name to known IP values for variable substitution (notably `$IP`).
- **Important symbols/config:** Global `ipAddressMap` + `virMutex`; CRUD APIs `AddIPAddr/DelIPAddr/GetIPAddr`; uses `virNWFilterVarValue` multi-value container.
- **Dependencies:** `nwfilter_params` var-value primitives, libvirt hash APIs, lock guard macro.
- **Integration role:** Supplies dynamic runtime values used when instantiating filter variables per interface.
- **Risks:** Returns internal hash payload pointers without ref/copy semantics; caller misuse could race lifetime expectations despite lock-scoped lookup.
- **Study notes:** Deletion semantics remove whole key when last value is removed; add path upgrades simple value to list.

## FILE: `sources/virtualization-containers/libvirt/src/conf/nwfilter_ipaddrmap.h`
- **Purpose:** Public header for IP-address map lifecycle and CRUD.
- **Important symbols/config:** `Init/Shutdown`, `AddIPAddr`, `DelIPAddr`, `GetIPAddr`.
- **Dependencies:** `virNWFilterVarValue` type from params header chain.
- **Integration role:** Minimal facade used by nwfilter learning/refresh paths.
- **Risks:** Ownership semantics of returned `virNWFilterVarValue*` are implicit (non-owning lookup).
- **Study notes:** Read with `.c` to understand thread-safety boundaries.

## FILE: `sources/virtualization-containers/libvirt/src/conf/nwfilter_params.c`
- **Purpose:** Implements nwfilter variable system: value containers, hash-table helpers, variable access parsing, and combination iterators.
- **Important symbols/config:** `virNWFilterVarValue*` API, `virNWFilterVarAccessParse` (`VAR`, `VAR[idx]`, `VAR[@iter]`), `virNWFilterVarCombIterCreate/Next/GetVarValue`, param XML parse/format for `<filterref><parameter/>`.
- **Dependencies:** `virhash`, `virstring`, XML helpers, error/log infra.
- **Integration role:** Used by nwfilter config parser and filter instantiation to expand variables deterministically across lists.
- **Risks:** Iterator/combinator logic is intricate; equality is O(n²) and order-insensitive; in-place value additions rely on caller ownership transfer discipline.
- **Study notes:** Pay attention to “parallel iteration” semantics and internal iterator IDs for fixed-index element accesses.

## FILE: `sources/virtualization-containers/libvirt/src/conf/nwfilter_params.h`
- **Purpose:** Declares variable value/access/combinator data structures and APIs for nwfilter parameters.
- **Important symbols/config:** `VALID_VARNAME`, `VALID_VARVALUE`, predefined variable names (`IP`, `MAC`, etc.), max iterator ID, value type enum.
- **Dependencies:** `virhash`, `virbuffer`, `virxml`.
- **Integration role:** Cross-module contract for variable parsing and substitution.
- **Risks:** API exposes mutable structs directly, so invariants depend on disciplined callers.
- **Study notes:** Treat this as semantic spec for variable syntax accepted in nwfilter XML.

## FILE: `sources/virtualization-containers/libvirt/src/conf/object_event.c`
- **Purpose:** Generic event callback registry + queued dispatch framework used by multiple object types.
- **Important symbols/config:** `virObjectEventState`, callback list with `callbackID`/`remoteID`/filters, timer-driven flush (`virObjectEventTimer`), deferred deletion during dispatch.
- **Dependencies:** libvirt object model (`virObject`, lockable class), event loop timer APIs, connection/event datatypes.
- **Integration role:** Base infrastructure underneath domain/secret/node-device/etc event modules.
- **Risks:** Concurrency/reentrancy sensitive; callback lifecycle/freecb paths are complex; remote filtering semantics depend on correct `remoteID` bookkeeping.
- **Study notes:** Key path is register -> queue -> timer flush -> dispatch -> purge marked callbacks; read count/remove logic for client/server RPC mirroring behavior.

## FILE: `sources/virtualization-containers/libvirt/src/conf/object_event.h`
- **Purpose:** Public-facing subset for queueing and deregistration on `virObjectEventState`.
- **Important symbols/config:** generic callback typedef, `VIR_OBJECT_EVENT_CALLBACK` cast macro, queue/deregister/query/set-remote APIs.
- **Dependencies:** `internal.h` connection types.
- **Integration role:** Consumed by per-object event modules and drivers.
- **Risks:** Cast macro allows type-erasure, so mismatch bugs are compile-time-light.
- **Study notes:** `QueueRemote` plus `SetRemote` is the important pair for RPC-aware dispatch.

## FILE: `sources/virtualization-containers/libvirt/src/conf/object_event_private.h`
- **Purpose:** Internal definitions for subclassing object events and registering callbacks with richer filters.
- **Important symbols/config:** `virObjectMeta`, base `_virObjectEvent` layout, dispatch/filter function typedefs, internal register/lookup/new APIs.
- **Dependencies:** `datatypes.h`, object framework.
- **Integration role:** Bridge between generic queue engine and type-specific event modules (`secret_event.c`, etc.).
- **Risks:** ABI/layout assumptions in subclassing require strict inheritance discipline.
- **Study notes:** `virObjectEventNew` and class derivation checks enforce event type safety at runtime.

## FILE: `sources/virtualization-containers/libvirt/src/conf/secret_conf.c`
- **Purpose:** Parse/format `<secret>` XML into internal `virSecretDef`.
- **Important symbols/config:** usage-type-specific parsing (`volume`, `ceph`, `iscsi`, `tls`, `vtpm`), yes/no parsing for `ephemeral`/`private`, UUID generate/parse, RNG validation hook in `virSecretDefParse`.
- **Dependencies:** `virxml`, `viruuid`, `virsecret` enums, error/string helpers.
- **Integration role:** Core metadata serializer/deserializer for secret driver persistence and API responses.
- **Risks:** Missing usage payloads are validated per type, but unsupported future usage types require explicit enum updates.
- **Study notes:** Parse and format switch statements must remain symmetric across usage types.

## FILE: `sources/virtualization-containers/libvirt/src/conf/secret_conf.h`
- **Purpose:** Secret definition struct and parse/format/free API declaration.
- **Important symbols/config:** `virSecretDef` fields (`isephemeral`, `isprivate`, `usage_type`, `usage_id`), list-filter bitmask macros.
- **Dependencies:** `virSecretUsageType` from core headers.
- **Integration role:** Shared definition across secret config storage and API layers.
- **Risks:** `usage_id` meaning is polymorphic by `usage_type`; callers must branch correctly.
- **Study notes:** Filter macros encode valid combinations for secret list operations.

## FILE: `sources/virtualization-containers/libvirt/src/conf/secret_event.c`
- **Purpose:** Secret-specific event subclasses and dispatch wiring on top of generic object event framework.
- **Important symbols/config:** event classes (`virSecretEventLifecycle`, `virSecretEventValueChanged`), default dispatcher converting metadata to `virSecretPtr`, register APIs for server/client behavior.
- **Dependencies:** `object_event`/`object_event_private`, secret datatypes and callback signatures.
- **Integration role:** Emits and routes secret lifecycle/value-changed notifications to registered clients.
- **Risks:** Dispatcher relies on `eventID` switch; mismatched callback registration/event type can lead to undefined cast usage.
- **Study notes:** Compare `RegisterID` vs `RegisterClient` (`serverFilter` false/true) to understand remote callback management.

## FILE: `sources/virtualization-containers/libvirt/src/conf/secret_event.h`
- **Purpose:** Declarations for secret event registration and event object constructors.
- **Important symbols/config:** register functions, lifecycle/value-changed constructors.
- **Dependencies:** `object_event.h`, secret callback types.
- **Integration role:** Entry points used by secret driver and remote client plumbing.
- **Risks:** API assumes caller passes correct callback type for `eventID`.
- **Study notes:** Constructor inputs (`uuid`, `usage_type`, `usage_id`) define both object identity and filtering key.

## FILE: `sources/virtualization-containers/libvirt/src/conf/snapshot_conf.c`
- **Purpose:** Full parser/formatter/validator for domain snapshot XML plus disk alignment/redefine preparation logic.
- **Important symbols/config:** `virDomainSnapshotDefParse*`, memory snapshot mode checks, per-disk parsing (`virDomainSnapshotDiskDefParseXML`), alignment (`virDomainSnapshotAlignDisks`), external name generation, redefine validation.
- **Dependencies:** domain/storage XML subsystems (`domain_conf`, `storage_source_conf`), moment framework, save-cookie callbacks, XML/UUID/error helpers.
- **Integration role:** Central metadata engine for snapshot create/redefine/revert workflows across drivers.
- **Risks:** Complex flag matrix (`REDEFINE`, `INTERNAL`, `OFFLINE`, `VALIDATE`) and mode transitions can regress easily; external filename auto-generation depends on host filesystem state and can collide.
- **Study notes:** Critical invariants: absolute paths for memory/disk external files, consistent online/offline and disk-only semantics, snapshot-disk list must match domain disks after alignment.

## FILE: `sources/virtualization-containers/libvirt/src/conf/snapshot_conf.h`
- **Purpose:** Snapshot definition types, enums, flags, and function declarations.
- **Important symbols/config:** `virDomainSnapshotState` extension invariant (`G_STATIC_ASSERT`), parse/format flags, disk def structure, align/redefine APIs.
- **Dependencies:** domain/moment config headers.
- **Integration role:** Shared contract for snapshot metadata handling across conf layer and snapshot object lists.
- **Risks:** Public/internal flag conversions can drift if new XML flags are added without map updates.
- **Study notes:** `virDomainSnapshotDef` embeds `virDomainMomentDef`; many workflows depend on that parent linkage.

## FILE: `sources/virtualization-containers/libvirt/src/conf/snapshot_conf_priv.h`
- **Purpose:** Private header exposing only `virDomainSnapshotDiskDefParseXML` and guarded include policy.
- **Important symbols/config:** compile-time include gate `LIBVIRT_SNAPSHOT_CONF_PRIV_H_ALLOW`.
- **Dependencies:** `snapshot_conf.h`.
- **Integration role:** Narrow internal API for tests/`snapshot_conf.c` only.
- **Risks:** Bypassing include guard would couple external code to unstable internals.
- **Study notes:** Good example of deliberate internal API containment in libvirt conf code.

## FILE: `sources/virtualization-containers/libvirt/src/conf/storage_adapter_conf.c`
- **Purpose:** Parse/validate/format storage pool `<adapter>` sub-config for SCSI host and FC host adapters.
- **Important symbols/config:** enum mapping `virStorageAdapterType`; legacy parse path when `type` absent; FC validation (`wwnn/wwpn`, parent WWN pairs), SCSI validation (`name` xor `parentaddr`), formatter variants.
- **Dependencies:** `storage_conf.h`, XML helpers, WWN validator, PCI address parser/formatter.
- **Integration role:** Shared helper for storage pool source handling where host adapter identity matters.
- **Risks:** Legacy compatibility path is strict and can reject mixed old/new attributes; adapter type-specific required fields are easy to misconfigure.
- **Study notes:** Read `ParseXMLLegacy` comments: it documents historical schema evolution and why `type` became necessary.

## FILE: `sources/virtualization-containers/libvirt/src/conf/storage_adapter_conf.h`
- **Purpose:** Type definitions and API for storage adapter config helper.
- **Important symbols/config:** adapter union (`scsi_host` vs `fchost`), parse/validate/format/clear entry points.
- **Dependencies:** PCI types, XML buffer, enum helpers.
- **Integration role:** Header contract consumed by storage pool config parsing code.
- **Risks:** Union requires callers to branch on `type` before accessing fields.
- **Study notes:** Lifecycle is parse -> validate -> use -> clear; validation is not implicit in parse.

