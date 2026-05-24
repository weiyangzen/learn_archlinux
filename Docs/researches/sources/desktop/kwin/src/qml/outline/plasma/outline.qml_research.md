# Research: sources/desktop/kwin/src/qml/outline/plasma/outline.qml

Source group: `group-011438-e8b7b5508f60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/qml/outline/plasma/outline.qml`

### Purpose
QML `Window` used by KWin to render a transient resize/move outline frame. It follows `outline.unifiedGeometry` for window placement and draws the actual frame (`KSvg.FrameSvgItem`) at `outline.geometry`, optionally animating from a visual parent geometry for smoother transitions.

### Important symbols / configuration
- `Window` root:
  - `flags: Qt.BypassWindowManagerHint | Qt.FramelessWindowHint` (overlay-like, unmanaged/floating behavior).
  - `color: "transparent"`.
  - `visible: outline.active`.
- `outline` context property (externally injected):
  - Uses `unifiedGeometry`, `geometry`, `visualParentGeometry`, `active`.
- Animation control:
  - `animationDuration = Kirigami.Units.longDuration`.
  - `animationEnabled` toggled to suppress unwanted animation during geometry-origin changes.
- `onVisibleChanged` logic:
  - If visual parent exists, jump to parent geometry first, then animate to target geometry.
  - Otherwise jump directly to target.
- `Connections { target: outline; onUnifiedGeometryChanged() ... }`:
  - Disables animation when container window geometry moves to avoid offset/cutoff artifacts.
- `KSvg.FrameSvgItem`:
  - `imagePath: "widgets/translucentbackground"`.
  - `setGeometry()` maps absolute geometry into unified-geometry-relative coordinates.
  - `enabledBorders` dynamically removes borders touching maximize-area edges using `Workspace.clientArea(...)`.
  - `Behavior on x/y/width/height` with `NumberAnimation` (`InOutCubic`), gated by `animationEnabled`.

### Dependencies
- QML modules: `QtQuick`, `QtQuick.Window`.
- KDE/KWin modules: `org.kde.kwin` (notably `Workspace` helpers), `org.kde.ksvg` (`FrameSvgItem`), `org.kde.kirigami` (`Units`).
- Runtime dependency on injected `outline` object contract (properties/signals).

### Integration role
Acts as the Plasma-themed outline renderer in KWin’s outline subsystem. It bridges compositor/window-manager geometry state (`outline`, `Workspace`) to themed UI drawing (`FrameSvgItem`) while handling animation edge cases during visibility and container repositioning.

### Risks / edge cases
- Tight coupling to `outline` API shape; missing/changed properties/signals break behavior.
- Equality checks for border suppression assume exact geometry alignment; fractional/scaled coordinates could produce off-by-one border artifacts.
- Animation gating depends on event ordering (`visible`/`unifiedGeometryChanged`), so race-like visual glitches are possible under rapid geometry updates.
- Scene graph errors are only logged (`console.warn`), with no fallback rendering path.

### Study notes
- Key conceptual split: outer `Window` tracks unified bounds; inner `svg` tracks actual frame bounds relative to that window.
- Disabling animation before forced geometry updates is deliberate to prevent visual tearing/incorrect tweening.
- `enabledBorders` logic is important for maximizing aesthetics: avoid double/thick edges when touching screen maximize boundaries.

