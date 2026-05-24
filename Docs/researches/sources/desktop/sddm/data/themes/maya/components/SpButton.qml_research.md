# Research: sources/desktop/sddm/data/themes/maya/components/SpButton.qml

Source group: `group-017526-573ad00b77e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/sddm/data/themes/maya/components/SpButton.qml`

**Purpose**
- Reusable themed button component with circular icon + text label, hover/press/disabled visual states, and mouse interaction.

**Important symbols/configuration**
- Public API:
  - `property bool enabled`
  - `property alias icon`, `label`, `font`
  - Color properties: `iconColor`, `labelColor`, `hover*`, `press*`, `disableColor`
  - Signals: `pressed()`, `released()`, `clicked()`
- Layout:
  - `Row` with fixed offsets (`x:4`, `y:4`), icon area (`40x40` circle), and `Text` label (`pixelSize: 24`).
- State system:
  - `disabled`, `hover`, `pressed` with `PropertyChanges` on background and label colors.
- Transition tuning:
  - Hover fade: `250ms`, press: `25ms`, disable/enable: `50ms`.
- Input handling:
  - `MouseArea` fills item, left-click only, hover-enabled, pointer cursor.

**Dependencies**
- `QtQuick 2.0` types: `Item`, `Row`, `Rectangle`, `Image`, `Text`, `State`, `Transition`, `ColorAnimation`, `MouseArea`.

**Integration role**
- Theme-level action/control primitive for SDDM Maya UI (likely used for actions like session/power/login-related controls).

**Risks / quirks**
- `enabled` only changes visuals; `MouseArea` still accepts clicks when disabled.
- Declared `pressed` and `released` signals are never emitted (`clicked` is emitted).
- `pressLabelColor` is defined but not used; pressed state uses `hoverLabelColor`.
- Transition references `"enabled"` state, but no explicit `enabled` state is defined.
- Fixed icon/label sizes may clip or mis-scale under localization/high DPI.

**Study notes**
- Check parent usage to see if `enabled` is externally enforced (or needs `MouseArea.enabled: sp_button.enabled`).
- Verify if the unused signals/properties are legacy or accidental omissions.
- Confirm intended pressed-label color behavior.

---

### `sources/desktop/sddm/data/themes/maya/components/SpClock.qml`

**Purpose**
- Live clock/date display component with configurable color and font.

**Important symbols/configuration**
- Public API:
  - `property date value: new Date()`
  - `property color tColor`
  - `property alias tFont`
- Sizing:
  - `implicitWidth/implicitHeight` bound to `Text` implicit size.
- Update loop:
  - `Timer { interval: 100; running: true; repeat: true }`
  - Updates `value` on each trigger.
- Rendering:
  - `Text` format: `"dddd, dd MMMM yyyy  HH:mm AP"`.

**Dependencies**
- `QtQuick 2.0` with `Item`, `Timer`, `Text`, `Qt.formatDateTime`.

**Integration role**
- Shared theme widget for continuously updated date/time in the login screen.

**Risks / quirks**
- Refreshes every 100ms even though display only changes by minute (`HH:mm`), causing unnecessary wakeups.
- Format mixes 24-hour token (`HH`) with meridiem (`AP`), which is semantically inconsistent.
- Locale/timezone behavior depends on runtime Qt locale defaults.

**Study notes**
- Consider `interval: 1000` (or minute-aligned updates) for efficiency.
- Decide between `HH:mm` (24h) or `hh:mm AP` (12h) for consistent formatting.

