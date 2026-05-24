# Research: sources/virtualization-containers/libvirt/src/conf/networkcommon_conf.h

Source group: `group-029589-433a809cbc07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/src/conf/network_conf.c`

- **Purpose:** Core parser/formatter/update engine for libvirt network XML (`<network>`). It owns lifecycle of `virNetworkDef`, validates semantic constraints, and serializes back to XML for persistence/runtime updates.
- **Important symbols/configuration:**
  - Enum mappings via `VIR_ENUM_IMPL`: `virNetworkForward`, `virNetworkBridgeMACTableManager`, `virNetworkForwardHostdevDevice`, `virNetworkTaint`, `virNetworkDHCPLeaseTimeUnit`.
  - Object setup: `virNetworkXMLOptionNew`, `VIR_ONCE_GLOBAL_INIT(virNetworkXML)`.
  - Parse entrypoints: `virNetworkDefParse`, `virNetworkDefParseXML`.
  - Format entrypoints: `virNetworkDefFormat`, `virNetworkDefFormatBuf`.
  - Update API backend: `virNetworkDefUpdateSection` + section handlers (`virNetworkDefUpdateIPDHCPHost`, `...Range`, `...DNSHost`, `...DNSTxt`, `...DNSSrv`, `...PortGroup`, `...ForwardInterface`).
  - Utility selectors: `virNetworkDefGetIPByIndex`, `virNetworkDefGetRouteByIndex`, `virNetworkDefForwardIf`.
  - Persistence helpers: `virNetworkSaveXML`, `virNetworkSaveConfig`, `virNetworkConfigFile`.
- **Dependencies:**
  - XML/XPath helpers (`virxml.*`), buffers (`virbuffer.*`), socket/mac/uuid utils, GLib allocation/autoptr patterns.
  - Other conf modules: `networkcommon_conf` (routes), `netdev_*_conf` (vport/bandwidth/vlan), device hostdev driver parsing.
- **Integration role:** Central schema gate between user/domain XML and internal network object model; enforces mode-specific constraints before network driver/backend consumes definitions.
- **Risks:**
  - Very large multi-responsibility file (parse + format + mutation) increases regression surface.
  - Update matching semantics are subtle (partial match rules differ by command/type); easy to introduce ambiguous deletes/modifies.
  - Many cross-field validation branches (forward mode vs bridge/mtu/ips) can drift from RNG/schema expectations.
  - Memory ownership is safe but complex (manual clear paths + `VIR_INSERT/DELETE_ELEMENT`); changes require careful cleanup auditing.
- **Study notes:**
  - Read in flow order: `virNetworkDefParseXML` → mode validation switch → `virNetworkDefFormatBuf`.
  - For API behavior, map each `VIR_NETWORK_SECTION_*` to its update function and match rules.
  - DHCP/DNS parsing includes operational constraints (e.g., lease minimums, SRV character/length checks) beyond pure XML shape.

---

### `sources/virtualization-containers/libvirt/src/conf/network_conf.h`

- **Purpose:** Public/internal model and API declarations for network XML handling.
- **Important symbols/configuration:**
  - Data model structs: `virNetworkDef`, `virNetworkIPDef`, `virNetworkDNSDef`, `virNetworkForwardDef`, `virPortGroupDef`, DHCP/DNS sub-structs.
  - Enums: forward modes, bridge MAC table manager, hostdev device type, DHCP lease units, taint flags.
  - Constant: `DNS_RECORD_LENGTH_SRV` (RFC2782 size-derived limit).
  - Function contracts for parse/format/copy/save/update and lookup helpers.
- **Dependencies:** `virsocketaddr`, `virnetdev*`, `device_conf`, `networkcommon_conf`, object/enum/xml infrastructure.
- **Integration role:** Defines canonical in-memory network schema shared across conf, driver, and event/update paths.
- **Risks:**
  - `int`-typed enum fields in structs (not strict enum type) allow invalid values if misused.
  - Rich struct with many optional fields requires strict invariants from parser; direct construction outside parser is risky.
- **Study notes:**
  - Keep this header open while reading `network_conf.c`; parser/formatter behavior is easiest to verify against field comments/invariants here.

---

### `sources/virtualization-containers/libvirt/src/conf/network_event.c`

- **Purpose:** Network-specific event class hierarchy and callback dispatch glue on top of generic object event framework.
- **Important symbols/configuration:**
  - Classes: `virNetworkEvent`, `virNetworkEventLifecycle`, `virNetworkEventMetadataChange`.
  - Init: `virNetworkEventsOnceInit` + `VIR_ONCE_GLOBAL_INIT`.
  - Registration: `virNetworkEventStateRegisterID`, `virNetworkEventStateRegisterClient`.
  - Constructors: `virNetworkEventLifecycleNew`, `virNetworkEventMetadataChangeNewFromObj`, `...NewFromNet`.
  - Dispatcher: `virNetworkEventDispatchDefaultFunc` mapping event ID to typed callback.
- **Dependencies:** `object_event`/`object_event_private`, libvirt network datatype lookup (`virGetNetwork`), UUID formatting, logging.
- **Integration role:** Bridges backend-emitted network events to client-visible callback API with typed payloads (lifecycle/metadata-change).
- **Risks:**
  - Event ID switch must stay synchronized with public event enum; missing cases degrade to warning.
  - Metadata event owns `nsuri`; lifecycle has primitive payload only. Ownership bugs would show as leaks/UAF if extended carelessly.
- **Study notes:**
  - Compare with other `*_event.c` modules for consistency when adding new network event types.

---

### `sources/virtualization-containers/libvirt/src/conf/network_event.h`

- **Purpose:** Declarations for network event registration and event object creation helpers.
- **Important symbols/configuration:**
  - Registration APIs for daemon/client paths.
  - Constructors for lifecycle and metadata-change events.
  - Nonnull attributes on key parameters.
- **Dependencies:** generic object event layer and `virnetworkobj`.
- **Integration role:** Minimal interface consumed by drivers/RPC layers to publish and subscribe network events.
- **Risks:** Header is small; main risk is API drift from `network_event.c` or event-ID enum evolution.
- **Study notes:** Treat as stable API surface; behavior details live entirely in `network_event.c`.

---

### `sources/virtualization-containers/libvirt/src/conf/networkcommon_conf.c`

- **Purpose:** Shared route-definition parsing/validation/formatting used by network config code.
- **Important symbols/configuration:**
  - `virNetDevIPRouteCreate`: canonical validator for route fields.
  - `virNetDevIPRouteParseXML`: XML attribute extraction and create call.
  - `virNetDevIPRouteFormat`: serializer.
  - Validates family/address/gateway compatibility, prefix/netmask exclusivity, prefix bounds, network-address correctness, metric handling.
- **Dependencies:** `virsocketaddr` operations (parse/mask/equality), XML property helpers, error reporting, buffer output.
- **Integration role:** Called by `network_conf.c` for `<route>` elements; centralizes correctness checks and formatting symmetry.
- **Risks:**
  - Validation paths are dense and family-dependent; edge-case bugs can misaccept invalid routes or reject valid ones.
  - Behavior depends on `has_prefix`/`has_metric` flags; callers must preserve presence semantics, not just numeric values.
- **Study notes:**
  - Important distinction: `prefix` numeric value vs `has_prefix` presence bit.
  - Address is optional but if present must already be network-aligned after mask/prefix.

---

### `sources/virtualization-containers/libvirt/src/conf/networkcommon_conf.h`

- **Purpose:** Interface for shared route config helpers.
- **Important symbols/configuration:** Declarations for create/parse/format of `virNetDevIPRoute`.
- **Dependencies:** libxml node types, `virbuffer`, `virnetdevip`.
- **Integration role:** Lightweight contract used by network conf parsing/formatting and potentially other network-related config paths.
- **Risks:** Low by itself; primary risk is mismatch between declaration intent and `networkcommon_conf.c` validation semantics.
- **Study notes:** Use this header to locate route handling touchpoints quickly in the conf layer.

