# Research: sources/desktop/plasma-workspace/lookandfeel/components/animation/RejectPasswordPathAnimation.qml

Source group: `group-012673-eff2a98984de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/lookandfeel/components/animation/RejectPasswordAnimation.qml`

**Purpose**
- Wraps and orchestrates a “reject password” shake animation for a real UI `Item` target.
- Exposes a simple `start()` API plus `finished()` signal.

**Important symbols / configuration**
- `property Item target`: real item to animate.
- `readonly property Animation __animation`: instance of `RejectPasswordPathAnimation` targeting an internal `fakeTarget` item.
- `property Binding __bindEnabled`: forces `target.enabled = false` while animation runs (`when: animation.running`), then restores prior binding/value.
- `property Binding __bindTransform`: binds `target.transform` to a `Translate { x: fakeTarget.x }`, so path animation on `fakeTarget.x` visually moves the real target.
- `function start()`: starts internal animation.
- `onFinished: root.finished()`: forwards completion.

**Dependencies**
- Qt/QML core: `QtQuick`, `QtQml`.
- Local component dependency: `RejectPasswordPathAnimation` (same directory/module).

**Integration role**
- Acts as an adapter layer: decouples path animation mechanics from the actual control.
- Prevents user interaction during reject feedback by disabling the target.
- Keeps target’s original bindings/values recoverable via `Binding.RestoreBindingOrValue`.

**Risks / edge cases**
- `__bindTransform` overwrites `target.transform` during effect; if caller already relies on transform stacks, temporary replacement may conflict.
- Requires `target` to be set; null target would break bindings/expected behavior.
- Only animates horizontal translation (`x`), no `y`/rotation effects.

**Study notes**
- Pattern is notable: animate a surrogate object (`fakeTarget`) and project motion via binding, avoiding direct mutation complexity on the real item.
- `restoreMode` usage is key to safe temporary overrides.

---

### `sources/desktop/plasma-workspace/lookandfeel/components/animation/RejectPasswordPathAnimation.qml`

**Purpose**
- Defines the concrete shake trajectory/timing as a reusable `PathAnimation` for reject-password feedback.

**Important symbols / configuration**
- `property real swing: 15`: horizontal amplitude in device-independent px.
- `property int initialDirection`: starts opposite app layout direction by default for a more jarring feel.
- `alwaysRunToEnd: true`: once started, completes full motion path.
- `duration: Kirigami.Units.longDuration <= 1 ? 1 : 600`: mostly fixed 600ms, but clamps to 1ms for reduced-animation/0-duration edge case.
- `easing.type: Easing.OutCubic`: decelerating finish.
- `path: PathPolyline`: sequence alternates between `+extreme` and `-extreme` x offsets several times, then returns to origin.

**Dependencies**
- Qt/QML: `QtQuick`, `QtQml`, `PathAnimation`, `Path`, `PathPolyline`.
- KDE Kirigami: `org.kde.kirigami as Kirigami` for duration unit / reduced animation handling.
- Uses `Application.layoutDirection`, `Qt.LeftToRight`, `Qt.RightToLeft`.

**Integration role**
- Provides low-level motion profile consumed by wrapper components (like `RejectPasswordAnimation.qml`) to implement UX feedback consistently.

**Risks / edge cases**
- Fixed 600ms may feel long/short depending on context; intentionally mostly ignores user animation speed settings.
- Assumes `initialDirection` is one of two Qt direction enums; invalid values would skew `directionFactor` logic.
- Animation correctness depends on consumer wiring target position/transform properly.

**Study notes**
- Comments reference reliability workaround for zero-duration animators (`Bug 357532`, `QTBUG-39766`), explaining `min duration = 1`.
- Path is purely horizontal oscillation; tuning `swing` and number of oscillations directly changes perceived “severity” of rejection feedback.

