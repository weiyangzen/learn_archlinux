# Research: sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/contents/logout/LogoutButton.qml

Source group: `group-012677-3d91f4082888`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/contents/logout/Logout.qml`

- **Purpose**: Main logout/shutdown overlay UI for Breeze Look-and-Feel. Handles countdown auto-trigger, action selection (logout/reboot/halt/suspend), and user/session warning messaging.
- **Important symbols/config**:
  - Signals: `logoutRequested`, `haltRequested`, `haltUpdateRequested`, `suspendRequested(int)`, `rebootRequested`, `rebootUpdateRequested`, `cancelRequested`, etc. These are integration hooks to the session controller.
  - `timeout`/`remainingTime` + `Timer`: auto-executes `currentAction` when time reaches 0.
  - `currentAction`: computed function based on `sdtype` and `softwareUpdatePending`.
  - `showAllOptions`: only true for `ShutdownTypeDefault`; controls whether countdown runs and whether full action grid is shown.
  - `SessionsModel`: shows “other users logged in” warning.
  - Button visibility/focus driven by external state: `maysd`, `canLogout`, `spdMethods.*`, `softwareUpdatePending`, `rebootTo*`.
- **Dependencies**:
  - Qt Quick/Layouts/Controls, Kirigami, PlasmaComponents, KCoreAddons `KUser`, Plasma private `SessionsModel`.
  - Local components: `UserDelegate`, `LogoutButton`, shared `timer.js`.
  - External context properties not defined here (must be injected by host): `sdtype`, `ShutdownType`, `softwareUpdatePending`, `isUefi`, `rebootToFirmwareSetup`, `rebootToBootLoaderMenu`, `rebootToBootLoaderEntry`, `maysd`, `canLogout`, `spdMethods`, `screenGeometry`.
- **Integration role**: Presentation and interaction layer; emits intent signals while backend/session manager performs actual power/session operations.
- **Risks**:
  - `GridLayout.singleRowWidth` uses `children[0]`; fragile if no visible/layout children or mixed child types.
  - `timer.js` callback registration in `Component.onCompleted` has no deregistration; can accumulate stale callbacks across lifecycle reuse.
  - Heavy inline `KeyNavigation` chains are hard to maintain and easy to break when button conditions change.
  - Auto-trigger safety depends on all relevant inputs calling `AutoTriggerTimer.cancelAutoTrigger()`.
- **Study notes**:
  - UX logic is split between “single forced action with countdown” vs “full option chooser”.
  - Update-aware dual buttons (`reboot/shutdown` and “without updates”) are explicit and policy-visible.
  - Hardcoded black background is intentional for legibility consistency across themes.

### `sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/contents/logout/LogoutButton.qml`

- **Purpose**: Shared styled action button used by logout UI actions.
- **Important symbols/config**:
  - Extends `ActionButton` (from Breeze components).
  - Forces `Kirigami.Theme.colorSet = Complementary` with `inherit: false` to avoid theme legibility issues.
  - Large icon sizing (`Kirigami.Units.iconSizes.huge`), top alignment, focus/hover opacity behavior.
  - `Keys.onPressed` calls `AutoTriggerTimer.cancelAutoTrigger()` to stop global auto-action on keyboard interaction.
- **Dependencies**:
  - QtQuick, QtQuick.Layouts, Kirigami, `org.kde.breeze.components`, local `timer.js`.
- **Integration role**: Encapsulates consistent visual and input behavior for every action in `Logout.qml`.
- **Risks**:
  - Relies on `ActionButton` behavior defined elsewhere; style or key-handling regressions there propagate to all logout actions.
  - Cancels timer on key press only; pointer hover/click cancellation depends on surrounding logic.
- **Study notes**:
  - This file is intentionally minimal; most behavioral complexity is centralized in `Logout.qml`.

### `sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/contents/logout/timer.js`

- **Purpose**: Shared singleton-like QML JS library for cross-view auto-trigger cancellation.
- **Important symbols/config**:
  - `.pragma library` ensures shared module state.
  - `callbacks` array stores cancellation handlers.
  - `addCancelAutoTriggerCallback(callback)` registers handlers.
  - `cancelAutoTrigger()` iterates handlers and invokes each truthy callback.
- **Dependencies**:
  - No external imports; consumed by QML files (`Logout.qml`, `LogoutButton.qml`).
- **Integration role**: Global coordination primitive so user interaction in one view can cancel countdown timers in all relevant views.
- **Risks**:
  - No callback removal API; stale references may persist for session lifetime.
  - No deduplication or error isolation; one callback throwing could affect subsequent callbacks (no `try/catch`).
- **Study notes**:
  - Very small but critical for safety/UX: prevents accidental shutdown/logout after any user key interaction.

