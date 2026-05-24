# Research: sources/base-system/iwd/autotests/testAdHoc/failure_test.py

Source group: `group-003385-dcbf8713f3b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testAdHoc/adhoc_test.py`
- **Purpose:** Validates successful ad-hoc (IBSS) connection between two radios, both via Python API on both ends and a mixed mode where one peer is driven by `iwctl` CLI.
- **Important symbols/config:**
  - `Test.validate_connection(wd, client=False)`: core flow for setup, start, wait, and link checks.
  - `IWD(True)`: creates/attaches test controller.
  - `dev.start_adhoc("AdHocNetwork", "secret123")`: secured ad-hoc startup.
  - `AdHocDevice(dev2.device_path)`: wraps CLI-started peer back into DBus object model.
  - `wd.wait_for_object_condition(...)`: synchronization on `started` and `connected_peers`.
  - `tearDownClass -> IWD.clear_storage()`: state cleanup across runs.
- **Dependencies:**
  - Internal test utilities: `../util/iwd.py`, `config.ctx`, `testutil`.
  - External command path in client mode: `iwctl` invoked through `ctx.start_process`.
  - Python `unittest`.
- **Integration role:** Acts as the “happy path” coverage for ad-hoc security + API/CLI interoperability under the iwd autotest harness.
- **Risks/observations:**
  - After starting `adhoc2`, code waits again on `adhoc1`’s `started` flag; likely copy-paste and may miss validating `adhoc2.started`.
  - Hardcoded SSID/passphrase can limit scenario breadth.
  - Relies on timing/event stability of DBus state propagation.
- **Study notes:** Compare with other iwd test suites for negative auth cases and explicit `adhoc2` readiness checks.

### `sources/base-system/iwd/autotests/testAdHoc/failure_test.py`
- **Purpose:** Intended to validate ad-hoc connection failure on passphrase mismatch.
- **Important symbols/config:**
  - `validate_connection`: starts two peers with different keys (`secret123` vs `InvalidPassword`).
  - `#TODO: This test is unfinished.` plus commented assertions.
- **Dependencies:**
  - Same harness modules (`iwd`, `IWD`, `testutil`), plus `sleep`.
- **Integration role:** Placeholder for negative-path security validation, but currently weak/no real assertion coverage.
- **Risks/observations:**
  - Test may pass without proving failure behavior (no assertions).
  - `sleep(1)` is brittle and not condition-based.
  - Dead imports (`time`, `testutil` currently unused due to commented code).
- **Study notes:** Add explicit failure conditions (e.g., peer not present in `connected_peers`, timeout-based non-connection expectation, interface state expectations).

### `sources/base-system/iwd/autotests/testAdHoc/hw.conf`
- **Purpose:** Declares hardware/setup requirements for this ad-hoc test group.
- **Important configuration:**
  - `num_radios=2`: requires two wireless radios/interfaces.
  - `start_iwd=0`: harness should not auto-start iwd.
- **Dependencies:** Consumed by autotest runner/environment orchestration.
- **Integration role:** Ensures test preconditions match ad-hoc peer-to-peer topology and startup model.
- **Risks/observations:**
  - Environment-dependent: insufficient radios will invalidate suite.
  - `start_iwd=0` requires tests/harness to reliably initialize iwd elsewhere.
- **Study notes:** Verify how `IWD(True)` interacts with `start_iwd=0` in the surrounding harness.

### `sources/base-system/iwd/autotests/testAdHoc/open_test.py`
- **Purpose:** Validates successful **open** ad-hoc connection (no passphrase) between two radios.
- **Important symbols/config:**
  - `dev.start_adhoc("AdHocNetwork")`: open network mode.
  - Condition checks for `started` and reciprocal `connected_peers`.
  - `testutil.test_iface_operstate` and `testutil.test_ifaces_connected`: link-level verification.
- **Dependencies:**
  - Internal harness modules `iwd`, `IWD`, `testutil`.
  - Python `unittest`.
- **Integration role:** Complements `adhoc_test.py` by covering open-network behavior (security mode variance).
- **Risks/observations:**
  - Same likely copy-paste issue: second `started` wait targets `adhoc1`, not `adhoc2`.
  - Uses fixed SSID and assumes stable peer discovery timing.
- **Study notes:** Align readiness checks with object-specific state and compare against secured test for shared helper refactor potential.

