# Research: sources/base-system/networkmanager/src/libnmc-setting/nm-meta-setting-desc.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/src/libnmc-setting/nm-meta-setting-desc.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/src/libnmc-setting/nm-meta-setting-desc.c/chunk-a9c86faa3f30-00001-of-00002_research.md` |
| 2 | 262144-404600 | `Docs/researches/chunks/sources/base-system/networkmanager/src/libnmc-setting/nm-meta-setting-desc.c/chunk-a9c86faa3f30-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a9c86faa3f30-00001-of-00002`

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

### Chunk 2: `chunk-a9c86faa3f30-00002-of-00002`

## Chunk Notes: `nm-meta-setting-desc.c` (bytes `262144-404600`, chunk `2/2`)

### Purpose
This chunk is the large metadata registry for NetworkManager setting editing/CLI behavior. It defines:
- Property descriptors for many setting types (IP6, tunnels, VLAN/VXLAN, Wi-Fi, WireGuard, OVS, PPP, Team, etc.).
- Per-setting CLI initialization defaults.
- Human-facing setting names.
- The main `nm_meta_setting_infos_editor[]` table that binds setting type -> properties, valid co-settings, aliases, and init hooks.
- Meta-type accessor/completion functions used to read/display/complete setting/property data.

### Important symbols and configuration
- `property_infos_<SETTING>[]`: static arrays of `NMMetaPropertyInfo` entries.
  - Use `PROPERTY_INFO` / `PROPERTY_INFO_WITH_DESC` with per-property type objects like `_pt_gobject_int`, `_pt_multilist`, `_pt_objlist`, `_pt_gobject_enum`.
  - Rich subtype config via `DEFINE_PROPERTY_TYP_DATA*`:
    - enum/string allowed values (`values_static`, `get_gtype`, min/max),
    - list/object handlers (`add/remove/get_num/set_fcn/obj_to_str_fcn`),
    - validators (`_multilist_validate_*`, `_validate_fcn_*`),
    - display/parse formatting (`NM_META_PROPERTY_TYPE_FORMAT_*`),
    - special value nicknames (`INT_VALUE_INFOS`, `ENUM_VALUE_INFOS`).
- `_setting_init_fcn_*` functions:
  - Set CLI defaults so new profiles are immediately valid (examples: IPv4/IPv6 method `auto`, tun mode `tun`, VLAN ID `1`, Wi-Fi mode `infrastructure`, CDMA number `#777`, GSM APN `internet`).
- `SETTING_PRETTY_NAME_*` macros:
  - Localized labels for setting groups in UI/CLI.
- `nm_meta_setting_infos_editor[]`:
  - Central per-setting integration table via `SETTING_INFO` / `SETTING_INFO_EMPTY`.
  - Wires aliases (e.g., `wifi`, `ethernet`, `wifi-sec`, `olpc-mesh`), valid parts combinations, and init functions.
- Port-type compatibility:
  - `valid_settings_noport`, `valid_settings_port_*`.
  - `nm_meta_setting_info_valid_parts_for_port_type()` maps port type string to valid setting subsets and legacy port-name strings (`bond-slave`, `bridge-slave`, `ovs-slave`, `team-slave`, `vrf-slave`).
- Meta access/completion layer:
  - `_meta_type_*` functions + exported `NMMetaType` objects.
  - Secret handling: `is_secret` fields are masked unless `SHOW_SECRETS`.
  - `hide_if_default` can suppress output.
  - Completion order: property custom `complete_fcn` -> `values_fcn` -> static values.

### Dependencies
- Heavy dependency on libnm setting APIs (`nm_setting_*_*` getters/adders/removers/clearers).
- GLib/GObject (`g_object_set`, `G_N_ELEMENTS`, `G_MAXINT*`, `gboolean`, function-pointer casts).
- NetworkManager meta framework types/macros:
  - `NMMetaPropertyInfo`, `NMMetaSettingInfoEditor`, `NMMetaType`,
  - accessor flags/types (`NM_META_ACCESSOR_*`),
  - helper macros for valid-part declarations and property data typing.
- i18n/localization via `N_()`.

### Integration role
This chunk is the declarative backbone for setting introspection/editing in NM tooling (notably CLI/editor paths). It controls:
- What properties exist and how they parse/print.
- Validation hints and allowed values.
- Secrets visibility behavior.
- Tab completion candidates.
- Which setting groups can coexist for each connection/port context.
- Default initialization for newly created setting blocks.

### Risks / maintenance concerns
- High drift risk: static metadata must track libnm core property semantics exactly.
- Large repetitive tables increase chance of inconsistent aliases/validators/default nicknames.
- Backward-compat fields (`*_BLACKLIST` and `*_DENYLIST`) are both present; behavior consistency must be watched.
- Port-type mapping returns `NULL` for unknown types; callers must handle gracefully.
- Function-pointer casts in WireGuard objlist handlers indicate type-signature adaptation; fragile if API signatures evolve.
- Hidden-default/secret masking logic is centralized; flag misuse upstream can leak or hide data unexpectedly.

### Study notes
- This is a partial-file view; helper callbacks (`_set_fcn_*`, `_objlist_*`, `_pt_*`) are defined elsewhere in the file or nearby modules.
- For deeper understanding, trace:
  - construction/use of `nm_meta_setting_infos_editor`,
  - callsites of `nm_meta_setting_info_valid_parts_for_port_type()`,
  - consumers of `nm_meta_type_property_info_complete_fcn` in CLI completion paths.
- Cross-check with `nm-setting-*` classes to verify enum/value ranges and default semantics stay aligned.
