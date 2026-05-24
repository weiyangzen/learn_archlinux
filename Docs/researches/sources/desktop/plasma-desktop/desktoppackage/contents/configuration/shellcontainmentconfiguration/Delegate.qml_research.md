# Research: sources/desktop/plasma-desktop/desktoppackage/contents/configuration/shellcontainmentconfiguration/Delegate.qml

Source group: `group-011786-9600bed5f1d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/desktoppackage/contents/configuration/shellcontainmentconfiguration/Delegate.qml`

**Purpose**
- UI delegate representing one screen in Plasma’s shell containment configuration.
- Renders a screen preview, overlays its containments/panels, supports drag-and-drop moving containments across screens, and exposes context-menu actions (move/swap/remove).

**Important symbols and configuration**
- `QQC2.Control` root with key props:
  - `screenName`, `screenId` from `model`.
  - `viewPort` (layout sizing input), `containsDrag` (drop-highlight state).
- Width logic:
  - `delegate.width` dynamically fits multiple delegates in viewport using `Kirigami.Units.gridUnit` and `repeater.count`.
- `containmentRepeater` (`model: containments`):
  - Each `contRect` maps to one containment (`model.edge`, `model.edgePosition`, `model.imageSource`, `model.isDestroyed`, etc.).
  - State machine: `floating`, `top`, `right`, `bottom`, `left` sets geometry via `homeX/homeY` and `edgeDistance`.
- Drag flow:
  - `DragHandler` tracks hovered delegate via `childAt(...)`, toggles `targetDelegate.containsDrag`, and on drop calls `containmentRepeater.model.moveContainementToScreen(...)`.
  - `resetAnim` animates containment back/home or into target delegate coordinate offset.
- Context menu:
  - Per-screen move/swap items from `ShellContainmentModel`.
  - Remove action:
    - floating desktop: `ShellContainmentModel.remove(screenId)`
    - panel: `containments.remove(containmentId)`
  - Visibility logic prevents removing active floating desktop (`itemVisible`).

**Dependencies**
- Qt/QML: `QtQuick`, `QtQuick.Controls`, `QtQuick.Layouts`, `QtQuick.Window`.
- KDE UI/theming: `org.kde.kirigami`.
- External context models/APIs expected from parent scope:
  - `model` (screen metadata), `containments` model (containment list + move/remove methods),
  - `ShellContainmentModel` (screen actions/removal),
  - `repeater` (count used in width calculation).

**Integration role**
- Acts as the per-screen building block inside the shell containment configuration page.
- Bridges user gestures (drag/drop, menu actions) to model operations that mutate containment placement across screens.

**Risks / edge cases**
- `childAt`-based drop target detection depends on visual stacking/hit geometry; overlapping items could misidentify targets.
- Correctness relies on externally provided methods and naming (`moveContainementToScreen` spelling must match model API exactly).
- State/animation coupling (`homeX/homeY`, `x/y`, and `targetDelegatePos`) can cause subtle jump/offset bugs if geometry changes mid-drag.
- `contextMenuRepeater.anyActionAvailable: count > 1` assumes one hidden self-action is always present; if model behavior changes, menu visibility logic may be wrong.

**Study notes**
- Good example of QML state-driven geometry plus imperative drag logic.
- `cache: false` on `Image` is intentional to reflect on-disk preview updates immediately.
- Drop-highlight is implemented per-target delegate (`containsDrag`) with animated black overlay opacity.

