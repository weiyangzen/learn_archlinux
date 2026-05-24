# Research: sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-infiniband.c

Source group: `group-004017-cf2da6e40f08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `nm-setting-gsm.c`
**Purpose**
Implements `NMSettingGsm` (libnm-core setting) for 3GPP mobile broadband profiles: APN/auth credentials, SIM/device matching, roaming preference, MTU, and LTE initial EPS bearer options.

**Important symbols/configuration**
- Type/plumbing: `G_DEFINE_TYPE(NMSettingGsm, ...)`, `NM_SETTING_GSM_GET_PRIVATE`.
- Property surface is large (`PROP_AUTO_CONFIG` … `PROP_DEVICE_UID`) and mapped via `_nm_setting_property_define_direct_*`.
- Validation:
  - `_verify_apn()` enforces length (`<=64`) and charset (`[A-Za-z0-9._-]`), with optional empty handling.
  - `verify()` checks empty/format constraints (`number`, `username`, `network-id`, `sim-operator-id`, ids), and rejects `auto-config=true` when manual `apn/username/password` are present (normalizable error).
  - `verify_secrets()` validates password via `_nm_setting_verify_secret_string`.
  - `need_secrets()` requests `password` unless `NOT_REQUIRED` and only when username implies auth.
- Deprecated/compat behavior:
  - `number` deprecated.
  - D-Bus deprecated keys `"allowed-bands"` / `"network-type"` ignored via property override.

**Dependencies**
- Internal core/property machinery: `nm-setting-private.h`, `_nm_setting_property_*`, `_nm_setting_class_commit`.
- Validation/util APIs: `nm-utils.h`, `nm-core-enum-types.h`, `NM_CONNECTION_ERROR` domain.
- Secret handling and flags via `NMSettingSecretFlags`.

**Integration role**
Defines canonical GSM setting schema and validation used by connection profiles, D-Bus serialization, secret prompting, and profile normalization in NetworkManager/libnm.

**Risks**
- APN rules are intentionally restrictive; unusual carrier APNs may fail validation.
- `auto-config` + manual credentials conflict yields non-fatal normalization path; callers must handle `NM_SETTING_VERIFY_NORMALIZABLE_ERROR`.
- Two secret fields exist (`password`, `initial-eps-password`) but `need_secrets()` only reasons about main password here; orchestration elsewhere must cover EPS auth UX.

**Study notes**
- Cross-check with modem activation path for how `initial_eps_config` is inferred from `initial_eps_apn`.
- Track behavior difference between deprecated `number` acceptance and runtime usage (doc says user-provided value no longer used).

---

### `nm-setting-hostname.c`
**Purpose**
Implements `NMSettingHostname`, controlling how a connection can influence system hostname selection.

**Important symbols/configuration**
- Struct fields: `priority`, `from_dhcp`, `from_dns_lookup`, `only_from_default`.
- Ternary policy fields use `NMTernary` (`DEFAULT/TRUE/FALSE`) with global-config fallback semantics documented in property comments.
- Property definitions:
  - `priority`: full int32 range, default `0` (interpreted via global/default behavior).
  - `from-dhcp`, `from-dns-lookup`, `only-from-default`: direct ternary enum, `NM_SETTING_PARAM_FUZZY_IGNORE`.
- No custom `verify()` override in this file; relies on type/property constraints.

**Dependencies**
- `nm-setting-private.h` direct property get/set helpers.
- `nm-utils-private.h` and core `NMSetting` framework.
- ifcfg-rh mapping metadata embedded in comments (`HOSTNAME_*` variables).

**Integration role**
Provides per-connection policy inputs into hostname arbitration logic (outside this file), especially priority ordering and source eligibility (DHCP/reverse DNS/default-route gating).

**Risks**
- `priority` semantics are subtle (negative values exclude higher numeric priorities); misconfiguration can unintentionally suppress other connections.
- `NMTernary DEFAULT` delegates to global config; behavior may differ across systems if globals diverge.

**Study notes**
- Review hostname decision engine for tie-breaks and how IPv4/IPv6 default-route checks apply to `only-from-default`.
- Confirm ifcfg/keyfile plugins preserve ternary defaults vs explicit false.

---

### `nm-setting-hsr.c`
**Purpose**
Implements `NMSettingHsr` for HSR/PRP redundancy interfaces: two mandatory ports, multicast supervision byte, protocol mode/version, optional interlink.

**Important symbols/configuration**
- Private fields: `port1`, `port2`, `multicast_spec`, `prp`, `protocol_version`, `interlink`.
- Validation in `verify()`:
  - `port1`/`port2` must exist and pass `nm_utils_ifname_valid(..., NMU_IFACE_KERNEL, ...)`.
  - If `prp=true`, `protocol-version` must remain `DEFAULT` (explicit HSR version not allowed for PRP).
- Property constraints:
  - `multicast-spec` limited to `0..G_MAXUINT8`.
  - `protocol-version` is enum `NM_TYPE_SETTING_HSR_PROTOCOL_VERSION` (default / HSRv0 / HSRv1).
  - Several properties flagged `NM_SETTING_PARAM_INFERRABLE`.

**Dependencies**
- Linux headers: `<linux/if_ether.h>`.
- NM connection/util internals: `nm-connection-private.h`, `nm-utils.h`, `nm-utils-private.h`.
- Core property definition/commit framework.

**Integration role**
Acts as the schema/validator for userspace profile representation of kernel HSR/PRP link setup parameters before activation.

**Risks**
- No explicit check that `port1 != port2`; duplicate-port misconfig may pass here unless rejected later.
- `interlink` appears optional and not validated for ifname format in this file.
- PRP vs protocol-version coupling may surprise users expecting explicit versioning under PRP.

**Study notes**
- Inspect activation/backend code for additional semantic checks (port uniqueness, interlink constraints, kernel capability negotiation).

---

### `nm-setting-infiniband.c`
**Purpose**
Implements `NMSettingInfiniband` for IPoIB profiles: device match (`mac-address`), MTU, transport mode, partitioning (`p-key`), and parent linkage.

**Important symbols/configuration**
- Private state includes computed `virtual_iface_name[NM_IFNAMSIZ]`.
- `nm_setting_infiniband_get_virtual_interface_name()` builds `$parent.$p_key` via `nm_net_devname_infiniband()` when both set.
- `verify()` enforces:
  - `mac-address` must be valid `INFINIBAND_ALEN`.
  - `transport-mode` must be `"datagram"` or `"connected"`.
  - `parent` must be valid kernel iface name if set; requires `p_key != -1`.
  - With `p_key != -1`, require at least `parent` or `mac-address`; forbid `p_key` values `0` and `0x8000`.
  - If connection `interface-name` is set for software IB, it must equal derived virtual iface name (or be unset) -> normalizable error.
  - `mtu <= NM_INFINIBAND_MAX_MTU` (currently shared max for both modes) -> normalizable error when exceeded.
- Property metadata includes ifcfg-rh/keyfile mapping docs and inferrable flags.

**Dependencies**
- Linux headers: `<linux/if_infiniband.h>`.
- Platform/base helpers: `libnm-platform/nmp-base.h`.
- Connection setting cross-check: `nm-setting-connection.h`.
- Utility validators: hwaddr/ifname/string helpers from `nm-utils*`.

**Integration role**
Central validation and schema contract for IB profile persistence, plugin parsing, and activation preflight (especially p-key virtual interface naming constraints).

**Risks**
- Mixed fatal vs normalizable errors require callers to distinguish hard invalid from auto-fixable profile issues.
- P_Key semantics (full-membership bit and interface-name implications) are easy to misconfigure across tooling.
- Transport-mode is free-form string constrained only at verify-time, so malformed imports rely on verification path being executed.

**Study notes**
- Follow how normalization rewrites/clears `connection.interface-name` for software IB.
- Compare plugin import/export behavior for `PKEY_ID` vs `PKEY_ID_NM` and membership-bit handling.

