# Research: sources/desktop/plasma-workspace/lookandfeel/components/SessionManagementScreen.qml

Source group: `group-012672-91a76063ffcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/lookandfeel/components/ActionButton.qml`
- **Purpose:** Reusable circular icon+label action button for login/lock/session screens, with focus/hover/press feedback and mnemonic keyboard activation.
- **Important symbols/configuration:** `softwareRendering` toggles outline/high-contrast behavior; enlarged hit area via `leftInset/rightInset`; opacity animations; `Kirigami.MnemonicData` + fallback `Shortcut`; `Keys.onEnterPressed/onReturnPressed` trigger `clicked()`.
- **Dependencies:** `QtQuick`, `PlasmaComponents3.AbstractButton`, `Kirigami` theme/units/mnemonics.
- **Integration role:** Likely used in action rows (shutdown/reboot/switch/etc.) inside session-management UIs; tuned for both pointer and keyboard flows.
- **Risks:** Manual mnemonic regex (`/\&[^\&]/`) can be brittle with unusual labels; custom sizing math depends on implicit widths and may misbehave with extreme localization lengths.
- **Study notes:** Explicitly avoids `OpacityAnimator` due to black flicker bug; software rendering path is treated as first-class fallback.

### `sources/desktop/plasma-workspace/lookandfeel/components/Battery.qml`
- **Purpose:** Compact battery indicator row (icon + percent text), only shown when internal batteries exist.
- **Important symbols/configuration:** `BatteryControlModel` (`hasInternalBatteries`, `pluggedIn`, `hasCumulative`, `percent`); `visible: batteryControl.hasInternalBatteries`; accessible label includes percentage.
- **Dependencies:** `org.kde.plasma.private.battery`, `PW.BatteryIcon`, `PlasmaComponents3.Label`, `Kirigami`.
- **Integration role:** Supplemental status element on greeter/lock surfaces where power state matters.
- **Risks:** Strong coupling to private battery module API; percent formatting is plain `%1%` and assumes integer-like presentation.
- **Study notes:** Layout picks icon size based on max of medium icon and text height for visual alignment.

### `sources/desktop/plasma-workspace/lookandfeel/components/Clock.qml`
- **Purpose:** Large-format time/date display for lock/login screen.
- **Important symbols/configuration:** `PlasmaClock.Clock` as source; `trackSeconds` inferred from locale short time format; oversized typography with `Text.CurveRendering`; software-rendering outline fallback.
- **Dependencies:** `org.kde.plasma.clock`, `PlasmaComponents3`, `Kirigami`, `QtQuick.Layouts`.
- **Integration role:** Primary ambient information block, likely centered in high-visibility regions.
- **Risks:** Heavy font scaling/negative letter spacing may clip with uncommon fonts/locales; locale-driven seconds tracking can cause frequent repaints.
- **Study notes:** 2025 authorship update suggests active maintenance for display quality.

### `sources/desktop/plasma-workspace/lookandfeel/components/SessionManagementScreen.qml`
- **Purpose:** Top-level composition for session management UX: user list, notifications, prompt content, and action buttons.
- **Important symbols/configuration:** Public aliases (`notificationMessage`, `actionItems`, `userListModel`, `userListCurrentIndex`, etc.); `showUserList`; `playHighlightAnimation()` bouncing notification label; dynamic `GridLayout.columns` for action buttons.
- **Dependencies:** `UserList` local component, `PlasmaComponents3`, `Kirigami`, `QtQuick.Layouts`.
- **Integration role:** Shared shell between SDDM greeter and KScreenLocker session selection/prompt flows.
- **Risks:** File itself notes anchor/layout “abuse”; `actionItemsLayout.children[0]` in width math is unsafe when empty; geometry depends on implicit spacing and can be fragile under tight vertical constraints.
- **Study notes:** Designed for cross-backend models with partially missing roles; many aliases intentionally expose internals to parent controllers.

### `sources/desktop/plasma-workspace/lookandfeel/components/UserDelegate.frag`
- **Purpose:** Fragment shader masking avatar content into anti-aliased circle with border ring.
- **Important symbols/configuration:** Radii constants (`innerRadius=0.47`, `outerRadius=0.49`, `blend=0.01`); uniform `colorBorder`; distance-based branch blending to transparent outside ring.
- **Dependencies:** Qt Quick ShaderEffect uniform conventions (`qt_Opacity`, texcoord/source bindings).
- **Integration role:** Visual polish layer for `UserDelegate.qml` avatar rendering.
- **Risks:** Hard-coded normalized radii assume square texture and specific sampling behavior; branch-heavy shader could vary across GPUs/drivers.
- **Study notes:** Comment indicates theme-change update concerns were historically relevant outside this integration.

### `sources/desktop/plasma-workspace/lookandfeel/components/UserDelegate.qml`
- **Purpose:** Interactive user tile (avatar/icon, display name, focus/click behavior) used in horizontal user picker.
- **Important symbols/configuration:** `softwareRendering` fallback outline text; `isCurrent` drives opacity and avatar size animation; image-with-icon fallback; `ShaderEffect` applying `UserDelegate.frag.qsb`; accessibility role/button + press action.
- **Dependencies:** `QtQuick`, `QtQuick.Window` (`Screen.devicePixelRatio`), `PlasmaComponents3`, `Kirigami`, compiled shader resource path.
- **Integration role:** Delegate implementation consumed by `UserList.qml`; central to account/session selection UI.
- **Risks:** Shader path/resource mismatch would break rounded border effect; source image failures rely on `Image.Error/Null` only; software path intentionally skips rounded avatar (`hideSource` logic).
- **Study notes:** `live: true` on `ShaderEffectSource` is required to avoid blurred focused avatar during animation.

### `sources/desktop/plasma-workspace/lookandfeel/components/UserList.qml`
- **Purpose:** Horizontal `ListView` wrapper for user/session candidates with keyboard selection semantics.
- **Important symbols/configuration:** `selectedUser` derived from current delegate; fixed item metrics via `Kirigami.Units`; `constrainText: count > 1`; delegate name-building logic incorporates session/TTY/display metadata and i18n.
- **Dependencies:** `UserDelegate.qml`, `Kirigami`, model roles from SDDM/KScreenLocker backends.
- **Integration role:** Feeds selected account/session back to parent via `userSelected()` on click/Enter/Return/Escape.
- **Risks:** Role optionality handling is defensive but still assumes some fields (`model.name`) exist; long translated session strings may stress constrained width.
- **Study notes:** `pragma ComponentBehavior: Bound` indicates stricter binding behavior expectations in newer QML.

### `sources/desktop/plasma-workspace/lookandfeel/components/VirtualKeyboard.qml`
- **Purpose:** Non-Wayland virtual keyboard panel wrapper with animated show/hide.
- **Important symbols/configuration:** `QtVK.InputPanel`; `activated` gate plus `InputMethod.visible`; explicit visible/hidden states controlling `y`, `opacity`, `visible`; transitions with `YAnimator`/`OpacityAnimator`.
- **Dependencies:** `QtQuick.VirtualKeyboard`, `Kirigami` timing constants.
- **Integration role:** Loaded by `VirtualKeyboardLoader.qml` on non-Wayland platforms.
- **Risks:** State and `InputMethod.visible` synchronization can race with internal reparenting (already partially mitigated by explicit `from` in show transition).
- **Study notes:** Comment documents known startup-Y bug and workaround.

### `sources/desktop/plasma-workspace/lookandfeel/components/VirtualKeyboardLoader.qml`
- **Purpose:** Orchestrates keyboard component choice (Wayland vs non-Wayland), visibility state, and main UI repositioning when keyboard appears.
- **Important symbols/configuration:** Required injected dependencies (`screenRoot`, `mainStack`, `mainBlock`, `passwordField`); `source` chosen by `Qt.platform.pluginName`; `keyboardActive` derived from loaded item; show/hide transitions script `activated` and `Qt.inputMethod.show()/hide()`.
- **Dependencies:** `QtQuick.Loader`, `QtQuick.Templates` (`StackView`, `TextField`), `Kirigami`, sibling keyboard QML files.
- **Integration role:** Mediator between auth form focus management and IME panel lifecycle.
- **Risks:** Relies on loaded `item` exposing `activated`/`active`; null/timing issues possible during load/unload; tightly coupled geometry formula to `mainBlock.visibleBoundary`.
- **Study notes:** Focus is forcibly returned to password field when keyboard activates to avoid swallowed keystrokes.

### `sources/desktop/plasma-workspace/lookandfeel/components/VirtualKeyboard_wayland.qml`
- **Purpose:** Wayland-specific keyboard bridge backed by KWin virtual keyboard state.
- **Important symbols/configuration:** `active/visible` mirror `Keyboards.KWinVirtualKeyboard.visible`; geometry from `InputMethod.keyboardRectangle`; enabling keyboard on `activated` change.
- **Dependencies:** `org.kde.plasma.workspace.keyboardlayout` (`KWinVirtualKeyboard`), `QtQuick`.
- **Integration role:** Alternate backend loaded by `VirtualKeyboardLoader.qml` under Wayland.
- **Risks:** One-way activation logic (`if (activated) enable=true`) does not explicitly disable on false; assumes compositor provides accurate keyboard rectangle.
- **Study notes:** Minimal wrapper by design; delegates most behavior to compositor-side virtual keyboard service.

### `sources/desktop/plasma-workspace/lookandfeel/components/WallpaperFader.frag`
- **Purpose:** Shader applying color matrix + global opacity to wallpaper texture.
- **Important symbols/configuration:** Uniform `colorMatrix`; output `fragColor = tex * colorMatrix * qt_Opacity`.
- **Dependencies:** Qt ShaderEffect uniform layout/bindings.
- **Integration role:** GPU stage used by `WallpaperFader.qml` to perform contrast/saturation/intensity transforms.
- **Risks:** Matrix multiplication ordering assumptions must match generated matrix in QML; precision differences (`mediump`) may affect subtle gradients.
- **Study notes:** Very small shader; most behavior is configured in QML-side matrix math.

### `sources/desktop/plasma-workspace/lookandfeel/components/WallpaperFader.qml`
- **Purpose:** Controls wallpaper blur/color grading and coordinated fade of foreground UI (main stack/footer/clock).
- **Important symbols/configuration:** `factor` (0..1) drives `FastBlur.radius` and shader matrix parameters; `lightColorScheme` adjusts intensity target; states `on/off` alter opacities and clock visibility (`alwaysShowClock` path).
- **Dependencies:** `Qt5Compat.GraphicalEffects.FastBlur`, `ShaderEffect` with `WallpaperFader.frag.qsb`, `Kirigami`.
- **Integration role:** Visual transition system for lock/login idle vs active interaction modes.
- **Risks:** `Qt5Compat.GraphicalEffects` may be performance-heavy on weaker GPUs; hard-coded intensity/contrast tuning may reduce legibility for atypical wallpapers/themes.
- **Study notes:** Uses `NumberAnimation` instead of animators in transitions due to known parallel animation interactions.

### `sources/desktop/plasma-workspace/lookandfeel/components/componentsplugin.cpp`
- **Purpose:** QML extension plugin bootstrap setting a Kirigami theme hint on the QML engine.
- **Important symbols/configuration:** `initializeEngine()` sets engine property `_kirigamiTheme = "KirigamiPlasmaStyle"`; `registerTypes()` intentionally empty.
- **Dependencies:** Qt QML plugin APIs (`QQmlExtensionPlugin`, `QQmlEngine`), Plasma headers.
- **Integration role:** Ensures component package is themed with Plasma Kirigami style when loaded.
- **Risks:** Uses stringly-typed private-ish engine property name; if upstream theme hook changes, behavior can silently regress.
- **Study notes:** No custom QML type registration implies this plugin is mostly environment/theming glue.

