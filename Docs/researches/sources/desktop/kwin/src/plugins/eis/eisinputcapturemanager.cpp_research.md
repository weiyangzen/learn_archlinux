# Research: sources/desktop/kwin/src/plugins/eis/eisinputcapturemanager.cpp

Source group: `group-011304-1f6f39aad360`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/eis/CMakeLists.txt`
- **Purpose:** Builds the KWin EIS plugin (`eis`) and a helper executable (`kwin_eis_prompter`), sets logging categories, wires generated config header.
- **Important symbols/config:** `kcoreaddons_add_plugin(eis ...)`, logging categories `KWIN_EIS`/`KWIN_INPUTCAPTURE`, `PROMPTER_BIN`, `EIS_HAVE_GET_CLIENT_PID` (gated on `Libeis_VERSION >= 1.5`).
- **Dependencies:** KWin core target, `KF6::I18n`, `KF6::GlobalAccel`, `KF6::ConfigGui`, `KF6::WidgetsAddons`, `KF6::Service`, `Libeis::Libeis`, `XKB::XKB`.
- **Integration role:** Central build glue for all EIS runtime pieces and prompt UX path used by XWayland EIS flow.
- **Risks:** Version-conditional API path (`eis_backend_socket_get_client_pid`) can change security behavior by libei version; incorrect `PROMPTER_BIN` install path breaks user prompt.
- **Study notes:** Good entry point for feature toggles and binary/runtime wiring.

### FILE: `sources/desktop/kwin/src/plugins/eis/config-eis.h.in`
- **Purpose:** Template for compile-time EIS feature flags and prompter path.
- **Important symbols/config:** `EIS_HAVE_GET_CLIENT_PID`, `PROMPTER_BIN`.
- **Dependencies:** Filled by CMake `configure_file`.
- **Integration role:** Consumed by runtime code (`xwaylandeiscontext.cpp`) for security checks and launching helper.
- **Risks:** Misconfigured `PROMPTER_BIN` yields silent prompt failures.
- **Study notes:** Minimal but security-relevant.

### FILE: `sources/desktop/kwin/src/plugins/eis/eisbackend.cpp`
- **Purpose:** Implements `EisBackend` as KWin `InputBackend` + D-Bus API for remote desktop EIS connections.
- **Important symbols/config:** `connectToEIS(capabilities, cookie)`, `disconnect(cookie)`, `createPointer/createAbsoluteDevice/createKeyboard`, service watcher cleanup, XWayland socket fd hack behind `HAVE_XWAYLAND_ENABLE_EI_PORTAL`.
- **Dependencies:** KWin input/keyboard/XKB/workspace/output subsystems, D-Bus (`QDBusContext`, session bus), libei C API, `RamFile`.
- **Integration role:** Converts portal capability bitmask to libei capabilities, creates per-client contexts, forwards keymap/modifier/screen changes to active contexts.
- **Risks:** Cookie is static incrementing int (no wrap handling); lifecycle and FD handoff complexity around XWayland hack; capability translation must stay in sync with portal semantics.
- **Study notes:** Core control-plane for remote-desktop EIS sessions.

### FILE: `sources/desktop/kwin/src/plugins/eis/eisbackend.h`
- **Purpose:** Declares backend interface exposed to KWin and D-Bus.
- **Important symbols/config:** `Q_INVOKABLE connectToEIS/disconnect`, context storage, optional `XWaylandEisContext`, `RamFile` keymap cache.
- **Dependencies:** `InputBackend`, `QDBusContext`, libei forward decls.
- **Integration role:** Public boundary for plugin-managed EIS backend.
- **Risks:** Owns heterogeneous state (`m_contexts`, watcher, keymap FD) that must be kept coherent with async events.
- **Study notes:** Read with `eiscontext.*` for ownership model.

### FILE: `sources/desktop/kwin/src/plugins/eis/eiscontext.cpp`
- **Purpose:** Implements libei event loop handling for generic contexts and D-Bus-backed context type.
- **Important symbols/config:** `EisContext::handleEvents()`, `EisClient` struct, `DbusEisContext::addClient`, event-to-KWin signal translation (pointer/keyboard/touch/scroll/frame/emulation).
- **Dependencies:** `EisBackend`, `EisDevice`, `QSocketNotifier`, libei events API.
- **Integration role:** Data-plane bridge: receives libei events and emits KWin `InputDevice`-style signals; manages device creation on seat bind and teardown on disconnect/close.
- **Risks:** Event path has many stateful guards (pressed key/button dedupe, destroyed-device checks); any mismatch can leave stuck input state.
- **Study notes:** Highest-value file for understanding EIS-to-KWin input mapping.

### FILE: `sources/desktop/kwin/src/plugins/eis/eiscontext.h`
- **Purpose:** Defines base context abstraction and specialized `DbusEisContext`/`XWaylandEisContext`.
- **Important symbols/config:** `connectionRequested()` overridable hook, `connectClient()`, capability filter, per-context socket notifier loop.
- **Dependencies:** Qt flags/notifier, libei types.
- **Integration role:** Encapsulates transport-specific connection acceptance while sharing common event processing.
- **Risks:** Base class owns raw `eis*`; derived classes must respect lifecycle assumptions.
- **Study notes:** Architecture split is “common event engine + transport policy”.

### FILE: `sources/desktop/kwin/src/plugins/eis/eisdevice.cpp`
- **Purpose:** Wraps `eis_device*` into KWin `InputDevice`.
- **Important symbols/config:** constructor/destructor add/remove device, `changeDevice`, `setEmulating` with delayed release timer, capability queries.
- **Dependencies:** libei device API, Qt `QTimer`, KWin `InputDevice`.
- **Integration role:** Converts low-level device handles into objects KWin input stack can consume.
- **Risks:** `m_enabled` is not explicitly initialized in constructor (depends on class default/usage); release timer logic is critical to prevent stuck key/button/touch after emulation stops.
- **Study notes:** Focus on state cleanup semantics (`releasePressedAndTouches`).

### FILE: `sources/desktop/kwin/src/plugins/eis/eisdevice.h`
- **Purpose:** Declares EIS-backed input device wrapper.
- **Important symbols/config:** state sets (`pressedButtons`, `pressedKeys`, `activeTouches`), `handle()`, `changeDevice()`, capability overrides.
- **Dependencies:** `InputDevice`, forward-declared `eis_device`, Qt containers.
- **Integration role:** Shared state object used by context event loop.
- **Risks:** Public mutable state containers rely on disciplined use by event handlers.
- **Study notes:** Small API; behavior mostly in `.cpp`.

### FILE: `sources/desktop/kwin/src/plugins/eis/eisinputcapture.cpp`
- **Purpose:** Implements one input-capture session exposed over D-Bus, backed by libei backend FD.
- **Important symbols/config:** `enable/disable/release/connectToEIS`, `activate/deactivate`, barrier storage/normalization, per-session D-Bus object path, event handling for client/seat/device lifecycle.
- **Dependencies:** `EisInputCaptureManager`, KWin input/workspace/XKB, D-Bus, libei.
- **Integration role:** Session object that client apps use to receive captured input once manager activates capture.
- **Risks:** In `CLIENT_CONNECT`, sender/receiver check appears inverted relative to `eiscontext.cpp` pattern (comment/log says “disconnecting receiving client” but condition checks `is_sender`); potential logic bug or terminology mismatch.
- **Study notes:** Pair with filter and manager to understand full capture pipeline.

### FILE: `sources/desktop/kwin/src/plugins/eis/eisinputcapture.h`
- **Purpose:** Declares D-Bus-facing capture session API and state.
- **Important symbols/config:** `Q_CLASSINFO` D-Bus interface, `Q_INVOKABLE` controls, signals `activated/deactivated/disabled`, raw libei pointers.
- **Dependencies:** Qt D-Bus/object model, manager types, libei.
- **Integration role:** Contract boundary used by clients and manager.
- **Risks:** Raw pointer members demand strict event-order cleanup discipline.
- **Study notes:** Interface-first view of capture session behavior.

### FILE: `sources/desktop/kwin/src/plugins/eis/eisinputcapturefilter.cpp`
- **Purpose:** Input filter that forwards active local input events into active EIS capture devices.
- **Important symbols/config:** overrides for pointer/button/scroll/key/touch and gesture callbacks; touch-id to `eis_touch*` map; pending modifier sync.
- **Dependencies:** `EisInputCaptureManager`, KWin input event types, libei device/touch APIs, XKB via `input()->keyboard()`.
- **Integration role:** Runtime forwarding layer installed only during active capture.
- **Risks:** Gesture handlers currently consume (`return true`) while doing nothing, which may intentionally block local gestures but could surprise callers; timestamp source differs between paths (steady_clock now vs event timestamp).
- **Study notes:** Critical for behavior under active capture and for “what gets swallowed”.

### FILE: `sources/desktop/kwin/src/plugins/eis/eisinputcapturefilter.h`
- **Purpose:** Declares forwarding filter interface and per-touch state.
- **Important symbols/config:** `clearTouches`, `setPendingModifierChange`, all pointer/keyboard/touch/gesture overrides.
- **Dependencies:** `InputEventFilter` via `input.h`, `eis_touch` forward decl.
- **Integration role:** Manager-owned component toggled on/off with active capture.
- **Risks:** Correctness depends on `clearTouches()` always being called on deactivation/disconnect paths.
- **Study notes:** Minimal declaration; logic in `.cpp`.

### FILE: `sources/desktop/kwin/src/plugins/eis/eisinputcapturemanager.cpp`
- **Purpose:** Orchestrates multiple capture sessions, barrier-trigger activation, and disable shortcut.
- **Important symbols/config:** `BarrierSpy`, `addInputCapture/removeInputCapture`, `barrierHit/deactivate`, global shortcut action `disableInputCapture` default `Meta+Shift+Escape`.
- **Dependencies:** D-Bus service watcher, KGlobalAccel/KLocalizedString, KWin input spy/filter/cursor/XKB/layout/workspace.
- **Integration role:** Control-plane manager for capture lifecycle and arbitration (single active capture at a time).
- **Risks:** `EisInputCaptureBarrier::hitTest` uses exact float equality on cursor coordinates; may miss crossings with non-integer movement. Comment notes incomplete modifier-change coverage.
- **Study notes:** Best place for policy decisions (activation, teardown, user escape hatch).

### FILE: `sources/desktop/kwin/src/plugins/eis/eisinputcapturemanager.h`
- **Purpose:** Declares capture manager and barrier model.
- **Important symbols/config:** `EisInputCaptureBarrier` (orientation/position/range), `addInputCapture/removeInputCapture`, `activeCapture`.
- **Dependencies:** Qt D-Bus context/object path, `RamFile`, forward declarations for helper classes.
- **Integration role:** Public D-Bus manager interface and internal ownership root.
- **Risks:** Stores raw `m_activeCapture` pointing into vector of `unique_ptr`; erase paths must keep pointer invalidation safe (handled in `.cpp` but worth tracking).
- **Study notes:** API is compact; behavior policy in implementation.

### FILE: `sources/desktop/kwin/src/plugins/eis/eisplugin.cpp`
- **Purpose:** Plugin bootstrap: constructs input-capture manager and registers EIS input backend.
- **Important symbols/config:** `m_inputCapture` creation, `input()->addInputBackend(std::make_unique<EisBackend>())`.
- **Dependencies:** KWin plugin base, global input accessor.
- **Integration role:** Entry point that enables EIS backend + input-capture functionality when plugin loads.
- **Risks:** Initialization order assumptions (manager before backend) should remain compatible with plugin framework lifecycle.
- **Study notes:** Thin composition root.

### FILE: `sources/desktop/kwin/src/plugins/eis/eisplugin.h`
- **Purpose:** Declares plugin class with managed input-capture manager lifetime.
- **Important symbols/config:** `EisPlugin : KWin::Plugin`, `std::unique_ptr<EisInputCaptureManager>`.
- **Dependencies:** plugin framework, forward declarations.
- **Integration role:** Container class instantiated by factory.
- **Risks:** Minimal; lifetime coupling intentional.
- **Study notes:** Mostly structural.

### FILE: `sources/desktop/kwin/src/plugins/eis/eisprompter.cpp`
- **Purpose:** Standalone GUI prompter executable asking user to allow/deny legacy X11 app input control.
- **Important symbols/config:** `--client` CLI option, localized dialog text, “Always allow apps claiming to be %1” checkbox, persists to `XwaylandSettings::xwaylandEisNoPromptApps`.
- **Dependencies:** Qt Widgets, KDE i18n/context-help, generated `kwinxwaylandsettings` kcfg class, KWin version config.
- **Integration role:** Human authorization step launched by `XWaylandEisContext` when prompt is required.
- **Risks:** Trust model explicitly weak for legacy X11 identity (“claiming to be”); allowlist persistence could widen attack surface if spoofed names are reused.
- **Study notes:** Security UX and policy persistence are centralized here.

### FILE: `sources/desktop/kwin/src/plugins/eis/main.cpp`
- **Purpose:** Plugin factory definition and metadata hook.
- **Important symbols/config:** `Q_PLUGIN_METADATA(... FILE "metadata.json")`, `create()` returning `EisPlugin`.
- **Dependencies:** KWin plugin interfaces, Qt plugin macros.
- **Integration role:** Dynamic loading entry for KWin plugin system.
- **Risks:** Low; mostly boilerplate.
- **Study notes:** Confirms plugin is runtime-loadable via metadata.

### FILE: `sources/desktop/kwin/src/plugins/eis/metadata.json`
- **Purpose:** Plugin metadata.
- **Important symbols/config:** `"EnabledByDefault": true`.
- **Dependencies:** KPlugin metadata consumption.
- **Integration role:** Ensures EIS plugin is active by default in supported builds.
- **Risks:** Default-on means latent bugs/security issues have broad impact.
- **Study notes:** One-line but behaviorally important.

### FILE: `sources/desktop/kwin/src/plugins/eis/xwaylandeiscontext.cpp`
- **Purpose:** Specialized EIS context for XWayland path with optional user prompt and process identity check.
- **Important symbols/config:** socket path under `XDG_RUNTIME_DIR`, `eis_setup_backend_socket`, `EIS_HAVE_GET_CLIENT_PID`-guarded PID verification, prompt bypass via options (`xwaylandEisNoPrompt*`), launches `PROMPTER_BIN` with activation token.
- **Dependencies:** `config-eis.h`, KWin options/app/Wayland seat/display/xdg-activation, Qt `QProcess`/DBus, libei.
- **Integration role:** Security/policy gate for legacy X11 EIS clients before calling `connectClient`.
- **Risks:** If libei < 1.5, PID verification is absent (weaker trust); async prompt process adds race/lifecycle complexity.
- **Study notes:** Key file for threat-model and user-consent flow.

