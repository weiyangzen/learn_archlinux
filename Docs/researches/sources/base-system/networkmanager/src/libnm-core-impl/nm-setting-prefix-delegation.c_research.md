# Research: sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-prefix-delegation.c

Source group: `group-004020-7342658c0f8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `nm-setting-ovs-dpdk.c`
- **Purpose:** Implements `NMSettingOvsDpdk`, the OVS-interface subtype settings for DPDK-backed interfaces (`devargs`, RX/TX queue sizing, LSC interrupt mode).
- **Important symbols/configuration:** `struct _NMSettingOvsDpdk`; getters (`nm_setting_ovs_dpdk_get_*`); `verify()` enforces `n-rxq-desc`/`n-txq-desc` as power-of-two when non-zero; properties defined via `_nm_setting_property_define_direct_*`; `lsc-interrupt` uses enum `NMSettingOvsDpdkLscInterrupt`.
- **Dependencies:** `nm-setting-private.h` property/metadata machinery; `nm-utils-private.h` (`nm_utils_is_power_of_two`); connection error domain/constants from `nm-connection-private.h`.
- **Integration role:** Participates in libnm setting registration through `_nm_setting_class_commit(... NM_META_SETTING_TYPE_OVS_DPDK ...)`; validation gates malformed profile data before D-Bus/apply paths.
- **Risks:** Upper/lower bounds are macro-enforced in property specs, but hardware support is only documented, not runtime-validated here; zero means “unspecified/default in OVS,” which may surprise callers expecting explicit values.
- **Study notes:** Pair with OVS interface type logic in `nm-setting-ovs-interface.c` (DPDK subtype consistency is enforced there).

### `nm-setting-ovs-external-ids.c`
- **Purpose:** Implements `NMSettingOvsExternalIDs`, a string map (`a{ss}`) for OVS `external-ids`.
- **Important symbols/configuration:** Key/value validators (`nm_setting_ovs_external_ids_check_key`, `_check_val`); reserved prefix reject (`"NM."`); key count limit `MAX_NUM_KEYS=256`; mutable map API (`get_data`, `set_data`, `get_data_keys`); verify path and compare function (`compare_fcn_data`).
- **Dependencies:** GLib hash tables; shared connection-type validator `_nm_setting_ovs_verify_connection_type` (also used by OVS other-config); D-Bus conversion helpers (`_nm_utils_strdict_from_dbus`, gprop dbus adapters).
- **Integration role:** Encodes/decodes OVS metadata dictionaries for connection profiles; constrains usage to OVS bridge/port/interface or OVS system-interface contexts.
- **Risks:** Validation is intentionally stricter than possible OVS tolerance; map copies on get/set can be expensive for large dictionaries; `MAX_NUM_KEYS` hard-limit may reject large external automation payloads.
- **Study notes:** Nearly a template sibling of `nm-setting-ovs-other-config.c`; shared verify helper centralizes allowed attachment contexts.

### `nm-setting-ovs-interface.c`
- **Purpose:** Implements `NMSettingOvsInterface`, including interface `type` normalization/verification and OpenFlow `ofport-request`.
- **Important symbols/configuration:** Core routine `_nm_setting_ovs_interface_verify_interface_type(...)`; allowed types: `internal/system/patch/dpdk`; auto-normalization path can inject missing type/setting; `verify()` also requires `connection.controller` and `port-type=ovs-port` when present.
- **Dependencies:** `nm-connection-private.h`/`nm-setting-connection.h` for connection metadata and subtype detection; references OVS patch/DPDK setting names for cross-setting consistency.
- **Integration role:** Acts as the OVS interface policy hub, ensuring profile-level coherence between `connection.type`, `ovs-interface.type`, and presence of subtype settings (`ovs-patch`, `ovs-dpdk`).
- **Risks:** Behavior differs in normalize vs strict-verify mode (returns `NM_SETTING_VERIFY_NORMALIZABLE*` cases); missing `connection.type` is fatal (explicitness required).
- **Study notes:** Read this before changing OVS subtype behavior; it is the canonical constraint point rather than individual subtype files.

### `nm-setting-ovs-other-config.c`
- **Purpose:** Implements `NMSettingOvsOtherConfig`, a string map for OVS `other_config` entries.
- **Important symbols/configuration:** Data map management mirrors external-ids (`get/set/keys`, boxed `GHashTable` property); `verify()` checks key/value validity (`nm_setting_ovs_other_config_check_key/val`), max 256 entries, and allowed connection context.
- **Dependencies:** Shared OVS connection-type validator `_nm_setting_ovs_verify_connection_type`; D-Bus string-dict conversion helpers.
- **Integration role:** Exposes low-level OVS daemon tuning hooks through NM profiles while still enforcing structural sanity and context restrictions.
- **Risks:** Key/value semantics are largely delegated to OVS docs/runtime; NM only enforces generic format/size constraints, so semantic misconfiguration can still pass.
- **Study notes:** Functionally parallel to external-ids; review both together when adjusting dict serialization or limits.

### `nm-setting-ovs-patch.c`
- **Purpose:** Implements `NMSettingOvsPatch`, the OVS patch-interface subtype carrying `peer`.
- **Important symbols/configuration:** Single property `peer`; `verify()` requires connection interface name, presence of `peer`, and OVS-valid ifname syntax (`nm_utils_ifname_valid(..., NMU_IFACE_OVS, ...)`).
- **Dependencies:** Connection-level helper `_nm_connection_verify_required_interface_name`; name validation from NM utils.
- **Integration role:** Supplies patch-port endpoint metadata used with `ovs-interface.type=patch` and corresponding peer configuration.
- **Risks:** Only local validation is done; reciprocal peer correctness (“other side must point back”) is documented but not enforced across profiles here.
- **Study notes:** Cross-profile consistency likely depends on higher-level orchestration, not this setting validator.

### `nm-setting-ovs-port.c`
- **Purpose:** Implements `NMSettingOvsPort` for OVS port properties: VLAN mode/tag/trunks, LACP, bonding delays/mode.
- **Important symbols/configuration:** Trunk range API (`add/remove/get/clear`), sort helper (`_nm_setting_ovs_port_sort_trunks`), validators (`verify_trunks`, `verify_trunks_normalizable`), allowed enums-as-strings for `vlan_mode/lacp/bond_mode`; tag range enforcement.
- **Dependencies:** `NMRange` utilities (`nm_range_cmp/ref/unref`), D-Bus range converters (`_nm_utils_ranges_to/from_dbus`), connection setting checks for controller and `port-type=ovs-bridge`.
- **Integration role:** Encodes OVS L2 port behavior and trunk VLAN policy; emits normalizable-verify status when trunks are valid but unsorted.
- **Risks:** Duplicate VLAN detection expands each range element-by-element (cost rises with broad ranges); doc text says tag range 0-4095 while runtime rejects `>=4095` (effective 0-4094).
- **Study notes:** Important subtlety: unsorted trunk ranges are treated as normalizable, not hard-fail.

### `nm-setting-ppp.c`
- **Purpose:** Implements `NMSettingPpp` for PPP daemon behavior and auth/compression/encryption/link-monitoring options.
- **Important symbols/configuration:** Many direct boolean/uint32 properties in private struct; `verify()` currently enforces MRU range (128..16384 when non-zero) and dependency `lcp-echo-failure` requires non-zero `lcp-echo-interval`.
- **Dependencies:** libnm property-definition macros and standard NM error reporting.
- **Integration role:** Supplies PPP profile knobs consumed by PPP-capable connection types (PPPoE, mobile broadband, etc.).
- **Risks:** Several properties are marked fuzzy-ignore, so comparisons/reapply semantics can be non-obvious; validation is intentionally partial (“let pppd evaluate?” comment).
- **Study notes:** Check property flags (`INFERRABLE`, `FUZZY_IGNORE`, etc.) to understand merge/compare behavior in profile lifecycle operations.

### `nm-setting-pppoe.c`
- **Purpose:** Implements `NMSettingPppoe` credentials/target settings for PPP-over-Ethernet sessions.
- **Important symbols/configuration:** Properties: `parent`, `service`, `username`, `password`, `password-flags`; `verify()` enforces non-empty username, non-empty-if-present service, and valid kernel iface name for `parent`; `need_secrets()` requests `password` unless present or flagged not-required.
- **Dependencies:** Secret flag enums/types, iface-name validation (`nm_utils_ifname_valid_kernel`), PPP setting linkage by include-level coupling.
- **Integration role:** Front-door PPPoE profile validator plus secret negotiation provider for agent/UI workflows.
- **Risks:** Empty-string handling differs from NULL and is explicitly rejected for critical fields; incorrect secret flags can suppress password prompting unexpectedly.
- **Study notes:** Secret acquisition behavior is centralized in `need_secrets()`, useful for debugging activation prompts.

### `nm-setting-prefix-delegation.c`
- **Purpose:** Implements `NMSettingPrefixDelegation` for downstream IPv6 prefix-delegation subnet selection.
- **Important symbols/configuration:** Single int64 property `subnet-id` with range `-1..G_MAXUINT32`; `-1` means auto-pick subnet ID.
- **Dependencies:** Core setting/property framework; no custom `verify()` override (range enforcement via property spec).
- **Integration role:** Minimal metadata carrier for PD-capable workflows, committed as `NM_META_SETTING_TYPE_PREFIX_DELEGATION`.
- **Risks:** No extra semantic checks here (e.g., collision/availability), so runtime components must handle allocation conflicts.
- **Study notes:** Good example of “property-spec-only” validation with no custom class logic.

### `nm-setting-private.h`
- **Purpose:** Internal backbone for libnm setting/connection implementation: private structs, type checks, verify/serialize hooks, property metadata macros, and utility declarations.
- **Important symbols/configuration:** `NMSettingClass` virtuals (`verify`, `need_secrets`, dbus init/serialize, aggregate, etc.); `NMConnectionPrivate`; property flags (`NM_SETTING_PARAM_INFERRABLE`, `..._REAPPLY_IMMEDIATELY`, etc.); direct-property macro family (`_define_direct_*`); `_nm_setting_class_commit`; `NMRange` struct.
- **Dependencies:** Core NM meta-setting infrastructure (`nm-core-internal.h`), GLib/GObject, numerous NM setting headers.
- **Integration role:** Defines how all concrete setting files register schema, serialization behavior, comparisons, and validation semantics.
- **Risks:** Macro-heavy API has strong compile-time contracts; incorrect offsets/types can cause subtle ABI/runtime issues; enum-property compatibility rules are nuanced (`direct_enum` vs `direct_real_enum`).
- **Study notes:** This header explains most patterns visible in the other files; reading macro comments is key to understanding backward-compat and D-Bus mapping choices.

### `nm-setting-proxy.c`
- **Purpose:** Implements `NMSettingProxy` for PAC-based proxy policy (`method`, browser-only mode, PAC URL/script).
- **Important symbols/configuration:** `verify()` restricts method to `none|auto`; forbids `pac-url`/`pac-script` when method is `none`; PAC script checks size (<=1 MiB), UTF-8, and presence of `FindProxyForURL`.
- **Dependencies:** NM utils/string helpers, property framework; proxy method enum constants.
- **Integration role:** Provides per-connection proxy metadata likely consumed by resolver/PAC runner integration layers.
- **Risks:** PAC script validation is structural only (substring presence), not JavaScript correctness/safety; error prefix for invalid method points to `pac-url`, which can mislead diagnostics.
- **Study notes:** Method gating is the main behavior; direct properties otherwise have straightforward storage semantics.

### `nm-setting-serial.c`
- **Purpose:** Implements `NMSettingSerial` for low-level serial link parameters (baud/bits/parity/stopbits/send-delay).
- **Important symbols/configuration:** Custom parity D-Bus conversion (`byte` values `'E'`, `'o'`, `'n'`) via `parity_to_dbus_fcn` and `parity_from_dbus`; parity handled by custom get/set, others by direct property helpers.
- **Dependencies:** Property framework plus custom D-Bus property override wiring (`NM_SETT_INFO_PROPERT_TYPE_DBUS` with gprop converter).
- **Integration role:** Shared serial transport setting for modem-like connection types where serial link framing parameters matter.
- **Risks:** No custom `verify()` beyond param-spec bounds; parity encoding preserves legacy representations, so migration/debug requires awareness of byte-vs-enum mapping.
- **Study notes:** Useful reference for implementing non-standard D-Bus encoding on an otherwise direct property model.

