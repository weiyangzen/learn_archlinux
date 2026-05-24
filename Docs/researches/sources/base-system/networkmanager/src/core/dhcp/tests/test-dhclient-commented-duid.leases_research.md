# Research: sources/base-system/networkmanager/src/core/dhcp/tests/test-dhclient-commented-duid.leases

Source group: `group-003965-2f340bcd9a51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/core/dhcp/tests/meson.build`
- **Purpose**: Defines DHCP unit test build/run targets for this directory.
- **Important symbols/configuration**:
  - `test_units = ['test-dhcp-dhclient', 'test-dhcp-utils']`.
  - Per-test `executable(...)` using `libNetworkManagerTest_dep` and `test_c_flags`.
  - Registers each test via `test('dhcp/' + test_unit, test_script, args: test_args + [exe.full_path()], timeout: default_test_timeout)`.
- **Dependencies**: Meson test harness variables from higher-level build (`libNetworkManagerTest_dep`, `test_script`, `test_args`, `default_test_timeout`).
- **Integration role**: Entry point that makes both DHCP C test binaries part of CI/test runs.
- **Risks**: Tight coupling to shared test harness variables; missing or renamed test source files will fail configure/build.
- **Study notes**: If adding DHCP tests, extend `test_units`; naming convention maps directly to `<name>.c`.

## FILE: `sources/base-system/networkmanager/src/core/dhcp/tests/test-dhclient-commented-duid.leases`
- **Purpose**: Fixture lease file containing a commented-out `default-duid`.
- **Important symbols/configuration**:
  - `#default-duid "...";` intentionally disabled.
- **Dependencies**: Consumed by `test_read_commented_duid_from_leasefile()` in `test-dhcp-dhclient.c`.
- **Integration role**: Verifies parser ignores commented DUID lines and returns no DUID.
- **Risks**: Parser behavior around leading whitespace/comments could differ if format handling changes.
- **Study notes**: Useful negative test for lease-file DUID extraction logic.

## FILE: `sources/base-system/networkmanager/src/core/dhcp/tests/test-dhclient-duid.leases`
- **Purpose**: Fixture lease file with an active `default-duid`.
- **Important symbols/configuration**:
  - `default-duid "\000\001...";` octal-escaped binary DUID string.
- **Dependencies**: Consumed by `test_read_duid_from_leasefile()` in `test-dhcp-dhclient.c`.
- **Integration role**: Gold fixture for lease DUID read/unescape path.
- **Risks**: Exact escaped encoding must match parser expectations; edits can silently break byte-level assertions.
- **Study notes**: Pair this with commented fixture to understand positive/negative DUID discovery behavior.

## FILE: `sources/base-system/networkmanager/src/core/dhcp/tests/test-dhcp-dhclient.c`
- **Purpose**: Comprehensive behavioral tests for dhclient config generation and DUID read/write/escape logic.
- **Important symbols/configuration**:
  - Core helper: `test_config(...)` wraps `nm_dhcp_dhclient_create_config(...)` and validates generated text + optional `new_client_id`.
  - DUID helpers under test: `nm_dhcp_dhclient_unescape_duid`, `nm_dhcp_dhclient_escape_duid`, `nm_dhcp_dhclient_read_duid`, `nm_dhcp_dhclient_save_duid`.
  - Constants:
    - `TEST_DIR` for fixture file lookup.
    - `TEST_MUDURL` validates DHCP MUD URL option injection (`option mudurl code 161`).
  - Key test domains:
    - client-id parsing/override/retention/removal (`none`, hex, escaped, ascii-like).
    - hostname/FQDN semantics for IPv4/IPv6 and override precedence.
    - preservation/normalization of `request`/`also request` and interface blocks.
    - structured dhclient config parsing resilience.
    - DUID read/write with replacement, comment handling, CRLF preservation, and `enforce_duid` behavior updating `dhcp6.client-id`.
- **Dependencies**:
  - DHCP internals: `dhcp/nm-dhcp-dhclient-utils.h`, `dhcp/nm-dhcp-utils.h`.
  - NetworkManager core/test infra: `nm-utils.h`, `nm-platform.h`, `nm-test-utils-core.h`.
  - GLib test framework (`g_test_add_func`, assertions, `GBytes`).
- **Integration role**: Protects NM’s dhclient backend from regressions in generated config correctness and lease DUID lifecycle handling.
- **Risks**:
  - String-literal golden-output tests are brittle to formatting/order-only changes.
  - Very large multiline fixtures make intent harder to maintain and review.
  - Subtle parsing behavior (escaped octal, mixed line endings, block scoping) is easy to regress without targeted assertions.
- **Study notes**:
  - Start with `test_config()` call sites to map expected policy rules.
  - Then trace to implementation of `nm_dhcp_dhclient_create_config()` and DUID helpers for exact transform logic.
  - `main()` test registration paths (`/dhcp/dhclient/...`) provide a clean functional index.

## FILE: `sources/base-system/networkmanager/src/core/dhcp/tests/test-dhcp-utils.c`
- **Purpose**: Tests DHCP option parsing into `NML3ConfigData` and option-table integrity for IPv4/IPv6 DHCP metadata.
- **Important symbols/configuration**:
  - `_ip4_config_from_options(...)` central helper invoking `nm_dhcp_utils_ip4_config_from_options(...)`.
  - `Option` + `fill_table(...)` build synthetic DHCP option maps.
  - `generic_options` baseline input set reused across scenarios.
  - Coverage areas:
    - IPv4 address/gateway/MTU/DNS/search domains/route extraction.
    - WINS and vendor metered flag (`ANDROID_METERED`).
    - RFC3397 search list parser incl. compression pointers and malformed data handling.
    - classless static route parsing across formats:
      - dhclient custom (`rfc3442_classless_static_routes`)
      - dhcpcd/CIDR (`classless_static_routes`)
      - Fedora dhclient variant
      - invalid route fallback + warning expectations.
    - missing subnet-mask classful-prefix fallback (A/B/C behavior) vs classless mask preservation.
    - client-id string-to-bytes conversion (`nm_dhcp_utils_client_id_string_to_bytes`).
    - DHCP option registry sanity (`nm_dhcp_option_find`, uniqueness/prefix checks).
- **Dependencies**:
  - DHCP parser modules: `dhcp/nm-dhcp-utils.h`, `dhcp/nm-dhcp-options.h`.
  - L3 data model/platform structs: `nm-platform.h`, `NML3ConfigData`.
  - Test/logging helpers/macros from `nm-test-utils-core.h`.
- **Integration role**: Validates translation from raw DHCP client-provided option strings into NM’s internal L3 config model used for runtime networking.
- **Risks**:
  - Relies on warning-string matching (`NMTST_EXPECT_NM_WARN`), fragile if log text changes.
  - Route ordering assumptions are explicit; implementation reorder could break tests without semantic regression.
  - Heavy synthetic inputs may miss real-world client quirks not represented here.
- **Study notes**:
  - Use route-focused tests to understand precedence/fallback between classless and legacy static routes.
  - `test_parse_search_list()` is the best focused reference for DNS search list compression edge cases.
  - Option-list integrity test provides a guardrail for extending DHCP option catalogs.

