# Research: sources/desktop/plasma-workspace/applets/notifications/components/NotificationReplyField.qml

Source group: `group-012456-1a905a653f79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/applets/notifications/components/ActionContainer.qml`
- **Purpose:** Footer action host that switches between an actions row and inline reply UI via `PlasmaComponents3.StackView`.
- **Important symbols/config:** `modelInterface`; `beginReply()` sets `replying`, requests focus, pushes `replyFieldComponent`; `initialItem` auto-selects reply when reply is the only action; custom `pushEnter/pushExit` opacity transitions.
- **Dependencies:** `QtQuick`, `QtQuick.Layouts`, `org.kde.plasma.components`, `org.kde.kirigami`, local `NotificationReplyField`.
- **Integration role:** Used by footer/thumbnail views to render notification actions consistently and route clicks to `modelInterface.actionInvoked(...)` or reply flow.
- **Risks:** Action count/default-action edge logic is subtle (`inHistory` + `addDefaultAction`); model arrays can desync (`actionNames` vs `actionLabels`); relies on `currentItem.activate()` existing on loaded item.

### `sources/desktop/plasma-workspace/applets/notifications/components/Body.qml`
- **Purpose:** Renders notification body text with selection and link handling.
- **Important symbols/config:** `wrapMode: TextEdit.Wrap` for unbroken strings; CSS-injected link color in RichText; `onLinkActivated` opens externally; `Binding` exports `cursorShape` to `modelInterface.bodyCursorShape`.
- **Dependencies:** `Kirigami.SelectableLabel`, `Kirigami.Theme`, `Qt.openUrlExternally`.
- **Integration role:** Central body renderer and click/link interaction bridge (`bodyClicked` signal path).
- **Risks:** Injecting raw `modelInterface.body` into rich text can expose formatting/HTML surprises; external URL open is immediate (no in-component validation).

### `sources/desktop/plasma-workspace/applets/notifications/components/DraggableFileArea.qml`
- **Purpose:** Reusable interaction layer for activate, context menu, and drag-out file behavior.
- **Important symbols/config:** Signals `activated`, `contextMenuRequested`; required `dragParent`; `DragHandler` triggers `NotificationsApplet.DragHelper.startDrag(...)`; separate handlers for tap, long-press, right-click.
- **Dependencies:** `Kirigami.Units`, `plasma.applet...NotificationsApplet.DragHelper`.
- **Integration role:** Shared by thumbnail/job icon components for file-centric notification interactions.
- **Risks:** Multiple pointer handlers can create subtle gesture conflicts across device types; drag state is global (`DragHelper.dragActive`).

### `sources/desktop/plasma-workspace/applets/notifications/components/EditContextMenu.qml`
- **Purpose:** Context menu for text/link copy and select-all operations.
- **Important symbols/config:** `target` may be `Text` or `TextEdit`; feature-detection (`copy`, `selectAll`, `selectionStart`); internal clipboard via `KQCAddons.Clipboard`.
- **Dependencies:** `PlasmaExtras.Menu/MenuItem`, `KQCAddons.Clipboard`.
- **Integration role:** Reused where right-click text actions are needed (notably job details fields).
- **Risks:** Assumes `target` is present and shaped like text item; fallback copy uses full `target.text` when selection APIs unavailable.

### `sources/desktop/plasma-workspace/applets/notifications/components/FooterLoader.qml`
- **Purpose:** Chooses footer content type: job controls, thumbnail strip, actions, or nothing.
- **Important symbols/config:** `sourceComponent` precedence: `JobType` -> `urls` -> actions/history -> `null`; `Layout.preferredHeight` workaround for `Loader` sizing propagation.
- **Dependencies:** `NotificationManager.Notifications`, local `ActionContainer`, `JobItem`, `ThumbnailStrip`.
- **Integration role:** Main footer router for notification card variants.
- **Risks:** Branch ordering defines UX priority; action-visibility condition is compound and easy to regress.

### `sources/desktop/plasma-workspace/applets/notifications/components/HeadingButtons.qml`
- **Purpose:** Header control cluster: age/ETA label + configure/minimize/close buttons.
- **Important symbols/config:** `updateAgoText()`, `generateAgoText()`, `generateRemainingText()`; time refresh via `Connections` to model and `Notifications.Globals`; tooltip with localized full timestamp.
- **Dependencies:** `NotificationManager` enums, `KCoreAddons.Format`, Plasma/Kirigami button and tooltip components.
- **Integration role:** Encapsulates all right-side header actions and dynamic time semantics.
- **Risks:** ETA math depends on `jobDetails.speed`/bytes consistency; `ago` thresholds are hand-tuned and localization-sensitive; frequent time updates rely on external signals.

### `sources/desktop/plasma-workspace/applets/notifications/components/Icon.qml`
- **Purpose:** Primary notification icon with optional job-file overlay behavior.
- **Important symbols/config:** `source` suppressed when identical to app icon; `jobIconLoader` active when `effectiveDestUrl` exists; `visible` true if own icon valid or job icon available.
- **Dependencies:** `Kirigami.Icon`, local `JobIconItem`.
- **Integration role:** Prevents duplicate app/file icon display while still exposing job file interactions.
- **Risks:** Visibility depends on loader item type-casts and optional chaining; null `source` behavior is intentional but can confuse debugging.

### `sources/desktop/plasma-workspace/applets/notifications/components/JobDetails.qml`
- **Purpose:** Detailed transfer/job metadata grid (labels, values, counts, speed).
- **Important symbols/config:** Two description rows from dynamic keys (`descriptionLabel1/2`, `descriptionValue1/2`); per-metric formatting for bytes/files/dirs/items; right-click `EditContextMenu`; preferred-height growth-only logic to avoid resize jitter.
- **Dependencies:** `PlasmaExtras.DescriptiveLabel`, `KCoreAddons.Format`, local `EditContextMenu`.
- **Integration role:** Expanded details panel used by `JobItem`.
- **Risks:** Dynamic key access and numeric assumptions can break silently if backend schema shifts; text binding is intentionally broken/rebound around context menu timing.

### `sources/desktop/plasma-workspace/applets/notifications/components/JobIconItem.qml`
- **Purpose:** File-destination icon UI for job notifications with drag/open/menu behavior.
- **Important symbols/config:** `Notifications.FileInfo` for icon/open action; `Notifications.FileMenu`; `DraggableFileArea` activation uses `openAction` fallback to `openUrl`; delayed busy indicator (`500ms`) to avoid flicker.
- **Dependencies:** Plasma buttons/indicator, Kirigami icon, Notifications plugin types, local `DraggableFileArea`.
- **Integration role:** Loaded by `Icon.qml` when job destination URL exists.
- **Risks:** Behavior differs for single-file vs other cases via URL logic; open action/object signaling depends on backend object validity.

### `sources/desktop/plasma-workspace/applets/notifications/components/JobItem.qml`
- **Purpose:** Full job footer module: speed/progress, expand details, pause/resume/cancel, file actions.
- **Important symbols/config:** `SpeedChart` + expandable `JobDetails` loader; `suspendButton` derived `paused`; file actions row with `FileMenu`; `openButton` state overrides for folder vs custom open action; states for suspended/stopped mutate chart/actions.
- **Dependencies:** `NotificationManager` job states, Notifications `FileInfo/FileMenu/Globals`, local `SpeedChart` and `JobDetails`.
- **Integration role:** Footer variant for `NotificationManager.Notifications.JobType`.
- **Risks:** State-based `onClicked` override on `openButton` is complex and can be brittle; menu checked-binding on press may need careful lifecycle handling.

### `sources/desktop/plasma-workspace/applets/notifications/components/ModelInterface.qml`
- **Purpose:** Shared QML data/signal contract between UI components and backend notification model.
- **Important symbols/config:** Large property surface (identity, body/icon, actions, job status/details, reply state, popup padding, timers) and signals for all UI intents (`actionInvoked`, `replied`, job control signals, etc.).
- **Dependencies:** `Kirigami` (width heuristic), `NotificationManager` (urgency default).
- **Integration role:** Core interface object passed through nearly every component in this directory.
- **Risks:** Many loosely typed `var`/`QtObject` fields reduce compile-time safety; correctness depends on backend populating coherent combinations.

### `sources/desktop/plasma-workspace/applets/notifications/components/NotificationHeader.qml`
- **Purpose:** Top row for app icon/name plus `HeadingButtons`.
- **Important symbols/config:** `modelInterface` property defaulting to `ModelInterface {}`; app name text joins `applicationName` and `originName`; alias exposes close-tooltip customization.
- **Dependencies:** `Kirigami.Icon`, `Kirigami.Heading`, local `HeadingButtons`.
- **Integration role:** Reusable notification header shell.
- **Risks:** Default inline `ModelInterface {}` can hide missing wiring in callers during testing.

### `sources/desktop/plasma-workspace/applets/notifications/components/NotificationReplyField.qml`
- **Purpose:** Inline reply editor with send action.
- **Important symbols/config:** `activate()` focuses text field; `hasPendingReply` bound from text emptiness; overlay `MouseArea` when not `replying` triggers `beginReplyRequested`; submit via Enter or button to `modelInterface.replied(...)`.
- **Dependencies:** Plasma text/button controls, `Notifications.Globals.popupWidth`.
- **Integration role:** Instantiated by `ActionContainer` when inline reply is active.
- **Risks:** Overlay interaction layer may interfere with some input/accessibility edge cases; `Accessible.name: "begin reply"` is hardcoded English.

### `sources/desktop/plasma-workspace/applets/notifications/components/SpeedChart.qml`
- **Purpose:** Job transfer visualization: line chart when expanded and data exists, otherwise progress bar + percent.
- **Important symbols/config:** `dataSource.appendSpeed(...)` interpolates speed points across normalized processed-byte axis (`xRange=100`, `resolution=totalBytes/xRange`); computes `speed` and `averageSpeed`; chart uses QuickCharts axis/grid/legend.
- **Dependencies:** `org.kde.quickcharts`, `ChartsControls`, `KCoreAddons.Format`, `NotificationManager`, Plasma/Kirigami controls.
- **Integration role:** Embedded in `JobItem` as the primary progress/speed indicator.
- **Risks:** `averageSpeed = processedBytes / elapsedTime * 1000` can divide by zero if `elapsedTime` is zero; interpolation assumes monotonic processed bytes and may skip visualization when totals unknown.

### `sources/desktop/plasma-workspace/applets/notifications/components/Summary.qml`
- **Purpose:** Summary heading text with job-state suffixes (paused/failed/finished).
- **Important symbols/config:** Conditional text building by `notificationType`, `jobState`, `jobError`; exposes `TextMetrics` alias.
- **Dependencies:** `Kirigami.Heading`, `NotificationManager`.
- **Integration role:** Legacy/optional summary renderer (`//TODO remove this file?` suggests possible deprecation).
- **Risks:** Likely bug: one branch checks bare `jobState` instead of `modelInterface.jobState`, which can break stopped-state labeling.

### `sources/desktop/plasma-workspace/applets/notifications/components/ThumbnailStrip.qml`
- **Purpose:** Rich thumbnail footer for URL-backed notifications (preview, blurred backdrop, drag/open/menu, actions overlay).
- **Important symbols/config:** Uses first URL only (`urls[0]` by design); `Notifications.Thumbnailer` drives pixmap/icon; blurred full-bleed background via `FastBlur`; embeds `ActionContainer` and file options menu.
- **Dependencies:** `Qt5Compat.GraphicalEffects`, Plasma/Kirigami controls, `KQCAddons.QPixmapItem`, Notifications `Thumbnailer/FileMenu`, local `DraggableFileArea` and `ActionContainer`.
- **Integration role:** Selected by `FooterLoader` when notification includes URLs.
- **Risks:** Blur and layered pixmap rendering may be performance-heavy on low-end hardware; simplification to single URL intentionally drops multi-file preview behavior.

