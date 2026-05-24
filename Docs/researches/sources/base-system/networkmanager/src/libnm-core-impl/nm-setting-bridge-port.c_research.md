# Research: sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-bridge-port.c

Source group: `group-004015-c00ea878c137`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `nm-setting-bond.c`

- **Purpose**
  - Implements `NMSettingBond` (`NMSetting` subclass) for Linux bond connection options, including option storage, validation, normalization, D-Bus/property mapping, compare behavior, and verification rules before activation.

- **Important symbols / configuration**
  - `valid_options_lst`: canonical option names; **ordering matters** (`mode` must stay first; relied on elsewhere).
  - `OptionMeta` + `_get_option_meta(...)`: central schema (type, default, min/max, enum list) for each bond option.
  - `_bond_option_unsupp_mode(...)` + `_nm_setting_bond_option_supported(...)`: per-bond-mode option compatibility mask.
  - `_bond_get_option_normalized(...)`: policy layer that rewrites effective values (for example `active_slave` aliasing, ARP vs `miimon`, `balance-slb` implying `xmit_hash_policy=vlan+srcmac`, dynamic default for `ad_actor_system`).
  - `verify(...)`: cross-option and mode consistency checks, split into fatal vs `NM_SETTING_VERIFY_NORMALIZABLE`.
  - `compare_fcn_options(...)`: inferrable compare ignores volatile keys like `fail_over_mac` and `active_slave`.

- **Dependencies**
  - GLib/GObject (`GHashTable`, properties, object lifecycle).
  - NM internals: option parsing, error domains, mode/policy helpers, D-Bus conversion hooks, interface-name verification.
  - Linux/network helpers (`ETH_ALEN`, IPv4/IPv6 parsing, ifname/MAC validators).

- **Integration role**
  - Source of truth for bond option semantics in libnm-core.
  - Feeds both client-side validation APIs (`nm_setting_bond_validate_option`) and connection verification path (`nm_connection_verify()`).
  - Controls what values get serialized/applied versus merely accepted/stored.

- **Risks / sharp edges**
  - Policy normalization can differ from user-entered values; debugging requires checking **normalized** output, not raw map.
  - `add_option()` intentionally skips validation (post-1.30 behavior); invalid data can sit until verify-time.
  - Option compatibility is distributed between metadata + mode masks + verify logic; easy regression surface when adding options.
  - Alias/deprecation handling (`active_slave` vs `primary`) can surprise tooling that expects one canonical key only.

- **Study notes**
  - Read in this order: metadata tables → `_bond_get_option_normalized()` → `verify()` fatal/normalizable split.
  - Track how defaults depend on mode (`ad_actor_system`) and how mode gating is enforced twice (normalization + verify).

---

## `nm-setting-bridge-port.c`

- **Purpose**
  - Implements `NMSettingBridgePort` for per-port bridge settings (STP priority/cost, hairpin mode, VLAN membership list) with verification and D-Bus mapping.

- **Important symbols / configuration**
  - Private fields: `priority`, `path_cost`, `hairpin_mode`, `vlans`.
  - VLAN mutators/accessors: `add/get/remove/clear` and `remove_vlan_by_vid`.
  - `_nm_setting_bridge_port_sort_vlans(...)`: deterministic ordering + change notification.
  - `verify(...)`:
    - Validates `connection.port-type == "bridge"` when present.
    - Validates VLAN list twice: strict then normalizable canonicalization check.
  - `PROP_VLANS` uses boxed `GPtrArray` of `NMBridgeVlan` with copy/seal semantics.

- **Dependencies**
  - Relies heavily on shared bridge VLAN utilities/types (`NMBridgeVlan`, `_nm_utils_bridge_vlan_verify_list`, compare helpers).
  - NM connection setting linkage (`NMSettingConnection`, port-type checks).
  - GLib container/property system.

- **Integration role**
  - Represents bridge **slave/port** side policy, complementary to `NMSettingBridge` (bridge master).
  - Ensures per-port VLAN config is structurally valid and serializable.

- **Risks / sharp edges**
  - VLAN ordering may change after sort/normalize; callers should not depend on insertion order.
  - Port-type coupling means this setting is invalid in mismatched profile types.
  - Mutators notify on every change; bulk updates may trigger repeated notify churn unless batched externally.

- **Study notes**
  - Compare VLAN handling with `nm-setting-bridge.c`; behavior is intentionally parallel.
  - Pay attention to seal/ref ownership rules when passing `NMBridgeVlan` objects.

---

## `nm-setting-bridge.c`

- **Purpose**
  - Implements `NMSettingBridge` for bridge master configuration, plus the shared `NMBridgeVlan` value type (lifecycle, parsing, formatting, comparison, sealing).

- **Important symbols / configuration**
  - `NMBridgeVlan` API:
    - Create/clone/ref/unref (`nm_bridge_vlan_new`, `_new_clone`, refcount thread-safe since 1.42).
    - Flags (`pvid`, `untagged`, `sealed`) and validation invariants (PVID only for single VID).
    - String conversion (`nm_bridge_vlan_to_str`, `nm_bridge_vlan_from_str`).
  - Bridge setting properties span STP timers, MAC/group addresses, multicast controls, VLAN filtering protocol/stats/default PVID, VLAN list.
  - `verify(...)`:
    - MAC/link-local/group/protocol/value checks.
    - STP-sensitive range checks (`check_range(...)` with zero handling when STP off).
    - `group_forward_mask` reserved-bit restriction.
    - VLAN list validation strict + normalizable.
    - Normalizable warning path for missing wired setting.

- **Dependencies**
  - GLib/GObject and NM property-definition macros.
  - Kernel-level assumptions (`ETH_ALEN`, bridge semantics).
  - Shared NM bridge VLAN utility helpers for D-Bus and verification.

- **Integration role**
  - Canonical bridge-master schema used by libnm clients/daemon for serialization, validation, and normalization.
  - Provides reusable VLAN object model consumed by both bridge and bridge-port settings.

- **Risks / sharp edges**
  - Many numeric knobs with kernel-coupled constraints; range errors are common misconfiguration source.
  - Some failures are normalizable, not fatal; caller behavior depends on whether normalization is applied.
  - `multicast_hash_max` requires power-of-two, easy to violate with arbitrary values.
  - Sealed VLAN objects are immutable by contract; mutating after seal is a bug pattern.

- **Study notes**
  - Treat `NMBridgeVlan` as foundational: understand it before port/master setting flows.
  - For troubleshooting, separate hard validation failures from normalizable canonicalization mismatches.

---

## `nm-setting-cdma.c`

- **Purpose**
  - Implements `NMSettingCdma` for CDMA/EVDO connection credentials and dialing parameters (`number`, `username`, `password`, `mtu`), including secret handling hooks.

- **Important symbols / configuration**
  - Core verify rules:
    - `number` is required and must be non-empty.
    - `username`, if present, must not be empty.
  - Secret logic:
    - `verify_secrets(...)` validates password string form.
    - `need_secrets(...)` requests `password` only when username exists and flags do not mark it as not-required (and depending on re-request mode).
  - Property definitions include secret flags and fuzzy-ignore `mtu`.

- **Dependencies**
  - NM setting secret framework (`NMSettingSecretFlags`, `_nm_setting_verify_secret_string`).
  - GLib/GObject property system and NM error domains.

- **Integration role**
  - Specialized mobile-broadband setting participating in generic NM verify + secret-agent workflows.

- **Risks / sharp edges**
  - `number` docs mention provider default (`#777`), but verify still enforces non-empty property presence in this layer; callers must ensure expected defaulting behavior upstream.
  - Empty-string vs missing is distinguished and produces different error classes.
  - Secret request behavior depends on both `username` presence and flags; can cause surprising prompts if flags are mis-set.

- **Study notes**
  - Focus on `verify`, `verify_secrets`, `need_secrets` interplay; this file is small but policy-dense around secret prompting.

