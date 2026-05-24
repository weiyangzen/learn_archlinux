# Research: sources/base-system/networkmanager/src/core/devices/tests/meson.build

Source group: `group-003955-c464f7be4c42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/core/devices/tests/meson.build`

- **Purpose**: Defines and registers unit tests for `src/core/devices/tests`; currently only builds/runs `test-lldp`.
- **Important symbols/config**:
  - `test_units = ['test-lldp']` drives which test executables are built.
  - `executable(...)` uses `libNetworkManagerTest_dep` and `test_c_flags`.
  - `test(...)` runs through `test_script` with `test_args + [exe.full_path()]` and `default_test_timeout`.
- **Dependencies**: Meson test harness variables (`test_script`, `test_args`, `default_test_timeout`) and shared NM test dependency target `libNetworkManagerTest_dep`.
- **Integration role**: Wiring layer between LLDP test source and the repo-wide test infrastructure.
- **Risks**:
  - Single-entry list means LLDP tests are easy to omit if list maintenance is missed for new device tests.
  - Behavior depends on external test wrapper variables defined elsewhere.
- **Study notes**:
  - Additions are straightforward: append new test name to `test_units` and provide `<name>.c`.
  - Per-test timeout comes from global default; long-running/network timing tests may need explicit override later.

## FILE: `sources/base-system/networkmanager/src/core/devices/tests/test-lldp.c`

- **Purpose**: End-to-end and parser-focused validation of NM LLDP handling:
  - live receive path via TAP/TUN + `NMLldpListener`
  - raw frame parse path via `nmtst_lldp_parse_from_raw`.
- **Important symbols/config**:
  - `get_lldp_neighbor(...)`: filters `aa{sv}` neighbors by chassis/port IDs and optional subtype matches.
  - Data model structs/macros:
    - `TestRecvFixture` (ifindex/fd/mac)
    - `TestRecvFrame` + `TEST_RECV_FRAME_DEFINE`
    - `TestRecvData` + `TEST_RECV_DATA_DEFINE`.
  - Test fixtures:
    - `_test_recv_fixture_setup`: creates TAP interface either through NM platform helper or direct `ioctl(TUNSETIFF)` path (randomized branch).
    - `_test_recv_fixture_teardown`: deletes created link.
  - Runtime callback:
    - `lldp_neighbors_changed` increments call count and can quit loop.
  - Core tests:
    - `test_recv`: injects raw Ethernet LLDP frames into TAP fd, runs loop, checks callback count, runs scenario-specific validator.
    - `test_parse_frames`: parses raw frame and asserts exact variant rendering.
  - Registered cases:
    - `/lldp/recv/0`, `/0_twice`, `/1`, `/2_ttl1`
    - `/lldp/parse-frames/0..3`.
- **Dependencies**:
  - GLib/GIO testing + `GVariant` APIs.
  - NM LLDP APIs/constants from `libnm-lldp/nm-lldp.h` and listener API from `devices/nm-lldp-listener.h`.
  - NM platform test helpers (`platform/tests/test-common.h`, `nm-test-utils-core.h`).
  - Linux networking primitives (`/dev/net/tun`, `TUNSETIFF`, `SIOCSIFFLAGS`, `ifreq`, `socket/ioctl`).
- **Integration role**:
  - Regression safety net for LLDP attribute extraction/mapping (destination, system fields, capabilities, management addresses, IEEE 802.1/802.3 TLVs, MUD URL sample parsing).
  - Verifies listener behavior details:
    - duplicate frame handling (`_test_recv_data0_twice` expects one callback),
    - TTL expiry removal (`_test_recv_data2_ttl1`).
- **Risks**:
  - Environment-sensitive: requires usable TUN/TAP support and sufficient privileges; otherwise tests skip.
  - Timing sensitivity: fixed loop windows (`500ms`, `5000ms`) can be flaky under load/slow CI.
  - Nondeterministic setup branch (`nmtst_get_rand_bool`) may hide path-specific failures.
  - Strict string equality against `g_variant_print(...)` output is brittle if serialization formatting/order changes.
  - Several TLVs marked “unsupported” are not asserted for absence/behavior, leaving coverage gaps.
- **Study notes**:
  - The frame fixtures double as protocol documentation; they include realistic captures and expected NM-normalized variant shape.
  - Good entry points for deeper study: `nm_lldp_listener_new`, `nm_lldp_listener_get_neighbors`, and `nmtst_lldp_parse_from_raw` implementations.
  - Attribute count assertions (for example `1 + 4 + 16`) implicitly encode expected decoded-field coverage and can catch accidental parser output changes quickly.

