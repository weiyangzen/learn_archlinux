# Research: sources/base-system/networkmanager/src/libnm-client-impl/tests/test-remote-settings-client.c

Source group: `group-004006-38160aa41890`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/libnm-client-impl/tests/test-nm-client.c`

- **Purpose**: Broad integration/behavior test suite for `NMClient` against the stub NetworkManager test service, validating device list updates, signal/notify ordering, Wi-Fi AP lifecycle, active connection linkage, virtual device activation, compatibility checks, invalid connection handling, `nm-running` transitions, and shutdown waiting semantics.
- **Important symbols/configuration**:
  - Global loop state: `gl.loop`.
  - Event-order trackers: `DeviceSignaledAfterInitType`, `WifiApInfo`, `DaInfo`, `TestACInfo`, `WaitShutdownNmcInitData`.
  - Core tests: `test_device_added*`, `test_wifi_ap_added_removed`, `test_devices_array`, `test_client_nm_running`, `test_active_connections`, `test_activate_virtual*`, `test_device_connection_compatibility`, `test_connection_invalid`, `test_client_wait_shutdown`.
  - Runtime config: `LIBNM_USE_SESSION_BUS=1`; test registration via `g_test_add_func` / `g_test_add_data_func`.
- **Dependencies**:
  - GLib/GObject/GIO main loop, signals, async init/callback patterns.
  - `libnm` client/device/connection APIs (`NMClient`, `NMDevice*`, `NMActiveConnection`, settings objects).
  - Internal test utilities and fake service (`nmtstc_service_*`, `nmtst_*`, variant editor macros).
  - D-Bus direct calls (`g_dbus_proxy_call_sync`) to mutate test daemon state.
- **Integration role**: Serves as a high-scope regression net for client-side state model consistency and asynchronous ordering guarantees under synthetic D-Bus/service changes.
- **Risks**:
  - Timing sensitivity and potential flakes from bounded waits (`5s`, `100ms`, loop iterations).
  - Heavy dependence on signal ordering assumptions and stub behavior details.
  - Randomized branches in `test_client_wait_shutdown` can make failures intermittent/repro harder.
- **Study notes**:
  - Prioritize understanding the expected ordering contract: property notify vs dedicated signals.
  - `test_connection_invalid` is key for how `libnm` keeps invalid remote profiles present but marked unnormalizable.
  - `_activate_virtual()` + teardown tests are useful for object lifetime and weak-pointer safety patterns.

### `sources/base-system/networkmanager/src/libnm-client-impl/tests/test-remote-settings-client.c`

- **Purpose**: Focused tests for remote settings interactions through `NMClient` and direct D-Bus operations: add connection, visibility toggling, deletion, add-then-auto-remove race, invalid add, and hostname save.
- **Important symbols/configuration**:
  - Shared mutable globals: `gl.sinfo`, `gl.client`, `gl.bus`, `gl.remote`.
  - Key callbacks: `add_cb`, `visible_changed_cb`, `connection_removed_cb`, `vis_new_connection_cb`, `removed_cb`, `save_hostname_cb`.
  - Test IDs: `TEST_CON_ID`, `TEST_ADD_REMOVE_ID`.
  - Main note in code: tests assume execution order though `g_test_run()` does not guarantee it.
- **Dependencies**:
  - `libnm` remote connection/settings APIs.
  - Direct D-Bus proxy calls on `org.freedesktop.NetworkManager.Settings.Connection` (`SetVisible`, `Delete`).
  - Test service helper API including `AutoRemoveNextConnection`.
- **Integration role**: Validates `NMClient` coherence when backend state changes outside client API path (explicit bypass via D-Bus), especially visibility/removal propagation and error mapping.
- **Risks**:
  - Order-coupled global state (`gl.remote`) creates inter-test coupling and fragility.
  - Async waits with fixed timeout may flake under load.
  - In `test_remove_connection`, post-delete loop assertion on path equality appears suspicious and worth manual verification.
- **Study notes**:
  - This file is a good reference for testing “external actor mutated D-Bus object” scenarios.
  - Visibility tests also check data sanitization: invisible connection object remains but settings are stripped.

### `sources/base-system/networkmanager/src/libnm-client-impl/tests/test-secret-agent.c`

- **Purpose**: Tests legacy secret-agent (`NMSecretAgentOld`) behavior during connection activation, covering no agent, no secrets returned, user cancel, successful secret supply, agent init when NM not running, and auto-register/unregister transitions.
- **Important symbols/configuration**:
  - Custom test subclass `TestSecretAgent` with overridden vfuncs (`get_secrets`, `cancel_get_secrets`, `save_secrets`, `delete_secrets`).
  - Custom signal: `secret-requested` to inject secret behavior from tests.
  - Fixture struct: `TestSecretAgentData` with service, client, agent, device, connection, loop, timeout source.
  - Auto-register state checker: `AutoRegisterData` + `registered_changed`.
- **Dependencies**:
  - `NMSecretAgentOld` API (legacy agent path).
  - `libnm` connection/device activation APIs.
  - Stub service/device provisioning via `nmtstc_service_*`.
  - GLib main-loop and busy-watcher utilities for teardown leak safety.
- **Integration role**: Verifies secret-request and registration lifecycle semantics between `NMClient`, agent manager, and daemon availability; also stress-tests teardown/cleanup correctness.
- **Risks**:
  - Async registration/activation timing can cause flaky outcomes if context dispatch changes.
  - Uses legacy agent API (`nm-secret-agent-old.h`), so long-term maintenance risk if deprecation progresses.
  - Randomized branches in setup/auto-register path broaden coverage but complicate deterministic reproduction.
- **Study notes**:
  - `test_secret_agent_get_secrets()` is the core behavior model: request signal -> either error (`NO_SECRETS`/`USER_CANCELED`) or build setting dict with PSK.
  - Cleanup path is strict and valuable: busy watchers + no-dispatch assertions are useful patterns for avoiding hidden async leaks.

