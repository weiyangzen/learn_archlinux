## `nm-meta-setting-desc.c` (chunk `a9c86faa3f30-00001-of-00002`)  

### Purpose
This chunk implements a large part of nmcli’s metadata-driven setting adapter: it converts between CLI text and `NMSetting` GObject properties, including parsing, validation, formatting, completion hints, and property schema registration (`NMMetaPropertyInfo` tables).

### Important symbols and configuration
- Core conversion helpers:
  - `_get_fcn_*` / `_set_fcn_*` families (generic + per-setting special cases).
  - `_value_strsplit()`, `_value_str_as_index_list()` for token/list parsing.
  - `_parse_ip_address()`, `_parse_ip_route()` for IP object parsing.
- Property-type descriptors:
  - `_pt_gobject_*`, `_pt_multilist`, `_pt_objlist`, `_pt_ethtool`, `_pt_cert_8021x`, etc.
  - `set_supports_remove` controls `set` vs `+`/`-` semantics.
- Metadata registration:
  - `PROPERTY_INFO_*` macros build `NMMetaPropertyInfo` arrays per setting type (`802_1X`, `BOND`, `CONNECTION`, `IP4_CONFIG`, `ETHTOOL`, etc.).
  - Nested property metadata for bond options (`meta_nested_property_infos_bond`).
- Formatting/enum helpers:
  - `secret_flags_to_string()`, `vlan_flags_to_string()`, `dcb_flags_to_string()`, enum/int range helpers (`nm_meta_property_*_get_range`).

### Dependencies
- Heavy GLib/GObject usage (`GValue`, `GParamSpec`, `GHashTable`, `GBytes`, string utilities).
- NetworkManager core APIs (`NMSetting*`, IP/route/rule objects, ethtool/vlan/team/wireguard/sriov helpers).
- nmcli support libs (`nm-client-utils`, VPN helpers, enum/secret/uuid utility APIs).
- Linux headers for link-layer constants (`if_ether`, `if_infiniband`).

### Integration role
- Acts as the central bridge between nmcli user input and NetworkManager setting objects.
- Defines user-facing behaviors for:
  - parsing syntax,
  - accepted aliases/enums,
  - auto-completion candidates,
  - default/unset semantics,
  - per-field warnings/errors.
- The property tables in this file are effectively part of nmcli’s command surface contract.

### Risks and notable issues
- Explicit TODO/FIXME debt:
  - `_multilist_validate_fcn_is_domain()` is a stub (`//FIXME: implement`).
  - `_value_strsplit()` notes incomplete escaping behavior for some modes.
  - `_set_fcn_objlist()` notes non-transactional updates (partial apply on multi-item failure).
- Complex default/empty/unset coercion (`RETURN_STR_EMPTYUNSET`, whitespace tricks) is subtle and regression-prone.
- Many setting-specific branches increase risk of inconsistent behavior across property types.
- This chunk ends mid-definition (`property_infos_IP4_CONFIG`), so full behavior for later properties is not visible here.

### Study notes
- Read this file in two passes:
  1. Generic machinery (`_get/_set` helpers, split/parse/validate utilities, `_pt_*` descriptors).
  2. Per-setting metadata tables (`property_infos_*`) to see how generic machinery is bound.
- For changes, verify both directions:
  - parse/set path,
  - get/format path (parsable vs pretty),
  plus completion and default detection.
- Pay close attention to modifier semantics (`set`, `+`, `-`) and remove-by-index behavior for list/object-list fields.
