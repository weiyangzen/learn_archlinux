# Research: sources/desktop/plasma-desktop/kcms/recentFiles/qml/recentFiles/ExcludedApplicationView.qml

Source group: `group-011901-4dd9aac39f7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/kcms/recentFiles/qml/recentFiles/ExcludedApplicationView.qml`

### Purpose
UI view for managing per-application exclusion in the Recent Files KCM. It renders applications from `applicationModel` as checkable tiles/list items and maps check state to “blocked/unblocked” status.

### Important symbols and configuration
- `QQC2.ScrollView` root (`id: scrollview`)
  - `enabled: applicationModel.enabled`: disables interaction when backend/model says so.
  - `readonly property bool narrowMode`: responsive switch at `width < Kirigami.Units.gridUnit * 30`.
  - `Kirigami.StyleHints.showFramedBackground: true`: framed visual style.
- `GridLayout` (`id: grid`)
  - `columns: scrollview.narrowMode ? 1 : 4`: 1-column compact mode vs 4-column grid.
  - spacing set to `0`; relies on delegate visuals.
- `Repeater { model: applicationModel }` with `QQC2.CheckDelegate`:
  - Width/height adapt to layout mode (`availableWidth / columns`; fixed taller cards in wide mode).
  - `display`: text beside icon (narrow) vs text under icon (wide).
  - Icon sizing depends on mobile/wide-display condition.
  - `opacity` reflects blocked state (`model.blocked ? 0.3 : 1.0`) with animated transition.
  - `checked: !model.blocked`; `onToggled` calls `applicationModel.toggleApplicationBlocked(model.index)`.

### Dependencies
- QtQuick, QtQuick.Layouts, QtQuick.Controls (`QQC2`).
- KDE Kirigami (`Kirigami.Units`, `Kirigami.Settings`, style hints).
- External context contract: `applicationModel` must provide:
  - properties: `enabled`
  - roles: `icon`, `title`, `blocked`, `index`
  - method: `toggleApplicationBlocked(index)`

### Integration role
Acts as the presentation/interaction layer for exclusion settings in the recent-files module. It does not implement policy itself; it reflects backend model state and forwards user toggles back to the model API.

### Risks / edge cases
- `Layout.preferredWidth` uses rounded division minus 1; may produce tight/odd pixel distribution at some widths.
- `Repeater` in a `ScrollView` renders all delegates; large model sizes could affect performance vs virtualized views.
- Correctness depends on model role naming and `toggleApplicationBlocked` semantics; mismatch breaks toggling.
- `checked` is inverse of `blocked`; future maintainers may misread intent without explicit comment.

### Study notes
- This file is a good reference for Kirigami responsive QML patterns (`narrowMode` + display/icon adjustments).
- The UI expresses blocked state through both check state and opacity, improving at-a-glance readability.
- Behavior animation is minimal and tied to Kirigami duration constants, aligning with platform UX timing.

