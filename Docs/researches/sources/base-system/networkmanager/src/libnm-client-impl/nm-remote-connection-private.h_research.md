# Research: sources/base-system/networkmanager/src/libnm-client-impl/nm-remote-connection-private.h

Source group: `group-004003-8f48a34501d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-device.c`
- **Purpose:** Core abstract `NMDevice` client-side model in libnm; maps NetworkManager Device D-Bus interface into GObject properties/methods/signals, plus helper presentation/compatibility logic.
- **Important symbols/config:**
  - `NMDevicePrivate`: cached D-Bus-backed state (`state`, `reason`, `capabilities`, IP/DHCP refs, LLDP neighbors, ports, HW address, udev-derived metadata).
  - D-Bus meta interfaces: `_nml_dbus_meta_iface_nm_device`, `_nml_dbus_meta_iface_nm_device_statistics`.
  - Update handlers: `_notify_update_prop_state_reason`, `_notify_update_prop_lldp_neighbors`, `_nm_device_notify_update_prop_hw_address`, `_nm_device_notify_update_prop_ports`.
  - Signal: `state-changed` emitted from queued notify event.
  - LLDP boxed type `NMLldpNeighbor` with ref/unref and typed attribute getters.
- **Dependencies:** `NMObject` base lifecycle, `NMClient` D-Bus call helpers, `NMLDBusPropertyO/AO` property tracking, libudev (`ID_BUS`, model/vendor properties), multiple typed objects (`NMIPConfig`, `NMDhcpConfig`, `NMActiveConnection`, `NMRemoteConnection`).
- **Integration role:** Central hub for higher-level consumers (nmcli/UI/bindings) to read device state, invoke device actions (`SetManaged`, `Reapply`, `Disconnect`, `Delete`, applied-connection queries), and subscribe to property/signal changes.
- **Risks/edge cases:**
  - Mix of deprecated sync mutators (`set_managed`, `set_autoconnect`, sync D-Bus calls) and async APIs; cache may be mutated locally before daemon confirms.
  - Intentional preference for `StateReason` over `State`; divergence from daemon-side expectations could surprise callers.
  - Compatibility path for old/new D-Bus properties (`hw-address`, `ports`) can mask legacy updates after new style appears.
  - udev-derived labels are best-effort and cached; may be empty/escaped/non-UTF8-origin.
- **Study notes:** Focus on meta-property macros + notify pipeline (`_nm_client_queue_notify_object` / notify event queue), and how `NMLDBusPropertyO/AO` readiness gates object behavior.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-dhcp-config.c`
- **Purpose:** Abstract DHCP config object shared by IPv4/IPv6 implementations.
- **Important symbols/config:**
  - `NMDhcpConfigPrivate.options` as `GHashTable<utf8,utf8>`.
  - `_notify_update_prop_options` parses D-Bus `a{sv}` and keeps only string values.
  - Meta ifaces: `_nml_dbus_meta_iface_nm_dhcp4config`, `_nml_dbus_meta_iface_nm_dhcp6config`.
  - Accessors: `nm_dhcp_config_get_family`, `get_options`, `get_one_option`.
- **Dependencies:** `nm-dhcp4-config` / `nm-dhcp6-config` types for family detection, `NMObject` meta-property init framework.
- **Integration role:** Supplies device-level DHCP option snapshots consumed from `NMDevice` DHCP object references.
- **Risks:** Non-string DHCP options are silently dropped; consumers expecting typed/non-string values won’t see them.
- **Study notes:** Family is inferred by runtime type (`NM_IS_DHCP4_CONFIG`), not stored as explicit property payload.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-dhcp4-config.c`
- **Purpose:** Concrete IPv4 DHCP config subtype.
- **Important symbols/config:** `G_DEFINE_TYPE(NMDhcp4Config, ..., NM_TYPE_DHCP_CONFIG)`; empty init/class_init.
- **Dependencies:** Entire behavior inherited from `NMDhcpConfig`.
- **Integration role:** Type discriminator enabling `AF_INET` behavior in shared code.
- **Risks:** No subtype-specific validation/extension; all semantics rely on base and D-Bus meta wiring.
- **Study notes:** Minimal file by design; worth reading with `nm-dhcp-config.c`.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-dhcp4-config.h`
- **Purpose:** Private libnm header declaring `NMDhcp4Config` type.
- **Important symbols/config:** standard GType macros (`NM_TYPE_DHCP4_CONFIG`, casts/checks), compilation guard requiring private libnm build flags.
- **Dependencies:** `nm-dhcp-config.h`.
- **Integration role:** Internal typing for object instantiation and family checks.
- **Risks:** Not public API; misuse outside intended build context is blocked.
- **Study notes:** Pure type declaration; no behavior.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-dhcp6-config.c`
- **Purpose:** Concrete IPv6 DHCP config subtype.
- **Important symbols/config:** `G_DEFINE_TYPE(NMDhcp6Config, ..., NM_TYPE_DHCP_CONFIG)`; empty init/class_init.
- **Dependencies:** Shared base `NMDhcpConfig`.
- **Integration role:** Runtime type marker for `AF_INET6`.
- **Risks:** Same as DHCP4 subtype: no subtype-specific logic.
- **Study notes:** Behavior is entirely in base/meta mappings.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-dhcp6-config.h`
- **Purpose:** Private type declaration for `NMDhcp6Config`.
- **Important symbols/config:** GType/cast macros + private compilation guard.
- **Dependencies:** `nm-dhcp-config.h`.
- **Integration role:** Supports typed instantiation and family inference.
- **Risks:** Private-only header usage constraints.
- **Study notes:** No runtime logic here.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-dns-manager.c`
- **Purpose:** Defines boxed `NMDnsEntry` value object used to carry DNS routing entries.
- **Important symbols/config:**
  - `struct _NMDnsEntry`: interface, nameservers, domains, priority, vpn flag.
  - API: `nm_dns_entry_new/dup/unref` + getters.
  - Boxed registration: `G_DEFINE_BOXED_TYPE`.
- **Dependencies:** GLib memory/string APIs; no deep NMObject integration in shown chunk.
- **Integration role:** Likely transport/container for DNS manager state snapshots and consumer presentation.
- **Risks:** `refcount` is plain integer (non-atomic), so thread-safety is weaker than LLDP neighbor type.
- **Study notes:** `new()` deep-copies string arrays including trailing `NULL` by iterating `len + 1`.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-dns-manager.h`
- **Purpose:** Private header exposing DNS entry constructor/dup helpers.
- **Important symbols/config:** declarations for `nm_dns_entry_new`, `nm_dns_entry_dup`; private-build guard.
- **Dependencies:** `nm-client.h` (for type visibility).
- **Integration role:** Internal API surface for creating DNS entry boxed values.
- **Risks:** Limited declarations here; lifecycle methods (like unref/getters) are in broader headers/source context.
- **Study notes:** Header is intentionally narrow/private.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-ip-config.c`
- **Purpose:** Abstract IP config object for IPv4/IPv6 addresses, routes, DNS, domains, WINS, gateway, CLAT data.
- **Important symbols/config:**
  - `NMIPConfigPrivate` stores parsed arrays/strv and style-tracking flags (`*_new_style`) for old/new D-Bus formats.
  - Update handlers parse variant formats:
    - `_notify_update_prop_addresses`, `_notify_update_prop_routes`
    - `_notify_update_prop_nameservers`, `_notify_update_prop_wins_servers`
  - Meta interfaces: `_nml_dbus_meta_iface_nm_ip4config`, `_nml_dbus_meta_iface_nm_ip6config`.
  - Accessors return internal immutable snapshots (ptr arrays/strv coercion helpers).
- **Dependencies:** `nm-utils` variant parsers (`nm_utils_ip*_from_variant`), `NMObject` meta property system, IPv4/IPv6 subtype types.
- **Integration role:** Backing object for `NMDevice` IP properties; primary source for effective runtime IP/DNS state.
- **Risks/edge cases:**
  - Backward compatibility logic can ignore old-style updates once new-style is seen.
  - Nameserver parsing for IPv4 `NameserverData` has mixed keys (`address`/`uri`), possible data loss if unexpected shapes.
  - TODO properties (`DnsOptions`, `DnsPriority`) indicate incomplete client-side coverage.
- **Study notes:** Key complexity is D-Bus schema evolution handling and coercing multiple historical payload shapes into uniform internal forms.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-ip4-config.c`
- **Purpose:** Concrete IPv4 subtype of `NMIPConfig`.
- **Important symbols/config:** `G_DEFINE_TYPE(NMIP4Config, ..., NM_TYPE_IP_CONFIG)` with empty init hooks.
- **Dependencies:** `nm-ip-config` base.
- **Integration role:** Enables `AF_INET` branch logic in shared IP config code.
- **Risks:** No custom behavior; relies on base/meta interface correctness.
- **Study notes:** Structural type only.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-ip4-config.h`
- **Purpose:** Private declaration/macros for `NMIP4Config`.
- **Important symbols/config:** cast/check macros + `nm_ip4_config_get_type`; private compile guard.
- **Dependencies:** `nm-ip-config.h`.
- **Integration role:** Internal typing for object creation/use.
- **Risks:** Private-header constraint.
- **Study notes:** No behavior.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-ip6-config.c`
- **Purpose:** Concrete IPv6 subtype of `NMIPConfig`.
- **Important symbols/config:** `G_DEFINE_TYPE(NMIP6Config, ..., NM_TYPE_IP_CONFIG)`; no extra logic.
- **Dependencies:** base IP config.
- **Integration role:** Enables `AF_INET6` behavior in shared code.
- **Risks:** No subtype-specific safeguards.
- **Study notes:** Structural only.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-ip6-config.h`
- **Purpose:** Private declaration/macros for `NMIP6Config`.
- **Important symbols/config:** GType and cast macros; private-build guard.
- **Dependencies:** `nm-ip-config.h`.
- **Integration role:** Internal compile-time/runtime typing.
- **Risks:** Not intended for public inclusion.
- **Study notes:** Declaration-only.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-libnm-utils.c`
- **Purpose:** Shared internal utilities: D-Bus logging backend, string normalization helpers, meta-interface registry lookups, class/meta-property installer helpers, certificate/key file checks, and print bridging.
- **Important symbols/config:**
  - Logging globals/env: `_nml_dbus_log_level`, `_nml_dbus_log_file`, `_nml_dbus_log_file_fd`; env vars `LIBNM_CLIENT_DEBUG`, `LIBNM_CLIENT_DEBUG_FILE`.
  - `_nml_dbus_log()` prints timestamped messages and can escalate warnings/errors to GLib warnings/criticals with ASSERT flags.
  - String cleanup pipeline: `_fixup_string`, `nm_utils_fixup_vendor_string`, `nm_utils_fixup_product_string`.
  - Meta interface registry `_nml_dbus_meta_ifaces[]`, lookup APIs `nml_dbus_meta_iface_get`, `nml_dbus_meta_property_get`.
  - `_nml_dbus_meta_class_init_with_properties_impl` builds reverse property indices and installs properties.
  - Wrapper checks: `nm_utils_file_is_certificate/private_key/pkcs12`.
- **Dependencies:** GLib, POSIX I/O, libnm crypto module, meta-iface declarations from many object modules.
- **Integration role:** Foundational glue for all libnm-client object mapping, debug observability, and compatibility with NM D-Bus schema.
- **Risks:**
  - Logging file descriptor lifecycle includes defunct states; failures silently degrade.
  - String cleanup heuristics may over-normalize vendor/product names in edge hardware IDs.
  - Registry assumes stable unique NM D-Bus interface naming.
- **Study notes:** This file is central to understanding how object classes bind D-Bus metadata and how internal debug tracing is controlled.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-libnm-utils.h`
- **Purpose:** Large private internal contract for libnm-client implementation internals.
- **Important symbols/config:**
  - Logging enums/macros (`NML_DBUS_LOG_*`, `NML_NMCLIENT_LOG_*`, enable checks).
  - Property coercion helpers (`_nml_coerce_property_*`).
  - Core metadata structs/macros:
    - `NMLDBusMetaIface`, `NMLDBusMetaProperty`
    - property declaration macros `NML_DBUS_META_PROPERTY_INIT_*`
    - interface init macros `NML_DBUS_META_IFACE_INIT*`
  - D-Bus object/property tracking structs (`NMLDBusObject`, `NMLDBusPropertyO`, `NMLDBusPropertyAO`) and APIs.
  - Internal `NMObject`, `NMDevice`, `NMIPConfig`, `NMDhcpConfig` class layout contracts and field-init macros.
  - Client call/notify helper declarations.
- **Dependencies:** Core GLib types, internal libnm helper headers, forward declarations across client implementation.
- **Integration role:** Defines the architecture used across all files for D-Bus-to-GObject mapping and change propagation.
- **Risks:** Highly coupled private ABI; struct/layout mismatches would be catastrophic. Not safe for external use.
- **Study notes:** Treat as the “framework header” for libnm-client internals; most implementation files are thin adapters over these primitives.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-object-private.h`
- **Purpose:** Private include gate for `nm-object.h`.
- **Important symbols/config:** private compilation guard only.
- **Dependencies:** `nm-object.h`.
- **Integration role:** Enforces internal-only use paths.
- **Risks:** None beyond intended compile-time restriction.
- **Study notes:** Minimal shim header.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-object.c`
- **Purpose:** Base abstract `NMObject` implementation handling object identity, client association, readiness checks, property-object relationship cleanup, and lifecycle logging.
- **Important symbols/config:**
  - `NMObjectPrivate`: `client`, `dbobj`.
  - Internal helpers: `_nm_object_get_dbobj`, `_nm_object_get_path`, `_nm_object_get_client`.
  - Generic property field traversal via `_NMObjectClassFieldInfo` and `_nm_object_get_private`.
  - Lifecycle methods: `register_client`, `unregister_client`, `dispose`, plus `clear_properties`.
  - Readiness/change propagation: `is_ready`, `obj_changed_notify` over `property_o` / `property_ao` fields.
  - Public properties: `path`, `client`.
- **Dependencies:** `NMLDBusObject` and property tracker APIs, `NMClient` notify queue, CList.
- **Integration role:** Common superclass contract for all libnm cached objects; central for cache attach/detach semantics.
- **Risks:**
  - Correctness relies on class-provided field metadata offsets/counts; bad offsets would corrupt memory logic.
  - Object path is immutable even after uncached removal; consumers must check `client` for liveness.
- **Study notes:** Understand this file before subclass files; it explains how subclass `property_o/ao` arrays are generically managed.

## FILE: `sources/base-system/networkmanager/src/libnm-client-impl/nm-remote-connection-private.h`
- **Purpose:** Private constants/types for remote connection initialization state.
- **Important symbols/config:**
  - `NM_REMOTE_CONNECTION_INIT_RESULT` property key string.
  - `NMRemoteConnectionInitResult` enum (`UNKNOWN/SUCCESS/ERROR/INVISIBLE`).
- **Dependencies:** none beyond private compile guard context.
- **Integration role:** Shared internal state signaling during remote connection object initialization and visibility handling.
- **Risks:** Enum semantics depend on consumers elsewhere (not shown in this chunk).
- **Study notes:** Small but likely important for async init state machine in remote-connection implementation files not included here.

