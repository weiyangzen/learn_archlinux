# Research: sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-connection.c

Source group: `group-004016-954ac68d77b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-connection.c`

- **Purpose**: Implements `NMSettingConnection`, the core setting present in every `NMConnection`; defines generic profile identity, activation behavior, ownership/permissions, controller/port relationships, and many cross-cutting policy knobs.
- **Important symbols/config**:
  - `NMSettingConnectionPrivate` stores all connection-wide fields (`id`, `uuid`, `type`, `autoconnect*`, `metered`, DNS knobs, MPTCP flags, ping gating, etc.).
  - Permission model via `Permission`, `PERM_TYPE_USER`, `_permission_set_stale_parse()`, `nm_setting_connection_add/remove_permission*()`.
  - Port/controller compatibility logic in `_nm_connection_detect_port_type_full()`.
  - Main validator `verify()` includes strict errors vs `NM_SETTING_VERIFY_NORMALIZABLE(_ERROR)` paths.
  - Legacy aliases: `master`↔`controller`, `slave-type`↔`port-type`, `autoconnect-slaves`↔`autoconnect-ports`, with DBus compatibility shims.
  - Property registration in `nm_setting_connection_class_init()` is extensive and drives DBus type mapping, comparison behavior, deprecation markers, and defaults.
- **Dependencies**:
  - Core internals (`nm-setting-private`, `nm-connection-private`, property macro framework).
  - Other setting types for cross-validation (OVS, bridge/team/bond/VLAN, IP config).
  - Utility libraries (`nm-uuid`, `nm-utils`, `nm-sd-utils-shared` for HTTPS URL validation).
- **Integration role**:
  - Central schema/validation anchor for all profile types.
  - Enforces consistency between `connection.*` and type-specific settings before activation or persistence.
  - Bridges old/new property names for API/DBus compatibility.
- **Risks**:
  - Very high complexity in `verify()`; easy to introduce regressions when adding properties.
  - Alias handling (`master/controller`, `slave/port`) is compatibility-sensitive.
  - “Normalizable” vs fatal error behavior is subtle and affects auto-fix/normalization flows.
  - Permission parser intentionally keeps invalid entries as `PERM_TYPE_INVALID`; consumers must handle this correctly.
- **Study notes**:
  - Read `verify()` in two passes: fatal checks first, then normalizable checks.
  - Track `_nm_setting_property_define_*` metadata to understand wire format and defaults.
  - For behavior changes, audit both direct getter/setter APIs and DBus transform hooks.

---

### `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-dcb.c`

- **Purpose**: Implements `NMSettingDcb` for Data Center Bridging (FCoE/iSCSI/FIP, PFC, priority groups, bandwidth maps).
- **Important symbols/config**:
  - `NMSettingDcbPrivate` contains multiple fixed-size (8-entry) per-priority/group arrays.
  - Validation helpers: `check_dcb_flags()`, `check_uint_array()`, `check_priority()`.
  - `verify()` enforces flag legality, per-element ranges, and group-bandwidth sum=100 where required.
  - GObject array marshalling helpers convert between internal `guint[8]` and boxed `GArray`, plus DBus `"au"` fixed arrays.
- **Dependencies**:
  - `nm-setting-private` property system and DBus conversion hooks.
  - Enum types from `nm-core-enum-types`.
- **Integration role**:
  - Encapsulates low-level DCB policy into a connection setting consumable by NM core/backends.
  - Keeps serialization format stable across libnm and DBus.
- **Risks**:
  - `FIXME: sum bandwidths in each group` indicates incomplete semantic validation.
  - Requires strict length/type assumptions for array properties; malformed callers can trigger guard failures.
  - Many fields only meaningful when corresponding `*_flags` include `ENABLE`; misconfiguration is common.
- **Study notes**:
  - Treat this as “schema + validator + marshaller” more than behavioral logic.
  - Cross-check ifcfg-rh variable mapping comments when troubleshooting profile import/export issues.

---

### `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-dummy.c`

- **Purpose**: Minimal `NMSettingDummy` implementation for dummy interfaces.
- **Important symbols/config**:
  - Only meaningful logic is `verify()` calling `_nm_connection_verify_required_interface_name()`.
  - No private data or custom properties.
- **Dependencies**:
  - Connection validation helper from `nm-connection-private`.
- **Integration role**:
  - Marker setting for `dummy` connection type with required interface-name constraint.
- **Risks**:
  - Behavior entirely delegated to shared helper; changes there directly impact dummy profile validity.
- **Study notes**:
  - Good reference for the smallest possible `NMSetting` implementation pattern (`verify` + `_nm_setting_class_commit`).

---

### `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-ethtool.c`

- **Purpose**: Implements `NMSettingEthtool`, a generic option bag for ethtool-related driver/hardware tuning (features, coalesce, ring, channels, EEE, pause, FEC).
- **Important symbols/config**:
  - Option classification helpers `nm_ethtool_optname_is_*()` wrap `NMEthtoolID` metadata lookups.
  - Legacy feature APIs (`get/set/clear_feature*`) now delegate to generic `nm_setting_option_*`.
  - `verify()` validates each option name, variant type, and semantic constraints:
    - adaptive coalesce options must be `0/1`.
    - `pause-autoneg` cannot be enabled when explicit pause rx/tx options are set.
    - FEC mode bitmask must be valid (not `NONE`, not out of enum space).
  - `get_variant_type()` is used by generic setting gendata machinery for dynamic type validation.
- **Dependencies**:
  - `libnm-base` ethtool ID/type utilities (`nm-ethtool-base`, `nm-ethtool-utils-base`).
  - Generic option framework in `NMSetting`.
- **Integration role**:
  - Acts as a flexible key/value schema validated against centralized ethtool metadata.
  - Supports forward-compatible extension by adding new `NMEthtoolID` entries rather than new struct fields.
- **Risks**:
  - Runtime validation depends on correct `NMEthtoolID` tables; mismatches break accepted options.
  - Mixed boolean/uint32 semantics per option require strict variant typing by callers.
- **Study notes**:
  - Focus on metadata-driven design: option registry controls accepted names/types/categories.
  - Prefer modern `nm_setting_option_*` APIs; older feature-specific wrappers are deprecated.

---

### `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-generic.c`

- **Purpose**: Implements `NMSettingGeneric` for unrecognized/generic device types, mainly with optional device-handler support.
- **Important symbols/config**:
  - Single property: `device-handler`.
  - `verify()` enforces handler naming rules (`[A-Za-z0-9._-]`, not empty/not starting with `.`).
  - If `device-handler` is set, connection must include `connection.interface-name`.
- **Dependencies**:
  - `nm-setting-connection` for cross-setting interface-name requirement.
- **Integration role**:
  - Enables “virtual generic” activation path where dispatcher handler creates/deletes device.
- **Risks**:
  - Misconfigured handler names fail validation early.
  - Missing `connection` setting or interface-name blocks activation when handler is used.
- **Study notes**:
  - This file is mostly policy gatekeeping around dispatcher-based generic device lifecycle.

---

### `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-geneve.c`

- **Purpose**: Implements `NMSettingGeneve` for GENEVE tunnel configuration.
- **Important symbols/config**:
  - Core properties: `id` (VNI), `remote` (required IP), `destination-port` (default `6081`), `tos`, `ttl`, `df`.
  - `verify()` requires `id != 0`, `remote` present, and `remote` parsable as IPv4/IPv6 (`nm_inet_parse_bin(AF_UNSPEC, ...)`).
  - Property definitions constrain ranges:
    - `id`: `0..(2^24-1)` (verify additionally disallows zero).
    - `destination-port`: `0..65535`.
    - `tos`: `0..255`.
    - `ttl`: `-1..255`.
    - `df`: enum `UNSET/SET/INHERIT`.
- **Dependencies**:
  - `nm-utils` for IP parsing.
  - Standard setting/property framework.
- **Integration role**:
  - Adds a first-class tunnel setting type (`NM_META_SETTING_TYPE_GENEVE`) to the common libnm schema and validation pipeline.
- **Risks**:
  - Potential subtle mismatch: docs mention “inherit” semantics for TOS/TTL while storage is numeric; consumers must interpret values consistently.
  - `id` property defaults to zero but zero is invalid at verify time; callers must always set it explicitly.
- **Study notes**:
  - Newer setting (`Since: 1.58`), so compatibility and downstream tooling coverage should be reviewed when integrating.

