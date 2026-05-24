# Research: sources/desktop/mutter/src/tests/protocol/test-driver.xml

Source group: `group-011681-0df5d2f56946`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/protocol/dummy.xml`
- **Purpose:** Minimal Wayland test protocol used in Mutter test infrastructure as a lightweight fixture.
- **Important symbols/configuration:**
  - Protocol: `dummy`
  - Interface: `dummy` (version `1`)
  - Request: `destroy` with `type="destructor"` (client-side object lifecycle endpoint)
  - Event: `event` (no args)
- **Dependencies:** Wayland protocol XML schema and scanner-generated bindings (client/server) via build system.
- **Integration role:** Serves as a simple protocol input for code generation and likely smoke/basic behavior testing of protocol plumbing without complex payloads.
- **Risks:**
  - Extremely sparse interface can hide integration issues that only appear with typed args or multiple objects.
  - Destructor semantics must match server implementation expectations to avoid lifecycle bugs in tests.
- **Study notes:** Useful as a baseline reference when comparing generated code shape against richer protocols (like `test-driver.xml`).

### `sources/desktop/mutter/src/tests/protocol/meson.build`
- **Purpose:** Generates Wayland protocol C code and headers from test protocol XML definitions.
- **Important symbols/configuration:**
  - Calls `wl_mod.scan_xml(..., client: true, server: true)` for both `test-driver.xml` and `dummy.xml`.
  - Captures outputs into:
    - `*_protocol_code`
    - `*_client_header`
    - `*_server_header`
- **Dependencies:**
  - Meson build system
  - `wl_mod` Wayland scanner module (project-provided integration with `wayland-scanner`)
  - XML files in same directory
- **Integration role:** Build-time bridge from protocol specs to compiled test artifacts used by Mutter’s protocol tests.
- **Risks:**
  - Output tuple ordering is positional (`generated[0..2]`); scanner API changes could silently mis-wire variables.
  - Both client and server code are always generated, increasing coupling to scanner availability/toolchain correctness.
- **Study notes:** Next step is tracing where these three variables are consumed in surrounding `meson.build`/test targets to map full test linkage.

### `sources/desktop/mutter/src/tests/protocol/test-driver.xml`
- **Purpose:** Defines a custom Wayland test-control protocol (`test_driver`) used to coordinate/observe compositor test behavior.
- **Important symbols/configuration:**
  - Interface: `test_driver` (version `1`)
  - Sync/control requests:
    - `sync_actor_destroyed`, `sync_effects_completed`, `sync_window_shown` (all take `wl_callback` + `wl_surface`)
    - `sync_point(sequence, surface allow-null=true)`
    - `verify_view(callback, sequence)`
    - `move_to(surface, x, y)`
    - `tile(surface, direction)` with enum `direction { left=1, right=2 }`
  - Events:
    - `terminate`
    - `sync_event(sequence)`
    - `property(name, value)` (string/string)
    - `property_int(name, value)` (string/uint)
- **Dependencies:**
  - Core Wayland types/interfaces: `wl_callback`, `wl_surface`
  - Wayland protocol code generation in build (`scan_xml`)
- **Integration role:** Acts as a test-side control and signaling channel between test clients and Mutter, enabling deterministic synchronization and property/assertion exchange.
- **Risks:**
  - Protocol version pinned to `1`; changes require careful compatibility handling in both generated and handwritten test code.
  - `allow-null` on `surface` in `sync_point` introduces nullable-path handling risk.
  - Stringly-typed `property` event can make contracts implicit unless tightly documented by test code.
- **Study notes:** Map each request/event to server handlers in test compositor code to understand exact synchronization guarantees and failure modes.

