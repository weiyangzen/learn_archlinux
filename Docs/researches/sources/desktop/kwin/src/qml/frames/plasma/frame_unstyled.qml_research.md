# Research: sources/desktop/kwin/src/qml/frames/plasma/frame_unstyled.qml

Source group: `group-011435-11edea83a9de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/qml/frames/plasma/frame_none.qml`
- **Purpose**: Minimal frame presentation for an effect frame: vertical stack of optional icon + text, with no background chrome.
- **Important symbols/config**:
  - `root.effectFrame: QtObject` is the data/config source for all rendering.
  - `ColumnLayout` with `spacing: 5`.
  - `Kirigami.Icon` size bound to `effectFrame.iconSize`; `source` bound to `effectFrame.icon`; shown only when `valid`.
  - `QQC2.Label` uses `Text.PlainText`, `Text.ElideRight`, `font: effectFrame.font`, visible only when `text !== ""`.
- **Dependencies**:
  - QtQuick, QtQuick.Layouts, QtQuick.Controls (`QQC2`), `org.kde.kirigami`.
- **Integration role**: One of several style variants for KWin plasma effect frames; likely selected when “no frame” visual style is requested.
- **Risks**:
  - Many direct bindings to `effectFrame.*` assume non-null `effectFrame`; null initialization may be fragile depending on load timing.
  - Label visibility is based on resolved `text`, but property access still depends on `effectFrame`.
- **Study notes**:
  - Compare with styled/unstyled variants to see shared API contract of `effectFrame` (`iconSize`, `icon`, `font`, `text`).
  - `Text.PlainText` is a deliberate safety/consistency choice (no rich text rendering).

### `sources/desktop/kwin/src/qml/frames/plasma/frame_styled.qml`
- **Purpose**: Themed/plasma-styled effect frame with background SVG and horizontal icon+label content.
- **Important symbols/config**:
  - `KSvg.FrameSvgItem` (`imagePath: "widgets/background"`) provides theme frame; `opacity` bound to `effectFrame.frameOpacity`.
  - `implicitWidth/implicitHeight` include layout size plus theme fixed margins.
  - `RowLayout` anchors margins from `frameSvg.fixedMargins`.
  - `Kirigami.Icon` includes `animated: effectFrame.crossFadeEnabled` (extra behavior vs other variants).
  - `PlasmaComponents.Label` with plain text + elide + font binding from `effectFrame`.
- **Dependencies**:
  - QtQuick, QtQuick.Layouts, Kirigami, `org.kde.ksvg`, `org.kde.plasma.components`.
- **Integration role**: “Native Plasma look” frame implementation; uses theme assets and margins to align with KDE visual system.
- **Risks**:
  - Same null `effectFrame` binding exposure as other files.
  - Tight coupling to `"widgets/background"` asset semantics and `fixedMargins`; theme changes could alter geometry unexpectedly.
- **Study notes**:
  - This is the most integration-heavy variant (theme engine + plasma label).
  - Useful reference for how KWin effect QML consumes KDE theming primitives.

### `sources/desktop/kwin/src/qml/frames/plasma/frame_unstyled.qml`
- **Purpose**: Simple custom-drawn frame (rounded dark rectangle) without SVG theme dependency.
- **Important symbols/config**:
  - Root `Rectangle` color: `Qt.rgba(0, 0, 0, effectFrame.frameOpacity)`.
  - `radius: Kirigami.Units.cornerRadius`.
  - `implicitWidth/implicitHeight` from `RowLayout` plus symmetric margins.
  - `RowLayout` uses `anchors.margins: layout.spacing`, `spacing: 5`.
  - Icon bindings similar to other variants; label is `QQC2.Label` with forced `color: "white"`.
- **Dependencies**:
  - QtQuick, QtQuick.Layouts, QtQuick.Controls (`QQC2`), Kirigami.
- **Integration role**: Fallback/neutral frame style: controlled opacity and geometry without plasma SVG assets.
- **Risks**:
  - Same `effectFrame` nullability concern.
  - Hardcoded white text on semi-transparent black may not adapt to all compositor/background contexts.
- **Study notes**:
  - Good contrast with `frame_styled.qml`: trades theme fidelity for low dependency and predictable rendering.
  - Confirms shared `effectFrame` API expectations across all three variants.

