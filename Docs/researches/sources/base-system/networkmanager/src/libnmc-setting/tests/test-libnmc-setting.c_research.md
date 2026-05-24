# Research: sources/base-system/networkmanager/src/libnmc-setting/tests/test-libnmc-setting.c

Source group: `group-004075-e49221312815`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnmc-setting/tests/meson.build`

- **Purpose**: Defines and registers the `test-libnmc-setting` unit-test executable for `libnmc-setting`.
- **Important symbols/config**:
  - `executable('test-libnmc-setting', 'test-libnmc-setting.c', ...)`
  - `dependencies`: `libnm_dep`, `glib_dep`
  - `link_with`: multiple internal NM libs (`libnmc_setting`, `libnmc_base`, core/base/log/aux helpers, `libc_siphash`)
  - `test(..., test_script, args: test_args + [exe.full_path()])` integrates with shared test runner wrapper.
- **Dependencies**: GLib test framework and many NetworkManager internal static/shared components.
- **Integration role**: Build-system glue that ensures this test binary is linked with the same internal utility layers used by production code paths.
- **Risks**:
  - Heavy `link_with` list increases coupling; missing/reordered libs can cause link or runtime symbol issues.
  - Test behavior may depend on `test_script`/`test_args` conventions outside this file.
- **Study notes**: If tests fail only in CI, inspect global Meson test harness variables and link-order/platform differences first.

## `sources/base-system/networkmanager/src/libnmc-setting/tests/test-libnmc-setting.c`

- **Purpose**: Validates `libnmc-setting` metadata consistency, WireGuard config import behavior, and passwd-file secret parsing.
- **Important symbols/config**:
  - `test_client_meta_check()`: audits `nm_meta_setting_infos` and `nm_meta_setting_infos_editor` invariants, property uniqueness, lookup APIs.
  - `test_client_import_wireguard_test{0,1,2,3}()` + `..._missing()`: exercises `nm_conn_wireguard_import()` success and specific failure modes.
  - Macro harness `_do_test_parse_passwd_file(...)`: fuzzes optional error-pointer handling and validates `nmc_utils_parse_passwd_file()`.
  - `main()`: registers GLib test paths under `/client/...`.
- **Dependencies**:
  - NetworkManager client/meta APIs (`nm-meta-setting-access.h`, VPN/client utils).
  - GLib/GObject testing (`g_assert*`, `GType`, `GHashTable`).
  - Test utility macros (`nmtst_*`, `NMTST_DEFINE`).
- **Integration role**: Regression guard for CLI/client-side setting model integrity and parser compatibility with WireGuard/conf secrets formats.
- **Risks**:
  - Assertions against exact error message prefixes/suffixes are brittle to wording changes.
  - Metadata tests assume array ordering and sentinel layout; refactors can break tests without semantic regressions.
  - References `wg-missing.conf` (not in provided manifest), so completeness depends on external fixture presence.
- **Study notes**: This file is a good map of expected parser semantics and meta-model contracts; use test names as entry points when changing import/parsing code.

## `sources/base-system/networkmanager/src/libnmc-setting/tests/wg-test0.conf`

- **Purpose**: Positive WireGuard fixture with one interface and three peers.
- **Important symbols/config**:
  - `[Interface]`: valid base64 `PrivateKey`, `ListenPort=51820`, `Address`, `DNS`.
  - Three `[Peer]` blocks covering IPv4 endpoint, IPv6 endpoint, and hostname endpoint.
  - `AllowedIPs` includes both host routes and broader subnet.
- **Dependencies**: Consumed by `test_client_import_wireguard_test0()`.
- **Integration role**: Canonical “valid mixed-format input” fixture to verify full import mapping into NM settings/peers.
- **Risks**: Hard-coded key/endpoint/order expectations in tests mean fixture edits require synchronized assertion updates.
- **Study notes**: Useful reference for supported endpoint/address syntaxes and multi-peer parsing behavior.

## `sources/base-system/networkmanager/src/libnmc-setting/tests/wg-test1.conf`

- **Purpose**: Negative fixture for invalid private key handling.
- **Important symbols/config**:
  - `[Interface]`
  - `PrivateKey = bad` intentionally malformed.
- **Dependencies**: Used by `test_client_import_wireguard_test1()`.
- **Integration role**: Confirms import rejects invalid secret material with `NM_UTILS_ERROR_INVALID_ARGUMENT` and line-aware diagnostics.
- **Risks**: Depends on error text shape (`"invalid secret 'PrivateKey'"`) and line number suffix.
- **Study notes**: Minimal fixture to isolate key validation path independent of peer parsing.

## `sources/base-system/networkmanager/src/libnmc-setting/tests/wg-test2.conf`

- **Purpose**: Negative fixture for unknown section handling.
- **Important symbols/config**:
  - Valid `[Interface]` block followed by invalid section `[Beer]`.
- **Dependencies**: Used by `test_client_import_wireguard_test2()`.
- **Integration role**: Verifies parser rejects unrecognized stanza headers and reports the expected offending line.
- **Risks**: Error-location assertions can shift if parser preprocessing/blank-line handling changes.
- **Study notes**: Demonstrates strict section-name contract (`[Interface]`/`[Peer]` only in this test context).

## `sources/base-system/networkmanager/src/libnmc-setting/tests/wg-test3.conf`

- **Purpose**: Negative fixture for out-of-range `ListenPort`.
- **Important symbols/config**:
  - `ListenPort = 666666666` (invalid numeric range).
- **Dependencies**: Used by `test_client_import_wireguard_test3()`.
- **Integration role**: Ensures numeric validation catches overflow/invalid port values during WireGuard import.
- **Risks**: Test couples to exact error-prefix string and source line reference.
- **Study notes**: Good probe for integer parsing and bounds-check logic in config import pipeline.

