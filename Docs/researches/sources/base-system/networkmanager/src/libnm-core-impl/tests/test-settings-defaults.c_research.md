# Research: sources/base-system/networkmanager/src/libnm-core-impl/tests/test-settings-defaults.c

Source group: `group-004029-67de9601eafd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/libnm-core-impl/tests/test-setting.c`

**Purpose**
- Large integration-style unit test suite for `libnm-core` setting objects: parsing, verification, normalization, equality, D-Bus/keyfile roundtrips, and metadata invariants.
- Exercises many setting families in one place (`802.1x`, bond, DCB, team/team-port, ethtool, SR-IOV, bridge VLAN, tc config, WireGuard, routing rules, DNS, ranges, 6lowpan, etc.).

**Important symbols/configuration**
- Core helpers: `_connection_new_from_dbus_strict()`, `_do_test_connection_uuid()`, `_check_team_setting()`, `test_roundtrip_conversion()`.
- Key macros/constants: `TEST_CERT_DIR`, `DCB_FLAGS_ALL`, `TEST_FLAG`, `TEST_APP_PRIORITY`, `TEST_PRIORITY_VALID`, `_PROP_IDX_PACK`.
- Compile/runtime gating:
  - `WITH_JANSSON` / `JANSSON_SONAME` checks for JSON-backed team parsing (`nm_json_vt()`).
  - Extensive randomized coverage via `nmtst_get_rand_*` and randomized comparison/normalization paths.
- Serialization coverage:
  - D-Bus flags (`NM_CONNECTION_SERIALIZE_ALL`, `...WITH_NON_SECRET`, `...WITH_SECRETS`, `...ONLY_SECRETS`).
  - Keyfile write/read roundtrips (`nm_keyfile_write`, `nm_keyfile_read`).

**Dependencies**
- GLib/GObject test framework (`g_test_add_func`, assertions, `GVariant`, `GBytes`, `GKeyFile`).
- Internal/libnm APIs from many modules (`nm-setting-*`, `nm-connection`, tc/sriov/wireguard helpers, metadata internals).
- Linux networking headers (`pkt_sched`, `if_ether`, `if_infiniband`) for constants/handle encoding.

**Integration role**
- Acts as a regression net across setting subsystems and their shared conversion paths.
- `main()` registers many test paths under `/libnm/...`; this file is a central “cross-setting contract” test target in CI.

**Risks / fragility**
- Randomized test branches can hide non-deterministic failures and make debugging harder.
- Heavy use of internal/private symbols means refactors in internals can break tests even without behavioral regressions.
- Some assertions rely on exact normalized string output (JSON/keyfile/D-Bus), so formatting or normalization strategy changes can cause churn.
- Global toggling (`_nm_utils_is_manager_process`) may couple tests if isolation assumptions break.

**Study notes**
- For behavior changes, start from failing test family in `main()` path names (good domain grouping).
- Follow helper funnels first (`test_roundtrip_conversion`, `_check_team_setting`, `_connection_new_from_dbus_strict`) to understand shared invariants.
- If touching secrets handling, focus on WireGuard sections (`_rndt_wg_peers_*`, `test_wireguard_to_dbus`) and serialization flag semantics.

---

## FILE: `sources/base-system/networkmanager/src/libnm-core-impl/tests/test-settings-defaults.c`

**Purpose**
- Verifies that fundamental GObject properties of core `NMSetting*` types initialize to declared defaults.
- Special-cases `NM_SETTING_NAME` to ensure runtime setting name matches expected setting type name.

**Important symbols/configuration**
- `test_defaults(GType type, const char *name)`:
  - Creates setting instance.
  - Iterates `g_object_class_list_properties`.
  - Compares property value against default via `g_param_value_set_default` / `g_param_value_defaults`.
- `defaults()` enumerates tested setting classes (connection, 802.1x, cdma, gsm, ip4/ip6, ppp, pppoe, serial, vpn, wired, wireless, wireless-security).
- Only fundamental types are checked; non-fundamental property types are skipped by design.

**Dependencies**
- GLib/GObject property system and value APIs.
- Public `nm-setting-*` type definitions and names.
- `nm-test-utils` harness (`NMTST_DEFINE`, `nmtst_init`).

**Integration role**
- Fast sanity check protecting default-value contracts for commonly used setting types.
- Registered as a single test case `/libnm/defaults` in `main()`.

**Risks / limitations**
- Skipping non-fundamental property types leaves some default-state behavior untested (containers/complex types).
- Confirms defaults at GObject layer; does not validate normalization or cross-setting semantics.

**Study notes**
- Useful first check when adding/changing properties on existing setting classes.
- Pair with `test-setting.c` when default changes interact with serialization/verification rules.

