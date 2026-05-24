# Research: sources/base-system/networkmanager/src/libnm-core-aux-intern/tests/test-libnm-core-utils.c

Source group: `group-004011-3e7b05136a94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/networkmanager/src/libnm-core-aux-intern/tests/meson.build](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-core-aux-intern/tests/meson.build)
- **Purpose**: Defines and registers the `test-libnm-core-utils` unit test executable for libnm core utility validation logic.
- **Important symbols/config**:
  - `executable('test-libnm-core-utils', 'test-libnm-core-utils.c', ...)`
  - `include_directories: [libnm_core_aux_intern_inc]`
  - `link_with`: internal libs (`libnm_core_aux_intern`, `libnm_core_impl`, `libnm_base`, `libnm_crypto`, etc.)
  - `dependencies`: public/system deps (`libnm_client_public_dep`, `libnm_core_public_dep`, `uuid_dep`, `glib_dep`, `dl_dep`)
  - `test(..., args: test_args + [exe.full_path()], timeout: default_test_timeout)`
- **Dependencies**: Mix of internal NetworkManager static/shared components plus GLib/UUID/dlopen-related deps needed for runtime behavior coverage.
- **Integration role**: Connects this test source into Meson’s test graph so it runs with project-wide `meson test`.
- **Risks**:
  - Heavy `link_with` list can hide over-coupling; test may pass due to broad linkage rather than strict API boundaries.
  - Timeout is shared default; slow CI environments may intermittently fail if default is tight.
- **Study notes**:
  - Good place to check test surface area growth over time (new utils should appear here or in sibling test targets).
  - If test starts failing at link stage, this file is the first dependency map to inspect.

### [sources/base-system/networkmanager/src/libnm-core-aux-intern/tests/test-libnm-core-utils.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/libnm-core-aux-intern/tests/test-libnm-core-utils.c)
- **Purpose**: Unit-tests validation helpers for shared DHCP settings in libnm core utils:
  - `nm_utils_validate_shared_dhcp_range(...)`
  - `nm_utils_validate_shared_dhcp_lease_time(...)`
- **Important symbols/configuration**:
  - GLib test framework via `g_test_add_func`, `g_assert`, `g_assert_error`, `g_test_run`.
  - Test harness macros/init: `NMTST_DEFINE()`, `nmtst_init(&argc, &argv, TRUE)`.
  - Error contract checks: `NM_CONNECTION_ERROR` + `NM_CONNECTION_ERROR_INVALID_PROPERTY`.
  - Lease-time boundaries use `NM_MIN_FINITE_LEASE_TIME`, `NM_MAX_FINITE_LEASE_TIME`, and `G_MAXINT32` (infinite lease case).
  - Address fixtures created with `nm_ip_address_new(AF_INET, "...", 24, ...)` in `GPtrArray`.
- **Dependencies**:
  - Internal headers: `nm-libnm-core-utils.h`, `nm-errors.h`.
  - Test/glib helpers: `nm-default-glib-i18n-prog.h`, `nm-test-utils.h`.
  - Runtime GLib object/error/collection utilities.
- **Integration role**:
  - Encodes behavioral contract for DHCP shared mode validation.
  - Protects parser correctness, subnet containment logic, ordering constraints, and lease-time policy limits.
- **Risks**:
  - IPv4-only coverage (`AF_INET`); no IPv6 behavior expectations documented here.
  - `invalid_null_range_for_empty_addresses` name suggests null-range case, but call passes non-empty range string; naming/intent mismatch can confuse maintenance.
  - Duplicate-behavior cases (`invalid_null_range_for_empty_addresses` and `any_range_invalid_for_empty_addresses`) may reduce signal/noise.
  - No checks of specific error messages/details, only domain/code.
- **Study notes**:
  - Effective edge coverage: empty string, null input, malformed tokens, inverted ranges, out-of-subnet ranges, and numeric lease boundaries.
  - If core validation logic changes, this file acts as the definitive expected behavior list for shared DHCP range/time acceptance rules.

