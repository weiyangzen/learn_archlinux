# Research: sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/nms-ifcfg-rh-storage.c

Source group: `group-003980-ff6ce2a1c84c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/nms-ifcfg-rh-reader.c`

- **Purpose**
  - Core parser/translator for `ifcfg-rh` profiles into normalized `NMConnection` objects.
  - Handles type detection (ethernet/wifi/bond/team/vlan/bridge/infiniband), IP4/IP6 settings, routes/rules, security (WEP/WPA/802.1x), and advanced per-device settings (SR-IOV, tc, DCB, ethtool, match/user/proxy/hostname).

- **Important symbols/configuration**
  - Entry points: `connection_from_file()`, `nmtst_connection_from_file()`, main logic in `connection_from_file_full()`.
  - Type constructors: `*_connection_from_ifcfg()` and `make_*_setting()` families.
  - Route parsing engine: `parse_route_line()`, `read_route_file_parse()`, plus legacy/new route syntax handling.
  - Secret/cert handling: `_secret_*`, `_cert_*`, `fill_8021x()`, EAP reader table `eap_readers[]`.
  - Global behavior toggles from files: `NM_CONTROLLED`, `TYPE`/`DEVICETYPE`, `BOOTPROTO`, `DEFROUTE`/`IPV6_DEFROUTE`, route/rule file presence, `KEY_MGMT`, `BONDING_OPTS`, bridge/vlan/team keys, ethtool options.

- **Dependencies**
  - Heavy use of NetworkManager core settings APIs (`nm-setting-*`, `nm_connection_*`, `nm_ip_route_*`, `nm_ip_routing_rule_*`).
  - ifcfg parser utilities (`shvarFile`, `svGetValue*`, `utils_*` helpers in ifcfg-rh modules).
  - Platform probes (`nm_platform_link_get_by_ifname`) for wifi detection fallback.
  - GLib object/error/memory patterns throughout.

- **Integration role**
  - Converts on-disk RHEL-style config into in-memory canonical NM profile objects used by the ifcfg-rh plugin.
  - Emits warnings for degraded/partial compatibility paths rather than hard-failing in many legacy/unknown-option cases.
  - Normalizes final object with `nm_connection_normalize()` before handing off.

- **Risks / noteworthy edge cases**
  - Parser intentionally tolerates many malformed/unknown route lines/options; can hide config drift.
  - Mixed legacy compatibility paths (global `/etc/sysconfig/network`, alias files, shadow key files) increase behavior complexity.
  - Security data handling depends on `_FLAGS` semantics; mis-set flags can silently suppress secret reads.
  - Potential code smells visible in snippet:
    - Route type token list appears to concatenate `"broadcast"` and `"multicast"` due to missing comma (would break `multicast` recognition).
    - `parse_8021x_phase2_auth()` warns twice on `num_auth > 1`; second warning likely intended `num_autheap > 1`.

- **Study notes**
  - Best reading path: start at `connection_from_file_full()`, then drill into:
    1. type selection,
    2. `make_connection_setting()`,
    3. `make_ip4_setting()` / `make_ip6_setting()`,
    4. type-specific `*_connection_from_ifcfg()`,
    5. security stack (`make_wireless_security_setting()` → `fill_8021x()`).
  - Route/rule behavior is central for correctness in policy-routing environments; verify interactions with `utils_has_complex_routes()`.

---

## FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/nms-ifcfg-rh-reader.h`

- **Purpose**
  - Public interface for the ifcfg reader module.

- **Important symbols**
  - `connection_from_file(...)`: production parser API (includes `out_ignore_error` behavior channel).
  - `nmtst_connection_from_file(...)`: test-oriented variant allowing injected network file and forced type.

- **Dependencies**
  - Exposes `NMConnection` and GLib error/bool types.

- **Integration role**
  - Boundary between ifcfg-rh plugin logic and the large parser implementation in `nms-ifcfg-rh-reader.c`.

- **Risks / study notes**
  - API has multiple out-params (`out_unhandled`, `error`, `out_ignore_error`), so caller contract must be followed carefully to avoid ambiguous outcomes.

---

## FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/nms-ifcfg-rh-storage.c`

- **Purpose**
  - Implements `NMSIfcfgRHStorage`, the plugin’s storage object that wraps parsed connection/unhandled metadata and file mtime ordering.

- **Important symbols/configuration**
  - GObject type: `NMSIfcfgRHStorage` (`G_DEFINE_TYPE` over `NMSettingsStorage`).
  - Constructors:
    - `nms_ifcfg_rh_storage_new_connection(...)`
    - `nms_ifcfg_rh_storage_new_unhandled(...)`
  - Content lifecycle:
    - `nms_ifcfg_rh_storage_copy_content()`
    - `nms_ifcfg_rh_storage_steal_connection()`
    - `nms_ifcfg_rh_storage_destroy()`
  - Ordering comparator `cmp_fcn()` prioritizes newer `stat_mtime`, then filename.

- **Dependencies**
  - NM settings storage framework (`NMSettingsStorage`), NM connection validation/assert helpers, plugin type `NMSIfcfgRHPlugin`.

- **Integration role**
  - Holds the parsed result from reader layer and supports plugin-level merging/replacement semantics based on file identity and timestamps.
  - Distinguishes handled connections from unhandled specs (`unmanaged_spec`, `unrecognized_spec`).

- **Risks / study notes**
  - Correctness depends on timestamp ordering assumptions; clock skew or coarse mtime resolution could affect precedence.
  - `_storage_clear()` unlinks list nodes and drops refs; caller must avoid double-destroy patterns outside provided API.

---

## FILE: `sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/nms-ifcfg-rh-storage.h`

- **Purpose**
  - Declares `NMSIfcfgRHStorage` structure and lifecycle/helpers.

- **Important symbols**
  - Struct fields: `connection`, `unmanaged_spec`, `unrecognized_spec`, `stat_mtime`, `dirty`.
  - Factory APIs and utility APIs:
    - `nms_ifcfg_rh_storage_new_connection()`
    - `nms_ifcfg_rh_storage_new_unhandled()`
    - `nms_ifcfg_rh_storage_equal_type()`
    - `nms_ifcfg_rh_storage_copy_content()`
    - `nms_ifcfg_rh_storage_steal_connection()`
  - Inline accessors forwarding to base storage: `get_uuid_opt()`, `get_filename()`.

- **Dependencies**
  - `NMSettingsStorage`, `NMConnection`, `c-list`, GLib type macros.

- **Integration role**
  - Defines the data contract used by ifcfg-rh plugin internals to track per-file profile state and unhandled device specs.

- **Risks / study notes**
  - `dirty` bit exists in struct but behavior is external; follow plugin code to understand writeback/update triggers.

