# Research: sources/multimedia/pipewire/src/tests/test-security-context.c

Source group: `group-025659-09cab02fa789`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/src/tests/meson.build`
- **Purpose**: Declares and registers PipeWire test executables in this directory, including optional installed-test metadata generation.
- **Important symbols/configuration**:  
  - `test_apps` drives per-test C binary creation (`pw-test-endpoint`, `pw-test-interfaces`, `pw-test-stream`, `pw-test-filter`, `pw-test-security-context`).  
  - `installed_tests_enabled` gates install of binaries and `.test` descriptors via `installed_tests_template`.  
  - Runtime env for each test sets `SPA_PLUGIN_DIR`, `PIPEWIRE_CONFIG_DIR`, `PIPEWIRE_MODULE_DIR` from Meson dependency variables.
  - `have_cpp` gates `pw-test-cpp` build/run.
- **Dependencies**: `pipewire_dep`, `spa_dep`, `includes_inc`, Meson `configuration_data()`/`configure_file()`.
- **Integration role**: Central test harness wiring; ensures tests run with explicit plugin/config/module paths, and supports distro/system installed-test workflows.
- **Risks**: Env var mismatch can produce false failures; disabled `test-remote` is a visible gap; installed-tests and direct `test()` paths can drift if not kept aligned.
- **Study notes**: Track where `installed_tests_template`, `installed_tests_execdir`, and `installed_tests_metadir` are defined to understand packaging behavior.

---

### `sources/multimedia/pipewire/src/tests/test-cpp.cpp`
- **Purpose**: Minimal C++ linkage smoke test for PipeWire headers/libs.
- **Important symbols/configuration**: `pw_init(&argc, &argv);` only runtime call.
- **Dependencies**: `pipewire/pipewire.h`, `pipewire/impl.h`, client-node and protocol-native extension headers.
- **Integration role**: Verifies C++ compilation/link compatibility and basic initialization path.
- **Risks**: Very low coverage; validates build/link only, not behavior.
- **Study notes**: Useful sentinel for ABI/header regressions that affect C++ consumers.

---

### `sources/multimedia/pipewire/src/tests/test-endpoint.c`
- **Purpose**: End-to-end test of custom `pw_endpoint` implementation, export/bind via registry, param enumeration/subscription/update flow.
- **Important symbols/configuration**:  
  - Custom `struct endpoint` implementing `pw_endpoint_methods` (`add_listener`, `subscribe_params`, `enum_params`, `set_param`, `create_link`).  
  - Param model covers `SPA_PARAM_Props` and `SPA_PARAM_PropInfo`; backing state in `struct props { volume, mute }`.  
  - `endpoint_init()` builds `pw_endpoint_info`, properties (`PW_KEY_ENDPOINT_NAME`, `PW_KEY_MEDIA_CLASS`), and param table.
  - Test orchestration in `test_endpoint()` with `pw_main_loop`, `pw_context_connect_self`, registry listeners, and export proxy lifecycle.
- **Dependencies**: PipeWire core/registry/proxy APIs, session-manager endpoint extension, SPA POD builder/parser/filter, `valgrind/valgrind.h`, libc `alarm`.
- **Integration role**: Behavioral contract test for endpoint object exposure and dynamic property propagation across impl/client sides.
- **Risks**:  
  - Event-driven sequencing assumes timely loop wakeups; can be flaky under load.  
  - Hard 5s watchdog (`alarm(5)`) may cause sporadic failures on slow systems.  
  - Uses strict assertions on exact metadata/flags; sensitive to legitimate API evolution.
- **Study notes**: Strong reference for implementing custom endpoint interfaces and handling param subscription semantics.

---

### `sources/multimedia/pipewire/src/tests/test-filter.c`
- **Purpose**: Validates filter API ABI/layout and core lifecycle behavior (create, properties update, connect, dynamic port add/remove).
- **Important symbols/configuration**:  
  - `test_abi()` checks `pw_filter_events` member offsets, struct size, version/state constants, and state-to-string coverage.  
  - Error callbacks (`*_error`) enforce “unexpected callback” failures.  
  - `test_create()` validates unconnected defaults, name/node-id behavior, destroy callback.  
  - `test_properties()` exercises `pw_filter_update_properties`.  
  - `test_create_port()` connects filter (`PW_FILTER_FLAG_RT_PROCESS`), waits for `PAUSED`, adds/removes output DSP port (`PW_KEY_FORMAT_DSP`, `PW_KEY_PORT_NAME`), counts registry node/port globals.
  - `roundtrip()` uses `pw_core_sync` + core `.done` to synchronize async operations.
- **Dependencies**: PipeWire filter/main-loop/core/registry APIs, SPA string utils.
- **Integration role**: Regression guard for ABI stability and runtime graph object behavior when filters publish nodes/ports.
- **Risks**:  
  - Global counters (`node_count`, `port_count`) are process-global and not reset in-test, making order dependence possible.  
  - Depends on a working runtime graph; environment differences may affect state timing.  
  - Debug `printf` noise suggests this test doubles as troubleshooting aid, not purely minimal assertions.
- **Study notes**: Good template for async roundtrip synchronization and registry-observed object lifecycle checks.

---

### `sources/multimedia/pipewire/src/tests/test-interfaces.c`
- **Purpose**: ABI conformance test for multiple core PipeWire interfaces by asserting method/event struct layout, versions, and sizes.
- **Important symbols/configuration**:  
  - `TEST_FUNC` macro compares field offsets between real structs and local “expected layout” structs.  
  - Coverage includes: `core`, `registry`, `module`, `device`, `node`, `port`, `factory`, `client`, `link`.  
  - Explicit checks like `PW_VERSION_* == expected` and `sizeof(real) == sizeof(expected)`.
- **Dependencies**: `pipewire/pipewire.h` (interface type definitions and constants), SPA assert helpers.
- **Integration role**: Early detector for ABI-breaking header changes, especially important for out-of-tree or binary consumers.
- **Risks**:  
  - Intentionally brittle to any signature/layout/version changes; requires synchronized updates when ABI legitimately evolves.  
  - Focuses on ABI shape, not runtime semantics.
- **Study notes**: Canonical pattern for low-level ABI tests in this codebase.

---

### `sources/multimedia/pipewire/src/tests/test-security-context.c`
- **Purpose**: Checks security-context extension ABI and basic creation flow using a Unix socket endpoint plus close-fd signaling.
- **Important symbols/configuration**:  
  - `test_abi()` validates `pw_security_context_events` version/size (`PW_VERSION_SECURITY_CONTEXT_EVENTS == 0`).  
  - Registry listener binds first `PW_TYPE_INTERFACE_SecurityContext` global.  
  - `test_create()` builds temp Unix socket path (`mkstemp` + `unlink` + `bind` + `listen`), creates `pipe2(O_CLOEXEC)`, calls `pw_security_context_create(...)` with props including `PW_KEY_SEC_ENGINE="org.flatpak"` and `PW_KEY_ACCESS="restricted"`.  
  - Graceful skip when daemon unavailable: `pw_context_connect` returns `NULL` with `errno == EHOSTDOWN`.
- **Dependencies**: PipeWire security-context extension, main-loop/core/registry APIs, POSIX socket/fd APIs.
- **Integration role**: Smoke test for extension presence and request path from client to daemon-facing security-context object.
- **Risks**:  
  - Runtime dependent on daemon capabilities and socket operations.  
  - Temp path in `/tmp` and fd handling can fail in constrained environments.  
  - Test does not deeply validate post-create behavior beyond roundtrip and no crash.
- **Study notes**: Useful example of combining PipeWire extension calls with external OS resources (Unix sockets/FDS).

---

### `sources/multimedia/pipewire/src/tests/test-stream.c`
- **Purpose**: ABI + lifecycle/property tests for `pw_stream`.
- **Important symbols/configuration**:  
  - `test_abi()` checks `pw_stream_events` layout (including `trigger_done`), version (`PW_VERSION_STREAM_EVENTS == 2`), stream state constants/string mapping, and selected struct sizes (`pw_buffer`, `pw_time`) on `x86_64 LP64`.  
  - `test_create()` validates default unconnected state, name, invalid node id, `pw_stream_get_time_n` error behavior for disconnected stream, empty dequeue result, and destroy callback delivery.  
  - `test_properties()` validates `pw_stream_update_properties` add/update/remove semantics.
- **Dependencies**: PipeWire stream/main-loop/core APIs, SPA string utils.
- **Integration role**: Baseline contract checks for stream object behavior before connection and for property mutation paths.
- **Risks**:  
  - Architecture-conditional size assertions cover only one ABI target explicitly; others only print sizes.  
  - No connected streaming path tested here, so timing/process callbacks are unexercised.
- **Study notes**: Good reference for expected disconnected-stream API return values and property dictionary mutation behavior.

