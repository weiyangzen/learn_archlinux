# Research: sources/desktop/plasma-workspace/shell/autotests/data/testpanel/contents/ui/main.qml

Source group: `group-013138-db660ff93780`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/shell/autotests/data/testpanel/contents/ui/main.qml`

### Purpose
Defines a minimal test panel `ContainmentItem` for Plasma shell autotests. It models panel sizing behavior based on orientation (horizontal vs vertical) without extra UI elements.

### Important symbols / configuration
- `ContainmentItem { id: root }`: root container expected by Plasma containment test data.
- Fixed runtime size:
  - `width: 640`
  - `height: 48`
- Orientation flag:
  - `readonly property bool verticalPanel: Plasmoid.formFactor === PlasmaCore.Types.Vertical`
- Orientation-dependent implicit sizing:
  - `implicitWidth: verticalPanel ? 32 : 800`
  - `implicitHeight: verticalPanel ? 800 : 32`
- Layout hints mirror implicit sizes:
  - `Layout.preferredWidth: implicitWidth`
  - `Layout.preferredHeight: implicitHeight`

### Dependencies
- `QtQuick`
- `QtQuick.Layouts` (for `Layout.preferredWidth/Height`)
- `org.kde.plasma.core as PlasmaCore` (for `Types.Vertical`)
- `org.kde.plasma.plasmoid` (for `Plasmoid.formFactor`, `ContainmentItem`)

### Integration role
Serves as deterministic fixture data for shell autotests under `testpanel`, likely validating panel geometry/orientation handling and layout negotiation in containment code paths.

### Risks / caveats
- Hard-coded dimensions may mask behavior under diverse DPI/theme/padding conditions.
- Binary orientation logic (`Vertical` vs non-vertical) assumes all non-vertical form factors should behave as horizontal.
- No child items: useful for geometry tests, but not representative of real panel content interactions.

### Study notes
- Key behavior to trace in tests: when `Plasmoid.formFactor` flips, implicit dimensions and preferred layout values should swap consistently.
- Useful baseline fixture for isolating panel sizing regressions before testing richer panel content.

