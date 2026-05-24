# Research: sources/desktop/plasma-desktop/kcms/mouse/ui/bindings.qml

Source group: `group-011897-de82197cdd37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/kcms/mouse/ui/Header.qml`
- **Purpose**: Shared header container that renders two status/info banners for the mouse KCM: save/load state and hotplug state.
- **Important symbols/config**:
  - `required property Mouse.message saveLoadMessage`
  - `required property Mouse.message hotplugMessage`
  - Two `Message` child components, both `Layout.fillWidth: true`; hotplug message enables `showCloseButton`.
- **Dependencies**:
  - `QtQuick.Layouts` for `ColumnLayout`.
  - `org.kde.plasma.private.kcm_mouse` for `Mouse.message` typed properties.
  - Local `Message.qml` component.
- **Integration role**:
  - Used as `header:` in both `main.qml` and `bindings.qml`, centralizing message presentation and keeping page-level UIs consistent.
- **Risks**:
  - Hard requirement on both message objects; missing wiring from `ConfigModule` will fail component creation.
  - Behavior of close button depends on `Message.qml`/`InlineMessage` handling and message lifecycle upstream.
- **Study notes**:
  - This is a thin composition component; most semantics come from the message provider (`ConfigModule`) and `Message.qml`.

### `sources/desktop/plasma-desktop/kcms/mouse/ui/Message.qml`
- **Purpose**: Adapter from backend `Mouse.message` model to `Kirigami.InlineMessage` UI semantics.
- **Important symbols/config**:
  - `required property Mouse.message message`
  - `visible: message.type !== Mouse.MessageType.None`
  - `text: message.text`
  - `type` mapping switch:
    - `Mouse.MessageType.Error` -> `Kirigami.MessageType.Error`
    - `Information/None/default` -> `Kirigami.MessageType.Information`
  - `position: Kirigami.InlineMessage.Position.Header`
- **Dependencies**:
  - `org.kde.kirigami` (`InlineMessage`, message type enums).
  - `org.kde.plasma.private.kcm_mouse` (`Mouse.message`, `MessageType`).
- **Integration role**:
  - Reused by `Header.qml` to normalize display logic for different backend message channels.
- **Risks**:
  - Unknown future `Mouse.MessageType` values silently map to Information via `default`.
  - Relies on `message.text` quality/localization upstream; no fallback text handling here.
- **Study notes**:
  - `pragma ComponentBehavior: Bound` indicates tighter/explicit binding behavior expectations; useful when reasoning about reactive updates.

### `sources/desktop/plasma-desktop/kcms/mouse/ui/bindings.qml`
- **Purpose**: “Extra Mouse Buttons” subpage for mapping non-primary mouse buttons (`ExtraButton1..24`) to keyboard shortcuts under Wayland backend.
- **Important symbols/config**:
  - `readonly property Mouse.KWinWaylandBackend backend: KCMUtils.ConfigModule.inputBackend`
  - Page `header: Header { ... }` with save/hotplug messages.
  - `Kirigami.ColumnView.onViewChanged`: disables swipe-back interaction while capture mode is active (`!newBinding.checked` binding).
  - Global `MouseArea` (`acceptedButtons` excludes left/right/middle) captures the button to bind, then starts `newKeySequenceItem.startCapturing()`.
  - `Repeater` model:
    - Generates 24 candidate button descriptors (`ExtraButton1..24`).
    - Filters by `entry.buttonName in root.backend.buttonMapping`.
  - Existing mappings delegate: `KQuickControls.KeySequenceItem` editing `backend.buttonMapping[buttonName]`.
  - New binding flow:
    - `QQC2.Button` (`newBinding`) enters capture mode.
    - `Kirigami.InlineMessage` explains current step and provides Cancel action.
    - `newKeySequenceItem` captures final shortcut and writes back.
  - Writeback pattern everywhere: clone map (`const copy = root.backend.buttonMapping`) then reassign `root.backend.buttonMapping = copy` to trigger change propagation.
- **Dependencies**:
  - `KCMUtils.SimpleKCM` navigation/container.
  - `Kirigami`, `QQC2`, `KQuickControls.KeySequenceItem`, Qt button enums.
  - `Mouse` private KCM backend types.
- **Integration role**:
  - Opened from main page action (`push("bindings.qml")`); extends main KCM with advanced button-to-shortcut mappings.
- **Risks**:
  - `buttonCapture.lastButton` can be `undefined` if clicked button is not in filtered model; later dereference in capture-finish (`lastButton.buttonName`) could fault.
  - Model filter keyed on presence in `buttonMapping`; if backend omits supported buttons from map, UI may hide bindable controls.
  - Capture UX state is distributed across `visible/checked` flags; race/edge cases possible if focus/view changes mid-capture.
- **Study notes**:
  - Good example of QML state-machine-by-properties and backend map mutation signaling.
  - `checkForConflictsAgainst: None` means no shortcut conflict prevention by design.

### `sources/desktop/plasma-desktop/kcms/mouse/ui/main.qml`
- **Purpose**: Primary mouse KCM page for device selection and per-device settings (enablement, handedness, acceleration, scroll behavior), plus navigation to extra-button bindings.
- **Important symbols/config**:
  - `readonly property Mouse.InputBackend backend`
  - `readonly property Mouse.InputDevice device: backend.inputDevices[currentDeviceIndex] ?? null`
  - `supportsExtraButtons(device)` helper checks non-primary button support mask.
  - Top-level `actions` entry “Configure Extra Buttons…” visible only when not anonymous and when mappings or extra-button-capable devices exist; triggers `push("bindings.qml")`.
  - `header: Header { saveLoadMessage / hotplugMessage }`.
  - Device selector (`QQC2.ComboBox`) bound to `backend.inputDevices`, writes `currentDeviceIndex`.
  - Multiple capability-gated checkboxes (`supports*` flags) mutate `device` properties on toggle.
  - Pointer speed controls:
    - Slider maps libinput accel `[-1,1]` <-> UI range `[1,11]`.
    - SpinBox stores hundredths (`-100..100`) with locale-aware formatting/parsing.
    - Rebinding workaround after keyboard entry to recover Qt binding behavior.
  - Scroll speed slider uses discrete `values` list (`0.1..20`) with index lookup fallback to default `1`.
- **Dependencies**:
  - Qt Quick/Controls/Layout, Kirigami form system, KCMUtils module plumbing.
  - Backend contracts from `org.kde.plasma.private.kcm_mouse`.
- **Integration role**:
  - Core user-facing configuration surface; coordinates device model from `ConfigModule`, pushes advanced bindings page, and shows common header messages.
- **Risks**:
  - Heavy reliance on backend `supports*`/property consistency; mismatches can expose non-functional controls or stale states.
  - Numeric conversion logic (accel and scroll factors) is hand-mapped; backend range changes could desync UI.
  - Anonymous-device mode suppresses some controls/actions; behavior correctness depends on accurate `isAnonymousInputDevice`.
- **Study notes**:
  - Strong pattern of defensive null/capability checks before writes.
  - Useful reference for QML two-way UI/backend sync with explicit guards and conversion helpers.

