# Research: sources/desktop/gnome-shell/js/ui/notificationDaemon.js

Source group: `group-010241-c42898497492`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/js/ui/magnifier.js`

- **Purpose:** Implements GNOME Shell screen magnification, including zoom regions, cursor magnification, crosshairs, and color effects (invert/saturation/brightness/contrast).
- **Important symbols/config:**
  - `Magnifier` manages lifecycle/state for all `ZoomRegion`s.
  - `ZoomRegion` owns viewport/ROI math, mouse/focus/caret tracking, lens/fullscreen modes.
  - `Crosshairs` draws configurable crosshair geometry.
  - `MagShaderEffects` wraps `Shell.InvertLightnessEffect`, `Clutter.BrightnessContrastEffect`, `Clutter.DesaturateEffect`.
  - GSettings schema `org.gnome.desktop.a11y.magnifier` keys drive runtime behavior (`mag-factor`, tracking modes, crosshair settings, color controls).
- **Dependencies:** Heavy use of `Clutter`, `St`, `Shell`, `Meta`, `Atspi`, `GLib`, `Gio`, plus local modules `main.js`, `background.js`, `focusCaretTracker.js`, `pointerWatcher.js`, `params.js`.
- **Integration role:** Created by `Main` as global `magnifier`; tracks pointer via `PointerWatcher`, focus/caret via AT-SPI events, clones `Main.uiGroup` to render transformed content.
- **Risks/edge cases:**
  - Cursor sprite scale uses a documented heuristic workaround (`_textureScale()`), not authoritative compositor API.
  - Most settings updates apply only to first zoom region; multi-region behavior can diverge.
  - Complex async/event interactions (pointer rest timeout, monitor changes, focus/caret events) can cause subtle ordering bugs.
  - Cursor hide/show inhibition must remain balanced to avoid stuck cursor visibility/focus behavior.
- **Study notes:** Focus on `_changeROI()`, `_centerFromPoint*()` strategies, and how lens mode mutates viewport vs ROI; these are core to motion behavior and user-perceived stability.

## FILE: `sources/desktop/gnome-shell/js/ui/main.js`

- **Purpose:** Shell bootstrap/orchestrator; initializes core UI/services, global singletons, theme/resources, modal/input handling, deferred work, session-mode reactions.
- **Important symbols/config:**
  - `start()` and `_initializeUI()` are primary boot paths.
  - Exported globals (`layoutManager`, `messageTray`, `magnifier`, `panel`, `overview`, etc.) are cross-module anchors.
  - Theme pipeline: `_getDefaultStylesheet()`, `_loadDefaultStylesheet()`, `loadTheme()`, `reloadThemeResource()`.
  - Modal APIs: `pushModal()` / `popModal()` with `modalActorFocusStack` and `actionMode`.
  - Deferred work APIs: `initializeDeferredWork()` / `queueDeferredWork()`.
- **Dependencies:** Nearly every major shell UI/misc module; GNOME platform libs (`Gio`, `GLib`, `Meta`, `Shell`, `St`, `GObject`).
- **Integration role:** Central dependency root; wires lifecycle, D-Bus services, session state, animation policy, lock/welcome flows, extension manager startup.
- **Risks/edge cases:**
  - Initialization order is critical; many modules assume globals exist.
  - Modal stack bookkeeping is delicate; incorrect pop order throws and can destabilize focus/action mode.
  - `loadTheme()` throws if no stylesheet resolves, making theme discovery failures fatal.
  - Deferred queue and timeout logic can hide timing bugs under load.
- **Study notes:** Track how `sessionMode` updates propagate to keybindings/remote access/theme; this file defines most shell-wide policy transitions.

## FILE: `sources/desktop/gnome-shell/js/ui/messageList.js`

- **Purpose:** Renders message center UI components: message cards, grouped notifications, media controls, expand/collapse behavior, custom layouts/effects.
- **Important symbols/config:**
  - `Message`, `NotificationMessage`, `MediaMessage`, `NotificationMessageGroup`, `MessageView`.
  - Layout managers: `ScaleLayout`, `LabelExpanderLayout`, `MessageGroupExpanderLayout`, `MessageViewLayout`.
  - `URLHighlighter` detects/click-opens links and styles them.
  - `FadeEffect` (GLSL) controls highlight/fade around expanded groups.
  - Timing constants (`MESSAGE_ANIMATION_TIME`, group expansion offsets/limits).
- **Dependencies:** `St`/`Clutter`/`GObject` UI stack, `Main`, `MessageTray`, `Mpris`, utility/date/error helpers.
- **Integration role:** Presentation layer for notification and media data from `messageTray.js`/`mpris.js`; manages keyboard focus, animation, and scroll-adjustment behavior.
- **Risks/edge cases:**
  - Many async animations with mutable child order can race under rapid updates.
  - Focus-chain behavior changes when groups expand/collapse; accessibility regressions are possible.
  - URL hit-testing uses text layout coordinates and may be fragile with markup/wrapping changes.
  - Expanded-group scroll adjustment offset logic is complex and sensitive to insertion/removal above group.
- **Study notes:** Read `MessageView._setExpandedGroup()` and `NotificationMessageGroup` paint/pick inversion together; that pairing explains stacking/interaction semantics.

## FILE: `sources/desktop/gnome-shell/js/ui/messageTray.js`

- **Purpose:** Notification domain model + banner state machine: policies, sources, notifications, queueing, banner display/hide, focus handling.
- **Important symbols/config:**
  - Enums: `State`, `NotificationDestroyedReason`, `Urgency`, `PrivacyScope`.
  - Policy classes: `NotificationPolicy`, `NotificationGenericPolicy`, `NotificationApplicationPolicy` (GSettings-backed).
  - Core types: `Notification`, `Source`, `MessageTray`.
  - Banner behavior constants: `NOTIFICATION_TIMEOUT`, queue/source caps, hover/leave timeouts.
- **Dependencies:** `Main`, `Layout`, `MessageList`, session presence (`gnomeSession.js`), platform libs.
- **Integration role:** Sits between producers (notification daemons, app sources) and UI consumers (`messageList`/panel indicators); enforces per-app/global notification policy.
- **Risks/edge cases:**
  - `_updateState()` is a dense state machine; reentrancy and transient flags (`_notificationExpired`, `_notificationRemoved`) are easy failure points.
  - Queue capping can drop non-critical banners by design; behavior may be misread as loss.
  - Hover/pointer heuristics include multiple timers and positional thresholds, prone to UX corner cases.
  - Policy hot-changes can add/remove sources dynamically; clients must tolerate source churn.
- **Study notes:** For debugging banner bugs, inspect transitions through `HIDDEN/SHOWING/SHOWN/HIDING` and timeout-reset paths first.

## FILE: `sources/desktop/gnome-shell/js/ui/modalDialog.js`

- **Purpose:** Reusable system modal dialog container with lightbox/background blocking, modal grab integration, open/close/fade state transitions.
- **Important symbols/config:**
  - `State` enum (`OPENED`, `CLOSED`, `OPENING`, `CLOSING`, `FADED_OUT`).
  - `ModalDialog` options via `Params.parse` (`shellReactive`, `actionMode`, fade flags, `destroyOnClose`).
  - Timing constants `OPEN_AND_CLOSE_TIME`, `FADE_OUT_DIALOG_TIME`.
- **Dependencies:** `Dialog`, `Layout.MonitorConstraint`, `Lightbox`, and central modal APIs in `Main`.
- **Integration role:** Standard modal infrastructure for shell components needing keyboard grab/focus containment and dimmed background.
- **Risks/edge cases:**
  - Modal correctness depends on strict `pushModal()`/`popModal()` balance.
  - `_fadeOutDialog()` intentionally leaves lightbox; callers must eventually `close()` or `open()` to avoid lingering blocked UX.
  - Focus restoration relies on saved actor references; destroyed actors are handled but still timing-sensitive.
- **Study notes:** The distinction between dialog visibility state and modal grab state is intentional and central to long-running “processing” dialogs.

## FILE: `sources/desktop/gnome-shell/js/ui/mpris.js`

- **Purpose:** Discovers MPRIS players on D-Bus and exposes normalized player state/actions for message UI.
- **Important symbols/config:**
  - `MprisPlayer` wraps `org.mpris.MediaPlayer2` + `.Player` proxies; emits `changed`, exposes playback controls and metadata.
  - `MprisSource` tracks bus names prefixed by `org.mpris.MediaPlayer2.` and emits `player-added/removed`.
- **Dependencies:** `Gio` D-Bus proxy wrappers from `loadInterfaceXML`, `Shell.AppSystem`, `MessageList.Source`.
- **Integration role:** Feeds `messageList.MediaMessage` cards with current media status and control callbacks.
- **Risks/edge cases:**
  - Async proxy readiness and bus owner churn can race with UI listeners.
  - Metadata is often malformed; code validates/falls back (`Unknown artist/title`, empty cover URL).
  - Player visibility is gated by `canPlay`; additions/removals can happen without bus name changes.
- **Study notes:** `raise()` prefers app activation over `Raise()` to avoid focus-stealing limits; this explains some “why didn’t player window raise” reports.

## FILE: `sources/desktop/gnome-shell/js/ui/notificationDaemon.js`

- **Purpose:** Implements D-Bus notification servers for both freedesktop (`org.freedesktop.Notifications`) and GTK (`org.gtk.Notifications`), mapping incoming calls to `MessageTray` models.
- **Important symbols/config:**
  - `FdoNotificationDaemon` handles `Notify`, hint normalization, actions, replace-id logic, closed/action/activation-token signals.
  - `FdoNotificationDaemonSource` bridges app/sender identity to tray source behavior.
  - `GtkNotificationDaemon` + `GtkNotificationDaemonAppSource` support app-scoped persistent notifications and action callbacks.
  - `GtkNotificationDaemonNotification` adapts serialized GTK payloads to tray notifications.
- **Dependencies:** `Main.messageTray`, `MessageTray` classes/enums, D-Bus XML loaders, persistent state APIs, `Shell.AppSystem/WindowTracker`.
- **Integration role:** Primary ingress for app/system notifications into shell UI/policy/queue pipelines.
- **Risks/edge cases:**
  - Identity resolution fallback chain (PID, desktop-entry, appName) can misattribute notifications in ambiguous cases.
  - Hint compatibility handling (`image-data` vs legacy keys) must stay broad; malformed hints are common.
  - Persistence load/save for GTK notifications can fail or include stale app IDs; invalid apps are explicitly filtered.
  - Source lifetime tied to sender name only when appropriate; short-lived senders (`notify-send`) require special handling.
- **Study notes:** Compare `NotificationDestroyedReason` mapping to FDO `NotificationClosedReason`; this translation determines external client semantics.

