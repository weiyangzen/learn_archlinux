# Research: sources/multimedia/wireplumber/tests/modules/si-standard-link.c

Source group: `group-026393-5e5276359589`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/wireplumber/tests/modules/dbus-connection.c`

**Purpose**
- Validates `libwireplumber-module-dbus-connection` lifecycle in isolation: load, connected state, exposed `GDBusConnection`, and clean transition to closed on deactivation.

**Important symbols / configuration**
- `TestFixture` includes `WpBaseTestFixture` and `GTestDBus`.
- `test_setup` / `test_teardown` bring up and down a private test D-Bus (`g_test_dbus_up/down`).
- `on_plugin_loaded` gates async module load via main loop quit.
- `on_dbus_state_changed` asserts `state == WP_DBUS_CONNECTION_STATE_CLOSED` and sets marker data.
- Core test path: `wp_core_load_component(... "libwireplumber-module-dbus-connection" ...)`, then `wp_plugin_find(..., "dbus-connection")`.

**Dependencies**
- WirePlumber core/plugin APIs (`wp/wp.h`), module state enum (`dbus-connection-state.h`), GLib test/D-Bus facilities.

**Integration role**
- Serves as module contract test for plugin properties/signals (`state`, `connection`, `notify::state`) and deactivation behavior (`WP_PLUGIN_FEATURE_ENABLED`).

**Risks**
- Assumes synchronous-enough signal delivery after `wp_object_deactivate`; race potential if backend timing changes.
- Hard assertion on exact closed state transition may be brittle if intermediate states are introduced.

**Study notes**
- Good reference for testing async component load + GLib main loop synchronization in WirePlumber tests.

---

## `sources/multimedia/wireplumber/tests/modules/file-monitor.c`

**Purpose**
- Tests file monitor API module end-to-end for watch registration and emitted `"changed"` event on file creation.

**Important symbols / configuration**
- Loads `libwireplumber-module-file-monitor-api` with `WP_BASE_TEST_FLAG_DONT_CONNECT`.
- Uses env var `FILE_MONITOR_DIR` as target directory, creates it via `g_mkdir_with_parents`.
- Emits plugin signals by name: `"add-watch"` (`mode "m"`), `"remove-watch"`.
- Event callback `on_changed` captures `file` and `evtype`; test expects `"created"` for `foo`.

**Dependencies**
- WirePlumber plugin API, GLib signals/main loop, POSIX file ops (`open`, `remove`, `close`), includes `sys/inotify.h` for domain context.

**Integration role**
- Verifies module signal interface expected by higher-level policy/plugins that subscribe to filesystem change notifications.

**Risks**
- Depends on externally provided `FILE_MONITOR_DIR`; missing/invalid env can break setup.
- Timing assumptions around event delivery could cause flakes on slow/loaded systems.

**Study notes**
- Demonstrates black-box testing style using only plugin signals, not internal monitor implementation.

---

## `sources/multimedia/wireplumber/tests/modules/meson.build`

**Purpose**
- Registers module test executables and runtime environment for this test directory.

**Important symbols / configuration**
- `common_deps = [gobject_dep, gio_dep, wp_dep, pipewire_dep]`.
- `common_env` includes `G_TEST_SRCDIR` and `G_TEST_BUILDDIR`.
- D-Bus-dependent tests (`test-dbus-connection`, `test-reserve-device`) are gated by `if get_option('dbus-tests')`.
- Always-on tests: `test-file-monitor`, `test-si-node`, `test-si-audio-adapter`, `test-si-standard-link`.

**Dependencies**
- Meson test/executable DSL and project-defined deps/options/environment (`common_test_env`, `dbus-tests`).

**Integration role**
- Defines CI/build inclusion boundaries, especially optional D-Bus coverage.

**Risks**
- If `dbus-tests` is off in CI, critical D-Bus behavior can regress unnoticed.
- Shared `common_env` correctness is central to all tests.

**Study notes**
- This file is the switchboard for which module tests execute under different build options.

---

## `sources/multimedia/wireplumber/tests/modules/reserve-device.c`

**Purpose**
- Stress-tests reserve-device behavior across two cores/clients sharing test D-Bus: reservation creation/lookup/destruction, connection loss handling, and priority-based acquire/release arbitration.

**Important symbols / configuration**
- `RdTestFixture` includes two dbus plugins and two reserve-device plugins (`core` and `client_core`).
- Setup loads, in order, dbus-connection and reserve-device on both cores.
- Reservation API exercised through signals:
- `"create-reservation"`, `"get-reservation"`, `"destroy-reservation"`, `"acquire"`, `"release"`.
- State/event helpers:
- `ensure_plugins_stable_state` waits until both dbus plugins converge and are not connecting.
- `expect_rd1_state` / `expect_rd2_state` wait for target reservation states.
- `handle_release_requested` validates forced release workflow path.
- Tests:
- `test_rd_plugin`: object properties and reservation visibility semantics.
- `test_rd_conn_closed`: bus stop drives dbus state to CLOSED and clears reservation.
- `test_rd_acquire_release`: priority preemption and ownership transitions.

**Dependencies**
- WirePlumber core/plugin/session APIs, dbus connection state enum, GLib/GObject signals, `GTestDBus`.

**Integration role**
- High-value integration test for multi-client coordination and D-Bus-backed reservation protocol semantics.

**Risks**
- Uses numeric reservation state literals (`1`, `2`, `3`) without named enum constants here, reducing readability and fragility if enum mapping changes.
- Multi-loop async sequencing can be flaky under timing variance.
- Pointer identity assertions (`tmp == rd1/rd2`) assume stable object reuse semantics.

**Study notes**
- Key file for understanding expected arbitration rules: higher priority can preempt owner, lower priority reacquire fails until release.

---

## `sources/multimedia/wireplumber/tests/modules/si-audio-adapter.c`

**Purpose**
- Verifies `si-audio-adapter` session-item module configure/activate/deactivate/reset lifecycle against a real adapter node.

**Important symbols / configuration**
- Setup loads PipeWire server modules: `libpipewire-module-spa-node-factory`, `libpipewire-module-adapter`.
- Requires SPA factory `audiotestsrc`; skips test when unavailable.
- Creates node from factory `"adapter"` with `"factory.name"="audiotestsrc"`.
- Creates session item via `wp_session_item_make(..., "si-audio-adapter")`.
- Configures with properties: `"item.node"` pointer string and `"media.class"="Audio/Source"`.
- Validates `"item.factory.name" == "si-audio-adapter"` and active feature flag behavior.

**Dependencies**
- WirePlumber session item/object APIs, test fixture server locker helpers, PipeWire context module loading.

**Integration role**
- Confirms SI adapter can wrap a PipeWire node and preserve configuration across deactivate until explicit reset.

**Risks**
- Environment-sensitive due to SPA/module availability.
- `"item.node"` passed as formatted pointer string; contract depends on internal parsing expectations.

**Study notes**
- Good minimal example of SI lifecycle testing with explicit feature activation checks.

---

## `sources/multimedia/wireplumber/tests/modules/si-node.c`

**Purpose**
- Tests generic `si-node` configuration and activation for two factories/directions, including port exposure and linkable port metadata.

**Important symbols / configuration**
- `TestData` parametrizes factory/name/media class/expected class/direction.
- Two data cases:
- `support.null-audio-sink` -> expected input direction.
- `audiotestsrc` -> expected output direction.
- Creates underlying PipeWire node from `"spa-node-factory"`, then configures SI with `"item.node"` and `"media.class"`.
- Verifies normalized properties, active features (`WP_SESSION_ITEM_FEATURE_ACTIVE`, `WP_NODE_FEATURE_PORTS`), port counts, and `wp_si_linkable_get_ports` variant schema `a(uuu)`.
- Confirms deactivation preserves configuration and reset clears it.

**Dependencies**
- WirePlumber node/session/linkable APIs, PipeWire spa-node-factory module, GLib variants/iterators.

**Integration role**
- Validates SI abstraction correctness between raw node and session-item linkable interface used by linking logic.

**Risks**
- Heavy reliance on exact feature/port counts (`== 1`) and property values may break with backend behavior changes.
- Variant shape assertions are strict and can fail on schema evolution.

**Study notes**
- Central reference for expected `si-node` media-class and direction semantics.

---

## `sources/multimedia/wireplumber/tests/modules/si-standard-link.c`

**Purpose**
- End-to-end test for `si-standard-link`: connect source and sink session items, validate graph link objects on activation, and cleanup on deactivation.

**Important symbols / configuration**
- Helper `load_node` creates adapter nodes with channel metadata and wraps each in `si-audio-adapter`.
- Setup loads PipeWire modules: `adapter`, `link-factory`; WirePlumber modules: `si-audio-adapter`, `si-standard-link`.
- Source item: `audiotestsrc` as `"Stream/Output/Audio"` (`type=stream`).
- Sink item: `support.null-audio-sink` as `"Audio/Sink"` (`type=device`).
- Link configuration properties:
- `"out.item"`, `"in.item"` pointer refs.
- `"out.item.port.context"="output"`, `"in.item.port.context"="input"`.
- Graph validation via `WpObjectManager` for nodes/ports/links and linked object IDs; expects `2` links while active, `0` links after deactivate.

**Dependencies**
- WirePlumber SI/link/object-manager APIs, PipeWire adapter/link factories, GLib main loop and iterators.

**Integration role**
- Validates real graph-level effect of SI link orchestration, not just object state transitions.

**Risks**
- Strict object count assertions (`8` active, `6` inactive) can be brittle if extra graph objects appear in future runtime versions.
- Assumes stereo (`audio.channels=2`) yielding exactly two links.

**Study notes**
- Best example here of verifying session item behavior against observable PipeWire graph topology.

