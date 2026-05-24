# Research: sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-tc-config.c

Source group: `group-004021-1e080cf916f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `nm-setting-sriov.c`
- **Purpose:** Implements `NMSettingSriov` and boxed `NMSriovVF` to model SR-IOV connection state (VF count, per-VF attributes/VLANs, eswitch knobs, autoprobe, preserve-on-down), plus D-Bus serialization/parsing and validation.
- **Important symbols/config:**
  - `NMSettingSriov` fields: `total_vfs`, `vfs`, `autoprobe_drivers`, `preserve_on_down`, `eswitch_*`.
  - `NMSriovVF`: `index`, attribute hash (`GVariant` values), VLAN set (`VFVlan` with `id/qos/protocol`).
  - `_nm_sriov_vf_attribute_spec[]` defines accepted VF attributes and types (`mac`, `spoof-check`, `trust`, tx rates; `"vlans"` marked D-Bus synthetic).
  - `verify()` enforces VF index bounds, uniqueness, per-VF attribute validity, and sorted order (unsorted is `NM_SETTING_VERIFY_NORMALIZABLE`).
- **Dependencies:** GLib (`GPtrArray`, `GHashTable`, `GVariant`), internal NM helpers (`nm_utils_hwaddr_valid`, `nm_strdict_get_keys`, property override/DBus glue), enums from `nm-core-enum-types.h`.
- **Integration role:** Core schema layer for NM SR-IOV profile handling; bridges API/object properties with D-Bus `"aa{sv}"` and ifcfg-rh mappings.
- **Risks/edge cases:**
  - VLAN ID cache (`vf->vlan_ids`) is lazily built via const-cast; not thread-safe if shared concurrently.
  - Code structure supports multiple VLANs per VF while comments note kernel currently supports one; caller assumptions may diverge from runtime behavior.
  - Unknown VF attrs from D-Bus can be stored, then later rejected by verify path.
- **Study notes:** Follow path `nm_sriov_vf_set_attribute()` → `_nm_sriov_vf_attribute_validate_all()` → `verify()`; also `vfs_to_dbus()/vfs_from_dbus()` for exact on-wire shape.

### `nm-setting-tc-config.c`
- **Purpose:** Implements Traffic Control setting (`NMSettingTCConfig`) and boxed value types for qdiscs, actions, and filters (`NMTCQdisc`, `NMTCAction`, `NMTCTfilter`), including compare/hash, duplicate handling, and D-Bus conversion.
- **Important symbols/config:**
  - `NMTCQdisc`: `kind`, `handle`, `parent`, attribute dict.
  - `NMTCAction`: `kind`, attribute dict.
  - `NMTCTfilter`: `kind`, `handle`, `parent`, optional `action`.
  - `verify()` detects duplicates using hash tables keyed by `_nm_tc_qdisc_hash`/`_nm_tc_tfilter_hash`.
  - D-Bus format for qdiscs/tfilters is `"aa{sv}"`; action nested as vardict under `"action"`.
- **Dependencies:** GLib containers/variants, Linux `pkt_sched.h` for TC constants, NM hash and named-value helpers, property override framework.
- **Integration role:** Canonical in-memory and on-wire representation for NM’s `tc` setting (applied on activation, cleared when empty as documented).
- **Risks/edge cases:**
  - Hash functions intentionally ignore non-basic `GVariant` payload details in places (collision risk -> performance, not correctness, because equality check is authoritative).
  - Variant parsers skip invalid items silently (commented-out warnings), which can hide malformed input origins.
  - Object equality for filter action depends on `nm_tc_action_equal`, so subtle attribute type mismatches matter.
- **Study notes:** Compare `_qdiscs_from_variant()` and `_tfilters_from_variant()` parsing behavior; review duplicate semantics in `add_*` APIs vs `verify()`.

### `nm-setting-team-port.c`
- **Purpose:** `NMSettingTeamPort` wrapper around shared `NMTeamSetting` backend for per-port teamd parameters and link watchers.
- **Important symbols/config:**
  - Private `team_setting` holds all effective values.
  - `_maybe_changed` macros route backend change bitmask to GObject notifications.
  - Properties include `config`, queue/prio/sticky/LACP values, and `link-watchers`.
  - `verify()` enforces connection `port-type == "team"` when present and delegates deep checks to `nm_team_setting_verify()`.
- **Dependencies:** `nm-team-utils` backend, NM connection/setting internals, GLib boxed arrays for watcher lists.
- **Integration role:** Exposes team port config both as raw JSON (`config`) and structured properties, with D-Bus init/serialization delegated through team helpers.
- **Risks/edge cases:**
  - Dual-source model (`config` JSON + structured attributes) can create precedence/merge complexity; behavior is determined by `nm_team_setting_*` internals.
  - `compare_fcn_config` relaxes matching under `INFERRABLE`, which may treat differing configs as equivalent in assume/match flows.
- **Study notes:** Track lifecycle through `init_from_dbus()` and `duplicate_copy_properties()`; both rely on backend reset functions, not manual field copying.

### `nm-setting-team.c`
- **Purpose:** Implements team controller setting (`NMSettingTeam`) and the reusable `NMTeamLinkWatcher` boxed type family (ethtool/nsna_ping/arp_ping).
- **Important symbols/config:**
  - `NMTeamLinkWatcher` tagged-union storage with constructors validating ranges and host string safety.
  - Thread-safe watcher refcounting since 1.20 (`g_atomic_int_*`).
  - Team setting properties cover runner, notifier/rejoin, tx hash/balancer, LACP-related integers, and shared link-watchers list.
  - `verify()` requires interface-name constraints (`_nm_connection_verify_required_interface_name`) and validates through `nm_team_setting_verify`.
- **Dependencies:** `nm-team-utils` (central parser/storage/verify), NM connection internals, GLib/GObject property framework.
- **Integration role:** Main user-facing team controller schema; serializes through common team property-to-dbus helper and supports legacy `"interface-name"` D-Bus compatibility override.
- **Risks/edge cases:**
  - Like team-port, relaxed `compare_fcn_config` for `INFERRABLE` may mask config diffs in assumption scenarios.
  - Watcher constructors reject many characters in hosts; strict validation may surprise callers expecting broader hostname forms.
- **Study notes:** Start with watcher constructors + `nm_team_link_watcher_cmp/equal`, then inspect how `_maybe_changed` maps backend change bitmasks into setting notifications.

### `nm-setting-tun.c`
- **Purpose:** Defines `NMSettingTun` for TUN/TAP profile properties (`mode`, `owner`, `group`, `pi`, `vnet_hdr`, `multi_queue`) with direct-property storage.
- **Important symbols/config:**
  - Private fields in `NMSettingTunPrivate`; getters are thin.
  - `verify()` checks mode enum membership and validates `owner/group` as numeric IDs in `[0, G_MAXUINT32-1]`.
  - Properties marked mostly `NM_SETTING_PARAM_INFERRABLE`.
- **Dependencies:** NM direct-property helper macros, connection error framework, utility integer parser.
- **Integration role:** Schema and validation layer used before device activation/config application for tun/tap links.
- **Risks/edge cases:**
  - `owner/group` are stored as strings but semantically numeric IDs; invalid textual values fail late in verify.
  - Allows empty strings at property level (`direct_string_allow_empty`), but verify then rejects non-numeric content.
- **Study notes:** This file is intentionally lean: behavior is largely in property metadata + verify, not custom serialization code.

### `nm-setting-user.c`
- **Purpose:** Implements user metadata setting as key/value dictionary (`NMSettingUser:data`) with strict key/value validation and invalid-entry tracking.
- **Important symbols/config:**
  - `MAX_NUM_KEYS` = 256.
  - `nm_setting_user_check_key()` enforces UTF-8, length <=255, restricted charset, required dot namespace, no `".."`.
  - `nm_setting_user_check_val()` enforces non-NULL UTF-8 and size <=8 KiB.
  - Private state splits valid `data` vs `data_invalid` when set through generic property path.
- **Dependencies:** GLib hash tables, NM strdict helpers, setting property/D-Bus conversion helpers (`a{ss}`).
- **Integration role:** Safe extensibility channel for arbitrary user data attached to connections; NM itself treats payload as opaque.
- **Risks/edge cases:**
  - Setting via `set_data()` purges previously collected `data_invalid`; behavior can hide earlier parse issues once any valid mutation occurs.
  - Cached `keys` array must be invalidated on mutations; file handles this explicitly (`nm_clear_g_free(&priv->keys)`), so bugs here would desync enumeration.
- **Study notes:** Distinguish API paths: `nm_setting_user_set_data()` validates eagerly, while raw GObject `PROP_DATA` accepts mixed input then verify reports invalids.

### `nm-setting-veth.c`
- **Purpose:** Defines `NMSettingVeth` with mandatory `peer` interface name.
- **Important symbols/config:**
  - Single private field `peer`.
  - `verify()` enforces presence, kernel-style interface-name validity (`nm_utils_ifname_valid(..., NMU_IFACE_KERNEL, ...)`), and required connection interface-name constraints.
  - Property created via direct string macro (`direct_string_allow_empty = TRUE`) but verify enforces meaningful value.
- **Dependencies:** NM interface-name validator, connection verify helper, standard property framework.
- **Integration role:** Minimal schema gate for veth endpoint pairing in NM connection profiles.
- **Risks/edge cases:**
  - Property layer permits empty string, but verify rejects invalid names; callers relying only on set success can be surprised at commit/activation time.
- **Study notes:** This module is intentionally narrow; most behavior is centralized in shared validators and connection verification helpers.

