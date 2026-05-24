# Research: sources/desktop/plasma-workspace/applets/notifications/delegates/DelegateHistoryGrouped.qml

Source group: `group-012457-22d448c6bd60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/applets/notifications/delegates/BaseDelegate.qml`
- **Purpose**: Shared base container for notification delegates, centralizing layout defaults and common state derived from child components.
- **Important symbols/configuration**:
  - `GridLayout` base with `columns: 3`, `rowSpacing: 0`, `columnSpacing: Kirigami.Units.smallSpacing`.
  - `modelInterface` typed as `Components.ModelInterface` with default instance.
  - Child references: `body`, `icon`, `footer` (loaded footer item, not loader).
  - Derived state: `menuOpen`, `dragging`, `hasBodyText`, `textPreferredWidth`.
  - Accessibility baseline: `Accessible.NoRole`, name/description from `modelInterface`.
- **Dependencies**: `QtQuick`, `QtQuick.Layouts`, `org.kde.kirigami`, local `../components`.
- **Integration role**: Parent abstraction used by concrete delegates (`History`, `HistoryGrouped`, `Popup`) so they share behavior and bindings.
- **Risks**:
  - Implicit dependency on `modelInterface` contract (`body`, `summary`, `accessibleDescription` must be present and typed as expected).
  - `hasBodyText` checks `modelInterface.body.length > 0`; whitespace-only content still counts as body text.
- **Study notes**:
  - Verify `Components.ModelInterface` guarantees non-null string fields.
  - Check all derived bindings (`menuOpen`, `dragging`) against actual footer/icon implementations.

## `sources/desktop/plasma-workspace/applets/notifications/delegates/DelegateHistory.qml`
- **Purpose**: Standard history-list delegate with header, summary, optional body, icon, and footer actions.
- **Important symbols/configuration**:
  - Inherits `BaseDelegate`, overrides `columns: 2`.
  - Binds base pointers: `body`, `icon`, `footer`.
  - Fixed grid placement: header row 0, summary row 1 col 0, icon spanning rows 1–2 col 1, body row conditional (`2` or `1`), footer row 3.
  - `body` visibility via `delegateRoot.hasBodyText`.
- **Dependencies**: local components `NotificationHeader`, `Summary`, `Icon`, `Body`, `FooterLoader`.
- **Integration role**: Non-popup notification history presentation; likely used in notification center/history list.
- **Risks**:
  - Hard-coded row indices can leave visual gaps when summary/body visibility changes.
  - Footer assumes `FooterLoader.item` exists eventually; null timing must be tolerated by base bindings.
- **Study notes**:
  - Confirm behavior when summary is hidden and body is absent.
  - Validate row/column behavior under RTL and narrow widths.

## `sources/desktop/plasma-workspace/applets/notifications/delegates/DelegateHistoryGrouped.qml`
- **Purpose**: Grouped history delegate with timeline-like vertical marker and compact heading controls.
- **Important symbols/configuration**:
  - Inherits `BaseDelegate`, `columns: 3`.
  - Adds first-column decorative `Rectangle` (3px, `Kirigami.Theme.textColor`, `opacity 0.2`) as vertical grouping line.
  - `summaryRow` combines `Components.Summary` + spacer + `Components.HeadingButtons`.
  - Summary top margin depends on summary line metrics vs heading height.
  - Optional body and footer, icon in column 2.
- **Dependencies**: `Kirigami` units/theme, local components (`Summary`, `HeadingButtons`, `Body`, `Icon`, `FooterLoader`).
- **Integration role**: Visual variant for grouped notifications, emphasizing thread/group continuity.
- **Risks**:
  - Uses summary internals (`lineCount`, `metrics.height`) indirectly; fragile if `Components.Summary` API changes.
  - Separator color TODO indicates temporary theming choice, may clash with some themes.
- **Study notes**:
  - Check grouped-layout behavior for multi-line summaries and high DPI.
  - Revisit once separator color role is available in Plasma theme API.

## `sources/desktop/plasma-workspace/applets/notifications/delegates/DelegatePopup.qml`
- **Purpose**: Interactive popup delegate for live notifications, including urgency styling, timeout progress, default action handling, and scroll-limited body.
- **Important symbols/configuration**:
  - Inherits `BaseDelegate`; `Accessible.role: Accessible.Notification`.
  - `Layout.preferredWidth` tracks footer implicit width.
  - `__firstColumn` offsets content when urgency is critical.
  - `PlasmoidHeading` with padding/margin hacks to align close button and popup borders.
  - Input workaround: `Notifications.InputDisabler.makeTransparentForInput(this)` due `QTBUG-89785`.
  - Timeout indicator bar shown only when non-critical and setting `showPopupTimeout` enabled.
  - Critical indicator: left/right 4px colored strip.
  - Default action click handlers on summary/body regions via `MouseEventListener`.
  - Body is inside `PlasmaComponents3.ScrollView`; vertical scrollbar visibility guarded to avoid binding loops.
- **Dependencies**:
  - Qt/QML: `QtQuick`, `QtQuick.Layouts`.
  - KDE UI: `PlasmaComponents3`, `PlasmaExtras`, `Kirigami`, `KQuickControlsAddons`.
  - Notification APIs: `org.kde.notificationmanager`, `plasma.applet.org.kde.plasma.notifications`.
  - Local components: `NotificationHeader`, `Summary`, `Icon`, `Body`, `FooterLoader`.
- **Integration role**: Main transient popup UI path; bridges notification model state (urgency, timeout, actions) into interactive visual behavior.
- **Risks**:
  - Multiple negative margins/padding hacks are brittle across style/theme/layout changes.
  - Click-capture layers may interfere with fine-grained body interactions (e.g., rich-text links) depending on `Components.Body` behavior.
  - Width computation (`scroll.width - scrollbar.width`) can become tight/negative in constrained geometry.
  - Complex visibility/row logic increases regression risk when adding new popup states.
- **Study notes**:
  - Trace `modelInterface` popup fields (`popupLeftPadding`, `remainingTime`, `maximumLineCount`, actions) to their C++/backend definitions.
  - Validate accessibility flow: body text is ignored intentionally in favor of delegate description.
  - Test matrix should include critical vs non-critical, timeout on/off, long body text, RTL/mirrored layout, and default action presence.

