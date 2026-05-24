# Research: sources/virtualization-containers/libvirt/src/conf/domain_event.h

Source group: `group-029587-2c7792ca2ef0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/src/conf/domain_conf.h`

**Purpose**
- Core domain schema header for libvirt: defines nearly all VM/domain configuration data structures, enums, parse/format flags, and lifecycle helpers used to map XML `<domain>` into in-memory `virDomainDef`/`virDomainObj`.
- Serves as the contract between generic conf code and hypervisor drivers (QEMU, Xen, LXC, etc.) via callback hooks and private-data extension points.

**Important symbols / configuration**
- `virDomainDef` and `virDomainObj`: central static config vs runtime object/state containers.
- Massive device model surface: `virDomainDiskDef`, `virDomainNetDef`, `virDomainHostdevDef`, `virDomainControllerDef`, `virDomainFSDef`, `virDomainTPMDef`, `virDomainMemoryDef`, etc., plus many enums for model/type/policy.
- XML pipeline APIs:
  - Parse: `virDomainDefParse*`, `virDomainDeviceDefParse`, `virDomainDiskDefParse*`.
  - Format: `virDomainDefFormat*`, `virDomainObjFormat`, device-specific formatters.
- Extensibility/control:
  - `virDomainDefParserConfig` callbacks (post-parse, validation, address assignment).
  - `virDomainXMLPrivateDataCallbacks` for driver-owned per-domain/per-device payloads.
  - `virDomainXMLOption` as assembled parser/formatter behavior object.
- Compatibility and safety controls:
  - ABI checks: `virDomainDefCheckABIStability*`.
  - Parse/format bitflags (`VIR_DOMAIN_DEF_PARSE_*`, `VIR_DOMAIN_DEF_FORMAT_*`).
  - Taint/deprecation tracking (`virDomainTaintFlags`, deprecations in `virDomainObj`).

**Dependencies**
- Heavy coupling to libvirt core/util layers: XML (`libxml2`), object system (`virobject`), storage/network/security/cpu/numa/process types, typed params, bitmap/hash/GSList.
- Includes numerous config headers that must stay semantically aligned across subsystems.

**Integration role**
- This is the canonical domain configuration interface consumed by drivers, XML parsers/formatters, runtime management, migration/save logic, and event/state consumers.
- Event code (`domain_event.*`) references types here (e.g., domain/device states, static asserts for enum alignment).

**Risks**
- Change blast radius is very high: enum additions/reordering, struct field changes, or parse flag behavior can break ABI compatibility, migration, or persisted state.
- Memory ownership is complex (many nested pointers/unions/GSList/GHashTable/autoptr cleanup): easy leak/double-free risk.
- Callback-driven post-parse/validation can produce subtle behavior differences per driver.
- Security-sensitive output controls (secure/inactive/migratable formatting flags) must not regress.

**Study notes**
- Start with `virDomainDef`, `virDomainObj`, `virDomainXMLOption`, and parse/format flag enums.
- Then map key device defs + insert/remove/find helper APIs to understand mutation patterns.
- Track comments calling out ABI/migration caveats and “internal/private only” fields.

---

### FILE: `sources/virtualization-containers/libvirt/src/conf/domain_event.c`

**Purpose**
- Implements domain event object classes, constructors, cleanup, dispatch, and callback registration for libvirt’s object-event framework.
- Bridges low-level event payload structs to public callback signatures (`virConnectDomainEvent*Callback`).

**Important symbols / configuration**
- Class init: `virDomainEventsOnceInit` + `VIR_ONCE_GLOBAL_INIT(virDomainEvents)`.
- Event subclass structs for each event ID (lifecycle, watchdog, IO error, block job, metadata change, memory failure, NIC MAC change, channel lifecycle, etc.).
- Core constructors:
  - Generic base: `virDomainEventNew(...)`.
  - Per-event `...NewFromDom` / `...NewFromObj` helpers.
- Dispatch:
  - `virDomainEventDispatchDefaultFunc` does `eventID` switch and invokes typed callback.
  - `virDomainQemuMonitorEventDispatchFunc` handles QEMU monitor-specific event callback.
- Registration APIs:
  - `virDomainEventStateRegister*`, `virDomainEventStateDeregister`.
  - `virDomainQemuMonitorEventStateRegisterID` with optional name/regex filters.

**Dependencies**
- Relies on `object_event` and private object-event internals, libvirt object/class system, typed params, libvirt domain datatypes, GLib allocation/regex.
- Uses enum/constants from public libvirt APIs and domain config headers (with static assertions for enum sync).

**Integration role**
- Common event plumbing used by drivers and RPC client/server paths to publish domain state changes and device/runtime notifications.
- Maintains consistent dispatch semantics regardless of event source (`virDomainPtr` vs `virDomainObj`).

**Risks**
- Memory lifecycle correctness is critical: each event type has bespoke dispose logic for deep payloads.
- Callback signature mismatch risk if `eventID` mapping or casts drift.
- Ownership-transfer edge cases (`virDomainEventTunableNew`, `virDomainEventJobCompletedNew`) can leak or double-free if caller expectations change.
- QEMU monitor regex filtering path must validate flags/regex compile failures robustly.

**Study notes**
- Read alongside `object_event.c` to understand queueing/dispatch threading model.
- Verify every event struct has matching constructor population + dispose teardown.
- Pay attention to static asserts that enforce cross-enum compatibility (agent/channel lifecycle state/reason).

---

### FILE: `sources/virtualization-containers/libvirt/src/conf/domain_event.h`

**Purpose**
- Public/internal header declaring domain event construction and event-state registration APIs implemented in `domain_event.c`.

**Important symbols / configuration**
- Declarations for all `virDomainEvent*New*` constructors (DOM/OBJ variants).
- Registration/deregistration interface for generic and ID-specific domain callbacks.
- QEMU monitor event registration API and allowed flags macro:
  - `VIR_CONNECT_DOMAIN_QEMU_MONITOR_EVENT_REGISTER_FLAGS`.
- Includes `domain_conf.h` so event APIs can accept `virDomainObj`/`virDomainDef` types.

**Dependencies**
- Depends on `internal.h`, `object_event.h`, and domain config types from `domain_conf.h`.
- Exposes function signatures tightly coupled to libvirt callback typedefs from public API headers.

**Integration role**
- Stable call surface for the rest of libvirt conf/driver/RPC code to create and subscribe to domain events.
- Keeps event producer/consumer code decoupled from concrete struct definitions in `.c`.

**Risks**
- Header/API drift against `.c` implementations can break link-time or callback ABI expectations.
- Attribute annotations (`ATTRIBUTE_NONNULL`) are part of contract; mismatches can hide misuse.

**Study notes**
- Use this header as the event API map; then trace individual constructors in `.c` and corresponding callback types in libvirt public headers.
- Cross-check event IDs and callback prototypes when adding new event types.

