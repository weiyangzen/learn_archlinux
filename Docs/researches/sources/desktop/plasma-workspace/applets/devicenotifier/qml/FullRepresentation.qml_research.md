# Research: sources/desktop/plasma-workspace/applets/devicenotifier/qml/FullRepresentation.qml

Source group: `group-012438-705392597f4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/applets/devicenotifier/qml/DeviceItem.qml`

**Purpose**
- UI delegate for one device row in the notifier list (`PlasmaExtras.ExpandableListItem`), including status text, icon/emblem logic, default action, and expandable per-device actions.

**Important symbols / configuration**
- Required model-fed properties: `deviceDescription`, `deviceIcon`, size/free-space fields, busy/mounted/state/result/message, `deviceActions`, `deviceEmblems`.
- Derived state:
  - `hasMessage`: whether operation/status message exists.
  - `isFree`: device not busy and not `StateInfo.NotPresent`.
  - `isOperationFinished`: finished non-idle operation.
- Timers:
  - `unmountTimer` (1s) gates unmount subtitle wording (“Removing…” vs “Don't unplug yet…”).
- Operation feedback:
  - `onIsOperationFinishedChanged` sets global `devicenotifier.popupIcon` to success/error icon based on `deviceOperationResult`.
- Action wiring:
  - `defaultActionButtonAction` enabled only when actions exist and `isFree`.
  - `defaultAction` triggers `deviceActions.actionTriggered(defaultActionName)`; restarts unmount timer if mounted.
  - Expanded `ListView` renders action buttons from `deviceActions` model roles (`Text`, `Icon`, `Name`).

**Dependencies**
- QtQuick + QQC2.
- KDE UI libs: `PlasmaExtras`, `PlasmaComponents3`, `Kirigami`.
- Applet module import (`plasma.applet.org.kde.plasma.devicenotifier`) for `StateInfo`, global `devicenotifier`, and action model contracts.

**Integration role**
- Used as delegate in `FullRepresentation.qml` list.
- Emits visual signals consumed by parent (e.g., `hasMessage` triggers highlight in full view).
- Executes backend-provided actions via `deviceActions`.

**Risks / edge cases**
- Hard dependency on `deviceActions` shape/roles; weak typing (`var`, TODO comment) makes regressions easy if backend roles change.
- Uses `deviceEmblems[0]` directly; assumes array-like availability.
- `deviceOperationResult !== 0` treats all nonzero as generic error, losing nuance.
- Timer-based text switch is UX-sensitive and could desync with real operation timing.

**Study notes**
- Confirm `StateInfo` enum values and lifecycle from C++ plugin side.
- Verify `deviceActions` model role names and `actionTriggered` signature in backend.
- Check where `popupIconTimer` is defined (referenced but not declared here), likely higher-level component/global.


### `sources/desktop/plasma-workspace/applets/devicenotifier/qml/FullRepresentation.qml`

**Purpose**
- Full popup representation of device notifier: header, scrollable grouped device list, per-item highlight animation for new messages, and empty-state placeholder.

**Important symbols / configuration**
- Root `PlasmaExtras.Representation` with `required property var appletInterface`.
- Size constraints via `Kirigami.Units` min/max layout bounds.
- Header with `Remove All` button visible when `mountedRemovables > 1` and no containment-drawn heading.
- `messageHighlight` (`PlasmaExtras.Highlight`) dynamically reparented to target item; fades out via `OpacityAnimator`.
  - Binds `appletInterface.isMessageHighlightAnimatorRunning` to animator `running`.
  - Stops/reset on `model.lastUdi === ""`.
- Main content: `PlasmaComponents3.ScrollView` + `ListView` (`notifierDialog`) using `DeviceItem` delegate.
  - Delegate listens `onHasMessageChanged` to trigger highlight.
  - Section headers by `deviceType`.
  - Placeholder shown when no devices and no running highlight animation.

**Dependencies**
- QtQuick, Window, Layouts.
- KDE modules: `org.kde.plasma.plasmoid`, `PlasmaCore`, `PlasmaComponents3`, `PlasmaExtras`, `Kirigami`.
- Local `DeviceItem` component.
- Applet model contract (`lastUdi`, device roles including `deviceType`).

**Integration role**
- Instantiated as `fullRepresentation` in `main.qml`.
- Consumes `model` and `appletInterface` from root plasmoid.
- Provides keyboard navigation/focus behavior and grouped device UX.

**Risks / edge cases**
- Highlight reparenting/binding (`parent = item`, width/height bindings) can break if delegate is destroyed mid-animation.
- Cast usage `(contentItem as ListView)` assumes content item type stability.
- `Remove All` button has no `onClicked` here; likely expected via outer bindings or omission (worth verifying behavior path).
- Large `cacheBuffer: 1000` is intentional but may impact memory for large lists.

**Study notes**
- Verify how/where `unmountAll` button click is connected (if at all).
- Inspect model role schema for sectioning (`deviceType`) and `lastUdi` semantics.
- Check accessibility/focus behavior under keyboard-only navigation and dynamic highlight reparenting.


### `sources/desktop/plasma-workspace/applets/devicenotifier/qml/main.qml`

**Purpose**
- Plasmoid root/controller: config-driven device filtering, popup behavior, panel icon/status logic, full representation hookup, and contextual actions.

**Important symbols / configuration**
- `DeviceFilterControl` (`filterModel`) computes `filterType` from config flags:
  - `allDevices`, `removableDevices`, else `Unremovable`.
- New-device behavior (`onLastUdiChanged`):
  - If `lastDeviceAdded` and `popupOnNewDevice`, dismiss USB-added notification, open popup, mark `spontaneousOpen`.
- Derived properties:
  - `openAutomounterKcmAuthorized` from `KAuthorized.authorizeControlModule`.
  - `inPanel` by plasmoid location edges.
  - State: `itemClicked`, `currentIndex`, `mountedRemovables`, `isMessageHighlightAnimatorRunning`.
- Tooltip/icon/status:
  - Tooltip reflects latest device.
  - Icon chooses latest device icon (except `kdeconnect`) and symbolicizes in panel.
  - `Plasmoid.status` active when devices exist or highlight animation running.
- `fullRepresentation: FullRepresentation { model: filterModel; appletInterface: devicenotifier }`.
- Internal configure action opens `kcm_device_automounter`.
- Context menu actions:
  - Remove all unmountables.
  - Mutually-exclusive filters via `ActionGroup`.
  - Toggle popup-on-new-device.

**Dependencies**
- QtQuick, `org.kde.plasma.plasmoid`, `PlasmaCore`, `Kirigami`.
- KDE config/auth modules: `org.kde.kcmutils` (`KCMLauncher`), `org.kde.config` (`KAuthorized`).
- Applet import provides `DeviceFilterControl` and backend interaction surface.

**Integration role**
- Central glue between backend model/control (`DeviceFilterControl`) and UI (`FullRepresentation`, panel icon, context actions).
- Exposes state consumed by child components (`mountedRemovables`, `currentIndex`, animation-running flag).

**Risks / edge cases**
- Filter config uses three booleans that can drift inconsistent; code assumes one active path.
- `symbolicizeIconName` naively appends `-symbolic`; may produce non-existent icon names for some themes.
- `onExpandedChanged` mutates model visibility and reset state; timing issues could affect user selection persistence.
- Behavior depends on backend fields like `lastDeviceAdded`, `unmountableCount`; weak typing at QML boundary.

**Study notes**
- Review `DeviceFilterControl` C++/QML plugin for signal/property guarantees and side effects (`dismissUsbDeviceAddedNotification`, `isVisible`, counts).
- Confirm whether `spontaneousOpen` influences auto-close logic elsewhere.
- Validate action/menu consistency when config booleans are edited externally (config file, other UI).

