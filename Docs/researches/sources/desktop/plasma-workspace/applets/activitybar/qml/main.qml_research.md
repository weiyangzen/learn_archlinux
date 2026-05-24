# Research: sources/desktop/plasma-workspace/applets/activitybar/qml/main.qml

Source group: `group-012424-93c9cb5da2c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/applets/activitybar/qml/main.qml`

### Purpose
Implements the Activity Bar plasmoid UI in QML: a tab-style list of Activities that lets users switch current activity, with context actions for opening the Activity Manager and Activities settings.

### Important symbols and configuration
- `PlasmoidItem`: root container; sets adaptive minimum size based on `Plasmoid.formFactor` and `tabBar` implicit dimensions.
- `Plasmoid.constraintHints: Plasmoid.CanFillArea`: allows panel area filling behavior.
- `PlasmaComponents.TabBar` (`id: tabBar`):
  - Rotates `-90` in vertical form factor to simulate left/right tab placement.
  - Swaps width/height when vertical.
  - Forces `contentHeight: height` as workaround for `QQuickTabBar` sizing behavior.
  - `position` derived from `Plasmoid.location` (`Header` on left/top, else `Footer`).
- `Repeater` + `Activities.ActivityModel`:
  - Delegates `PlasmaComponents.TabButton` with required `current`, `name`, `id`.
  - `checked: current`, `text: name`.
  - Keyboard activation (`Space`, `Enter`, `Return`, `Select`) and click both call `activityModel.setCurrentActivity(id, function() {})`.
  - Accessibility metadata (`Accessible.checked/name/description/role`) is explicitly set.
  - Focus behavior: if tab becomes current and tab bar has focus, delegate forces active focus.
- Context/config actions:
  - `Plasmoid.contextualActions`: “Show Activity Manager” -> `ActivitySwitcher.Backend.toggleActivityManager()`.
  - Internal configure action (`configureAction`): visible only if `KAuthorized.authorizeControlModule("kcm_activities")`; opens KCM via `KCMLauncher.openSystemSettings("kcm_activities")`.
  - Registered with `Plasmoid.setInternalAction("configure", configureAction)` on completion.

### Dependencies
- Qt: `QtQuick`, `QtQuick.Layouts`.
- KDE Plasma/QML modules: `org.kde.plasma.plasmoid`, `org.kde.plasma.core`, `org.kde.plasma.components`.
- KDE Activities stack: `org.kde.activities`, `org.kde.plasma.activityswitcher`.
- KDE system integration: `org.kde.kcmutils` (`KCMLauncher`), `org.kde.config` (`KAuthorized`), `org.kde.kirigami` (spacing units).
- i18n calls (`i18n`, `i18nc`) assumed available in runtime context.

### Integration role
Acts as the UI bridge between Plasma shell panel containment and Activities backend state:
- Reads activity list/current state from `Activities.ActivityModel`.
- Triggers activity changes through `setCurrentActivity`.
- Exposes shell-level actions for activity manager toggling and KCM entry-point, respecting authorization policy.

### Risks and edge considerations
- Visual workaround (`rotation` and forced `contentHeight`) indicates dependency on TabBar internals; upstream component behavior changes could break sizing/placement.
- `setCurrentActivity(..., function() {})` ignores callback result/error handling.
- `PlasmaComponents` note indicates known limitation (no left/right tab positions in PC3), so orientation behavior is partly workaround-driven.
- Focus logic depends on `tabBar.activeFocus`; subtle keyboard focus regressions possible in panel navigation contexts.

### Study notes
- Verify runtime behavior in both horizontal and vertical panels, especially tab sizing and hit targets after rotation.
- Trace `Activities.ActivityModel` contract for callback semantics and failure modes of `setCurrentActivity`.
- Check whether newer Plasma Components versions offer native left/right tab support to remove rotation workaround.
- Review accessibility in screen readers for rotated tabs and dynamic current-state updates.

