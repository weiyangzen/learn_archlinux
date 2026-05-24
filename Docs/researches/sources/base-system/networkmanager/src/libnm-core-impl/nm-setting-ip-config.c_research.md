# Research: sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-ip-config.c

Source group: `group-004018-f2d03c05360a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-ip-config.c`

**Purpose**
- Implements `NMSettingIPConfig` (abstract base for IPv4/IPv6 settings) plus core value types `NMIPAddress`, `NMIPRoute`, and `NMIPRoutingRule`.
- Centralizes parsing, normalization, comparison, validation, and D-Bus/string serialization for IP addresses, routes, routing rules, DNS fields, and DHCP-related IP config properties.

**Important symbols / configuration**
- DNS option registry: `_nm_utils_dns_option_descs` with known resolver options and IPv6-only flags.
- Validators/helpers: `valid_ip()`, `valid_prefix()`, `valid_metric()`, `canonicalize_ip_binary()`.
- `NMIPAddress`: boxed type with `family`, `address`, `prefix`, per-address `attributes`; compare via `nm_ip_address_cmp_full()`.
- `NMIPRoute`: boxed type with `dest`, `prefix`, `next_hop`, `metric`, `attributes`; route-attribute schema in `ip_route_attribute_spec`.
- Route attribute validation: `nm_ip_route_attribute_validate()`, `_nm_ip_route_attribute_validate_all()` including semantic checks (`type`, `scope`, `weight`, next-hop constraints).
- `NMIPRoutingRule`: mutable/sealable boxed type with family, priority, from/to, fwmark/mask, ports, uid range, table/action, iif/oif, etc.
- Routing rule conversions:
  - D-Bus: `nm_ip_routing_rule_from_dbus()`, `nm_ip_routing_rule_to_dbus()` with `aa{sv}` schema.
  - String: `nm_ip_routing_rule_from_string()`, `nm_ip_routing_rule_to_string()` (iproute2-like, stricter behavior).
- Setting verification gate: `verify()` enforces cross-field correctness (gateway/addresses, route/rule family, DHCP IAID, DNS URI validity, reject-servers constraints, normalization errors).
- Property plumbing: `_nm_sett_info_property_override_create_array_ip_config()` defines D-Bus/GObject mappings and behavior for many `ipv4.*`/`ipv6.*` style properties.

**Dependencies**
- GLib/GObject (`GVariant`, `GHashTable`, boxed types, properties, errors).
- Linux routing constants (`linux/fib_rules.h`, route types/scopes/tables).
- NetworkManager internal helpers:
  - IP parse/format and addr utils (`nm_inet_*`, `nm_ip_addr_*`).
  - DNS URI parse/normalize (`nm_dns_uri_*`).
  - route type conversion (`nm_net_aux_rtnl_rtntype_*`).
  - setting/property framework (`nm-setting-private.h`, `_nm_properties_override_*`).

**Integration role**
- Acts as the canonical libnm-core implementation for IP config data model behavior.
- Feeds profile parsing/serialization from D-Bus and CLI-like string forms into validated internal state.
- Supplies compare/copy/enumeration logic used by setting diff/merge and normalization flows.
- Bridges deprecated legacy properties (`dns`, `addresses`, `routes`) with newer D-Bus formats (`dns-data`, structured address/route objects).

**Risks / sharp edges**
- Validation is staged: several setters accept invalid textual input and defer failure to `verify()`/explicit validate calls; callers must not assume immediate strictness.
- Attribute comparisons with `GVariant` are equality-only and not total-order (`nm_ip_address_cmp_full` docs explicitly warn).
- Strict vs non-strict parse modes for routing rules can silently skip invalid/unknown keys in non-strict mode.
- Sealed routing rules are immutable by contract; mutation APIs guard via `NM_IS_IP_ROUTING_RULE(..., FALSE)`.
- Potential bug smell: `nm_setting_ip_config_remove_dns_by_value()` fallback normalization path appears to re-search original `dns` string instead of normalized `s`.

**Study notes**
- Track semantic distinction between DNS options “unset” vs “explicitly empty” (`nm_setting_ip_config_has_dns_options`, `clear_dns_options` behavior).
- For policy routing work, focus on `nm_ip_routing_rule_validate()` and D-Bus schema table `rr_dbus_data`.
- For route tuning/support changes, modify `ip_route_attribute_spec` + `_ip_route_attribute_validate()` together to keep type/family/detail checks coherent.
- For debugging user config failures, `verify()` is the main source of property-specific error text and normalization outcomes.

