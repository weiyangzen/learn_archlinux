# Research: sources/desktop/kwin/autotests/integration/scripting/scripts/screenedgeunregister.js

Source group: `group-010910-38911c8dd01e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/autotests/integration/scripting/scripts/screenedge.js`

**Purpose**
- Minimal script to bind a configured screen edge to `show desktop` toggling in KWin scripting tests.

**Important symbols / configuration**
- `readConfig("Edge", 1)`: reads edge ID from script config, default `1`.
- `registerScreenEdge(edge, callback)`: registers activation handler for a non-touch screen edge.
- `workspace.slotToggleShowDesktop`: callback invoked on edge activation.

**Dependencies**
- KWin scripting runtime globals/APIs: `readConfig`, `registerScreenEdge`, `workspace`.
- Implicit dependence on numeric edge enum mapping used by KWin.

**Integration role**
- Likely fixture script loaded by integration tests to verify edge-triggered action wiring.

**Risks**
- Magic default `1` can hide misconfiguration if edge enum changes or differs across tests.
- No unregister path; repeated load/reload behavior depends on harness lifecycle cleanup.

**Study notes**
- Confirm what edge value `1` maps to in test context.
- Check whether test harness isolates script instances to avoid duplicate registration.

---

## `sources/desktop/kwin/autotests/integration/scripting/scripts/screenedgetouch.qml`

**Purpose**
- QML-based touch edge handler that toggles desktop when the left touch edge is activated.

**Important symbols / configuration**
- `ScreenEdgeHandler { ... }` from `org.kde.kwin`.
- `edge: ScreenEdgeHandler.LeftEdge`: hardcoded left edge.
- `mode: ScreenEdgeHandler.Touch`: explicitly touch-only mode.
- `onActivated: Workspace.slotToggleShowDesktop();`: activation action.

**Dependencies**
- QML imports: `QtQuick`, `org.kde.kwin`.
- `Workspace` object exposed by KWin QML scripting environment.

**Integration role**
- Complements JS variants by validating QML path and touch edge activation semantics.

**Risks**
- Hardcoded edge/mode reduces configurability for parameterized tests.
- Uses `Workspace` (capitalized) vs JS `workspace`; correctness depends on API exposure rules.

**Study notes**
- Compare with JS touch registration behavior for parity.
- Verify if activation is debounced/throttled by handler or by tests.

---

## `sources/desktop/kwin/autotests/integration/scripting/scripts/screenedgeunregister.js`

**Purpose**
- Test script for both registration and unregistration flows, switchable via config.

**Important symbols / configuration**
- `init()` reads:
  - `readConfig("Edge", 1)` for edge ID.
  - `readConfig("mode", "")` to choose behavior.
- Branch:
  - `"unregister"` → `unregisterScreenEdge(edge)`.
  - otherwise → `registerScreenEdge(edge, workspace.slotToggleShowDesktop)`.
- `options.configChanged.connect(init);`: re-applies behavior on config changes.
- `init();`: immediate initial setup.

**Dependencies**
- KWin scripting globals: `readConfig`, `registerScreenEdge`, `unregisterScreenEdge`, `workspace`, `options`.
- Signal/slot bridge for config change notifications.

**Integration role**
- Enables dynamic test scenarios where config mutation should update active edge binding without script restart.

**Risks**
- Repeated register path on multiple config changes may stack handlers unless API replaces existing binding.
- No explicit cleanup when switching edges beyond unregistering current configured edge in specific mode.
- Stringly-typed mode (`"unregister"`) is brittle.

**Study notes**
- Check KWin API semantics for duplicate `registerScreenEdge` calls.
- Verify test expectations when `Edge` changes while mode remains register.

---

## `sources/desktop/kwin/autotests/integration/scripting/scripts/touchScreenedge.js`

**Purpose**
- JS variant for registering a touch screen edge action.

**Important symbols / configuration**
- `readConfig("Edge", 1)`: configurable edge ID with default `1`.
- `registerTouchScreenEdge(edge, callback)`: touch-edge-specific registration API.
- `workspace.slotToggleShowDesktop`: action callback.

**Dependencies**
- KWin scripting runtime touch API (`registerTouchScreenEdge`) and `workspace`.

**Integration role**
- Serves as touch-input counterpart to `screenedge.js`, likely used to validate separate touch code path in integration tests.

**Risks**
- Same default-edge magic number risk as other scripts.
- No explicit unregister or config change handling; lifecycle entirely test-harness-driven.

**Study notes**
- Compare with QML `ScreenEdgeHandler` test to ensure both APIs trigger equivalent workspace behavior.
- Investigate whether touch edge registration conflicts with non-touch registration on same edge.

