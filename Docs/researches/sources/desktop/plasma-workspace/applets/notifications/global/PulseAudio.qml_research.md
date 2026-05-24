# Research: sources/desktop/plasma-workspace/applets/notifications/global/PulseAudio.qml

Source group: `group-012458-5385d4626aec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [Globals.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/notifications/global/Globals.qml)
- **Purpose**: Singleton coordinator for all notification plasmoid instances. Centralizes Do Not Disturb (DND) state, popup model/filtering, popup geometry/stacking, shortcut handling, and shared timing updates (`timeChanged`).
- **Important symbols/config**
  - `inhibited` + `checkInhibition()`/`revokeInhibitions()`/`toggleDoNotDisturbMode()`: computes and mutates effective DND from timer, app inhibitions, fullscreen, mirrored screens.
  - `popupLocation`, `screenRect`, `popupWidth`, `popupSpacing`, `popupMaximumScreenFill`: core placement/layout policy across desktop/mobile.
  - `ratePlasmoids()`, `adopt()`, `forget()`: heuristic ranking for which plasmoid anchors popup placement.
  - `positionPopups()`: main stacking algorithm with edge distance, center/edge alignment fallback, obstruction avoidance (`obstructingDialog`), and max-screen-fill visibility culling.
  - `popupNotificationsModel` (`NotificationManager.Notifications`): filtering/sorting/grouping/urgency policy; dynamically changes whitelist/urgency under DND.
  - `popupInstantiator` delegate `NotificationPopup`: binds notification fields, action handlers (default/action/reply/url/file/job controls), timeout behavior, fallback window activation via `TaskManager.TasksModel`.
  - `pulseAudio` loader integration: mutes/unmutes notification stream when DND toggles.
- **Dependencies**
  - Qt/QML: `QtQuick`, `QtQuick.Window`, `QtQml`.
  - KDE modules: `org.kde.notificationmanager`, `org.kde.taskmanager`, `org.kde.plasma.core`, `org.kde.plasma.clock`, `org.kde.kirigami`, local `NotificationPopup`, `PulseAudio.qml`, and notifications shortcut plugin.
- **Integration role**
  - Acts as runtime “control plane” between NotificationManager backend state and visible popup UX.
  - Bridges notification actions to app/window activation (`TasksModel`) and lifecycle operations (close/dismiss/expire/invoke/reply/job actions).
  - Synchronizes UI behavior with global shortcuts and system context changes (screen geometry, panel movement, focus dialogs).
- **Risks / fragile points**
  - High coupling: one singleton owns placement, filtering, lifecycle, sound, and shortcuts; regressions can have broad blast radius.
  - Placement complexity: many geometry branches (panel edge, screen half, obstruction, center mode); easy to introduce off-by-one/overlap bugs.
  - Mutable list sorting pattern (`newPlasmoidItems = plasmoidItems; sort`) depends on reassignment for change signaling; subtle behavior if assumptions change.
  - DND sound state relies on tracked flag `notificationSoundsInhibited`; unexpected external mute changes may desync expectations.
  - Fallback default-action logic depends on `desktopEntry`↔`AppId` naming conventions and task model grouping semantics.
- **Study notes**
  - Trace `NotificationPopup` API expectations and `modelInterface` contract to verify action/timeouts semantics.
  - Validate multi-screen/panel scenarios and pinned dialog obstruction behavior with runtime tests.
  - Review `NotificationManager.Settings` persistence keys used here for migration/backward-compat concerns.

### [PulseAudio.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/notifications/global/PulseAudio.qml)
- **Purpose**: Minimal adapter over Plasma volume internals to find and control the notification event stream mute state.
- **Important symbols/config**
  - `notificationStreamId = "sink-input-by-media-role:event"`: hard-coded target stream identifier.
  - `StreamRestoreModel` + `Instantiator` delegate exposing `name`, `muted`, `mute()`, `unmute()`.
  - `onObjectAdded`: captures matching stream into `notificationStream`.
- **Dependencies**
  - `QtQuick`
  - `org.kde.plasma.private.volume` (`StreamRestoreModel`), marked private/internal API surface.
- **Integration role**
  - Loaded by `Globals.qml` via `Loader`; DND toggle mutates this stream mute state to silence notification sounds and optionally restore prior state.
- **Risks / fragile points**
  - Uses private module (`plasma.private.volume`), so API stability is weaker.
  - Stream matching is string-based and assumes media-role naming remains unchanged.
  - No explicit handling for stream removal/replacement after capture.
- **Study notes**
  - Confirm lifecycle behavior when audio backend restarts or device/profile changes.
  - Check whether newer framework alternatives (noted TODO about pulseaudio-qt) are available and migration-ready.

