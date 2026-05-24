# Research: sources/desktop/plasma-workspace/shell/qml/OsdItem.qml

Source group: `group-013146-11553883b59c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/shell/qml/Osd.qml`

**Purpose**
- Thin wrapper around `OsdWindow` that hosts a single `OsdItem` and exposes its key properties to callers.
- Defines popup sizing and RTL mirroring behavior at the window level.

**Important symbols / configuration**
- `LayoutMirroring.enabled`: mirrors UI when `Application.layoutDirection === Qt.RightToLeft`.
- Property aliases forwarded to inner item `osd`:
  - `timeout`, `osdValue`, `osdMaxValue`, `osdAdditionalText`, `icon`, `showingProgress`.
- Width policy:
  - `min(max(Screen.desktopAvailableWidth / 2, implicitWidth cap), floor at Kirigami grid 15)` plus paddings.
  - Effect: adaptive but never too narrow; capped to half available desktop width.
- Height: `mainItem.implicitHeight + top/bottom padding`.

**Dependencies**
- `QtQuick`
- `org.kde.kirigami`
- `org.kde.plasma.workspace.osd` (provides `OsdWindow` and likely runtime OSD plumbing)
- Internal dependency on `OsdItem.qml`.

**Integration role**
- Public-facing composition point for OSD popup instances in Plasma shell QML.
- Keeps calling code simple by exposing aliases instead of requiring direct access to child internals.

**Risks**
- Width formula depends on `Screen.desktopAvailableWidth`; behavior on unusual multi-screen/scale scenarios depends on Qt screen binding semantics.
- Aliasing means API stability of `Osd.qml` is tightly coupled to property names in `OsdItem`.

**Study notes**
- Read this as the contract layer; most rendering/business behavior lives in `OsdItem.qml`.
- Good place to inspect when debugging popup geometry or RTL layout issues.

---

## `sources/desktop/plasma-workspace/shell/qml/OsdItem.qml`

**Purpose**
- Implements OSD content UI: icon, label, optional progress bar, and percentage display.
- Supports both plain text OSD and progress-style OSD with danger-level color cues.

**Important symbols / configuration**
- Core properties:
  - `timeout` (default `1800` ms), `osdValue`, `osdMaxValue` (default `100`), `osdAdditionalText`, `icon`, `showingProgress`.
- `formatPercent(number)`: localized percent string via `i18nc`.
- `Kirigami.Icon.source`: `root.icon` plus `-rtl` suffix in RTL mode.
- Main text label:
  - `text: (showingProgress ? osdAdditionalText : osdValue) ?? ""`
  - elided single-line heading.
- Progress mode:
  - `ProgressBar.to = osdMaxValue`, `value = Number(osdValue)`.
  - `TextMetrics` precomputes widest percentage label (`osdMaxValue`) to prevent width jitter.
- Percentage color thresholds:
  - `<=100`: normal text color
  - `101..125`: neutral warning
  - `>125`: negative/danger color
  - Comment notes this logic must match plasma-pa copies.

**Dependencies**
- `QtQuick`, `QtQuick.Layouts`
- `org.kde.plasma.components` (`ProgressBar`)
- `org.kde.plasma.extras` (`Heading`)
- `org.kde.kirigami` (spacing, icon sizing, theme colors)

**Integration role**
- Presentation component consumed by `Osd.qml`.
- Encapsulates all visual/formatting behavior for OSD values and progress state.

**Risks**
- `Number(root.osdValue)` can become `NaN`; progress rendering then depends on control fallback behavior.
- Cross-module duplication of threshold logic (“keep in sync” with plasma-pa) risks drift/regression.
- RTL icon variant assumes `icon-rtl` naming convention exists; missing variant may degrade icon quality/consistency.

**Study notes**
- This file is the primary source for OSD UX behavior and visual semantics.
- If changing volume/safety messaging, audit matching logic in referenced plasma-pa files to avoid inconsistent warnings across UI surfaces.

