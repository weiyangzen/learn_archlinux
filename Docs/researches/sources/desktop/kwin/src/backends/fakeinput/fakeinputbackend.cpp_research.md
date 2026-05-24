# Research: sources/desktop/kwin/src/backends/fakeinput/fakeinputbackend.cpp

Source group: `group-011242-20639da7cd2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/backends/fakeinput/CMakeLists.txt`
- **Purpose:** Registers fake-input backend sources into the `kwin` target.
- **Important config/symbols:** `target_sources(kwin PRIVATE ...)` includes `fakeinputbackend.cpp` and `fakeinputdevice.cpp`.
- **Dependencies:** Relies on the broader `kwin` target configuration for include paths, Qt/Wayland linkage, and moc handling.
- **Integration role:** Build-time hook that enables runtime fake input protocol handling.
- **Risks:** If this list diverges from headers/protocol-generated code expectations, backend compiles partially or fails link/moc stages.
- **Study notes:** This file is intentionally minimal; behavior is entirely in the two listed `.cpp` files.

### `sources/desktop/kwin/src/backends/fakeinput/fakeinputbackend.cpp`
- **Purpose:** Implements a Wayland fake-input global that creates per-client `FakeInputDevice`s and converts protocol requests into KWin input signals.
- **Important symbols/configuration:**
  - `s_version = 6`: advertised protocol version.
  - `FakeInputBackendPrivate : QtWaylandServer::org_kde_kwin_fake_input`: protocol server implementation.
  - `devices` map: `Resource* -> unique_ptr<FakeInputDevice>`.
  - Event handlers: pointer (`motion`, `button`, `axis`, `absolute`), touch (`down/motion/up/cancel/frame`), keyboard (`key`, `keysym`), `authenticate`.
  - `sendKey(...)`: central pressed-key state gate + `keyChanged` emission.
  - `currentTime()`: monotonic microseconds timestamp source.
- **Dependencies:**
  - KWin input stack (`InputBackend`, `input()->keyboard()->xkb()`).
  - Wayland server protocol glue (`qwayland-server-fake-input.h`, wl resource lifecycle).
  - xkb state/modifier APIs for keysym mapping and temporary modifier overrides.
  - Qt signaling/logging infrastructure.
- **Integration role:** Bridges external fake input clients into internal `InputDevice` signal stream (`deviceAdded`, per-event signals, `deviceRemoved`), so KWin processes synthetic input through normal paths.
- **Risks:**
  - **Security gap:** `authenticate` has `// TODO: make secure` and unconditionally trusts callers.
  - `findDevice()` uses `devices[resource]`, which can insert missing keys with null device entries.
  - `deviceRemoved(device.get())` emits a pointer owned by a local `unique_ptr`; consumers must not retain it past emission.
  - `keyboard_keysym` fallback rewrites keymap and force-releases tracked pressed keys; may cause surprising state transitions.
- **Study notes:**
  - Cleanup is defensive: on device removal/destruction it emits releases/cancel for stuck buttons/keys/touches.
  - Pointer/touch framing is explicit (`pointerFrame`, `touchFrame`) and should be checked when tracing gesture behavior.
  - Keysym path has two branches: direct mapped keycode vs temporary keymap mutation fallback.

### `sources/desktop/kwin/src/backends/fakeinput/fakeinputbackend.h`
- **Purpose:** Declares `FakeInputBackend` as an `InputBackend` implementation.
- **Important symbols/configuration:**
  - `initialize() override`: publishes Wayland global.
  - PIMPL via `std::unique_ptr<FakeInputBackendPrivate> d`.
- **Dependencies:** `core/inputbackend.h`, forward declarations for `Display`, private impl, and device type.
- **Integration role:** Public entry point used by KWin backend setup; hides protocol details in private class.
- **Risks:** Thin wrapper, but lifecycle correctness depends on private destructor behavior and device teardown ordering.
- **Study notes:** Header deliberately small; most behavior and protocol contracts are private/implementation-side.

### `sources/desktop/kwin/src/backends/fakeinput/fakeinputdevice.cpp`
- **Purpose:** Implements a synthetic input device object with fixed capabilities and authentication flag.
- **Important symbols/configuration:**
  - `s_lastDeviceId`: static counter for unique display names.
  - `m_name = "Fake Input Device %N"`.
  - Capability methods: keyboard/pointer/touch = `true`; touchpad/tablet/switches = `false`.
  - `isEnabled()` always `true`; `setEnabled()` no-op.
- **Dependencies:** Inherits `InputDevice`, uses Qt `QStringLiteral`.
- **Integration role:** Represents one fake-input client session in KWin’s device model.
- **Risks:**
  - Global static ID counter is process-local and non-persistent.
  - Enabled state cannot be toggled (may limit control/testing expectations).
- **Study notes:** Device identity and capabilities are intentionally broad to allow multi-modality injection from one protocol object.

### `sources/desktop/kwin/src/backends/fakeinput/fakeinputdevice.h`
- **Purpose:** Declares `FakeInputDevice` interface/state used by backend event handlers.
- **Important symbols/configuration:**
  - Auth control: `setAuthenticated(bool)`, `isAuthenticated()`.
  - Runtime state sets: `pressedButtons`, `pressedKeys`, `activeTouches`.
  - Overrides for device capability queries and enable API.
- **Dependencies:** `core/inputdevice.h`, Qt `QSet`, `KWIN_EXPORT`.
- **Integration role:** Shared state container between protocol callbacks and KWin input signal emission, ensuring duplicate press/release filtering and touch tracking.
- **Risks:**
  - State sets are public; broad mutability increases coupling and misuse risk.
  - No internal synchronization shown; assumes single-threaded/event-loop access.
- **Study notes:** Public sets are central to de-duplication and cleanup semantics; any future refactor should preserve those invariants.

