# Research: sources/desktop/libkscreen/interfaces/org.kde.KScreen.FakeBackend.xml

Source group: `group-011473-15944f37b708`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/libkscreen/interfaces/org.kde.KScreen.Backend.xml`

- **Purpose**
  - Defines the D-Bus contract for a KScreen backend service (`org.kde.kscreen.Backend`) that exposes display configuration state and EDID retrieval.
- **Important symbols / configuration**
  - `getConfig() -> a{sv}`: returns current config as a variant map.
  - `setConfig(a{sv}) -> a{sv}`: applies config and returns a result/status map.
  - `configChanged(a{sv})`: signal for configuration updates.
  - `getEdid(i) -> ay`: fetches raw EDID bytes for an output ID.
  - QtDBus annotations map `a{sv}` to `QVariantMap` for generated bindings.
- **Dependencies**
  - D-Bus introspection format.
  - QtDBus type mapping (`org.qtproject.QtDBus.QtTypeName.*`).
  - Consumer code must understand schema of the `QVariantMap` payloads (not defined here).
- **Integration role**
  - Core IPC boundary between KScreen client logic and backend implementations.
  - `configChanged` likely drives reactive UI/state refresh.
- **Risks**
  - `a{sv}` is flexible but weakly typed; schema drift is easy.
  - No explicit error type/enum in signatures; failures must be encoded in returned map or D-Bus errors.
  - `getEdid` uses integer output IDs; ID lifecycle consistency is critical.
- **Study notes**
  - Track where map keys are defined/validated in code.
  - Verify how `setConfig` success/failure is represented.
  - Confirm whether `configChanged` payload is full config or delta.

---

## `sources/desktop/libkscreen/interfaces/org.kde.KScreen.FakeBackend.xml`

- **Purpose**
  - Provides a test/simulation D-Bus interface (`org.kde.kscreen.FakeBackend`) to mutate virtual output state.
- **Important symbols / configuration**
  - State mutators by output ID: `setConnected`, `setEnabled`, `setCurrentModeId`, `setRotation`.
  - Topology mutators: `addOutput(outputId, name)`, `removeOutput(outputId)`.
  - Methods are command-style (no return payloads).
- **Dependencies**
  - Same D-Bus introspection conventions.
  - Depends on a fake backend implementation honoring these control hooks.
- **Integration role**
  - Enables deterministic test scenarios (hotplug, mode switch, rotation, enable/disable) without real hardware events.
- **Risks**
  - No return/ack payloads: caller must rely on async state observation to detect failures.
  - Integer rotation/mode IDs are unconstrained at interface level.
  - Potential divergence between fake behavior and real backend semantics.
- **Study notes**
  - Locate tests or tooling that call this interface.
  - Check if invalid operations emit errors or are silently ignored.
  - Compare event propagation path against real `configChanged` behavior.

---

## `sources/desktop/libkscreen/interfaces/org.kde.KScreen.xml`

- **Purpose**
  - Defines high-level KScreen service interface (`org.kde.KScreen`) for backend selection/lifecycle.
- **Important symbols / configuration**
  - `backend() -> s`: reports active backend name.
  - `requestBackend(s, a{sv}) -> b`: requests a backend with options map; returns success flag.
  - `quit()`: service termination hook.
  - Annotation maps second `requestBackend` arg to `QVariantMap`.
- **Dependencies**
  - D-Bus + QtDBus annotation conventions.
  - Backend naming and option-key conventions are external to this file.
- **Integration role**
  - Acts as backend manager/control plane, separate from per-backend config interface.
  - Likely used during startup, backend failover, or test backend injection.
- **Risks**
  - Boolean return from `requestBackend` gives limited diagnostics.
  - Loose `a{sv}` options can create compatibility issues across backend implementations.
  - Interface naming differs in case/domain style from backend interfaces (`org.kde.KScreen` vs `org.kde.kscreen.*`), which can be a source of confusion.
- **Study notes**
  - Find concrete backend names and expected option keys.
  - Verify who can call `quit()` and whether access is restricted.
  - Trace how `requestBackend` success/failure is logged/reported.

