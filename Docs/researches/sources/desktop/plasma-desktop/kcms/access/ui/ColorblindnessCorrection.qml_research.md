# Research: sources/desktop/plasma-desktop/kcms/access/ui/ColorblindnessCorrection.qml

Source group: `group-011862-7d8c15180f5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `ActivationShortcuts.qml`
- **Purpose:** UI for AccessX activation shortcuts and related feedback/timeout behavior (Sticky Keys/Slow Keys trigger shortcuts).
- **Important symbols/config:**
  - `kcm.activationGesturesSettings` bindings for `Gestures`, `AccessXTimeout`, `AccessXTimeoutDelay`, `GestureConfirmation`, `AccessXBeep`, `KeyboardNotifyAccess`.
  - `QQC2.SpinBox` (`1..30`) for timeout delay in minutes, with `IntValidatorWithSuffix` + localized `textFromValue/valueFromText`.
  - `kcm.configureKNotify()` button for notification settings handoff.
- **Dependencies:** `QtQuick`, `QtQuick.Controls`, `Kirigami`, `org.kde.kcmutils`, `org.kde.plasma.access.kcm`, plus custom `IntValidatorWithSuffix`.
- **Integration role:** One page in the accessibility KCM stack; writes directly to settings object via two-way QML handlers.
- **Risks / study notes:**
  - Parser logic strips localized `"min"` suffix; locale edge cases are worth verifying.
  - No explicit `enabled` on some descriptive labels; visual hints remain even when feature is off.
  - Good pattern reference for `SettingStateBinding.extraEnabledConditions`.

## `Bell.qml`
- **Purpose:** Configure audible bell (system/custom file) and visual bell (invert/flash/color/duration).
- **Important symbols/config:**
  - `Dialogs.FileDialog` updates `kcm.bellSettings.customBellFile`.
  - Settings keys: `SystemBell`, `CustomBell`, `CustomBellFile`, `VisibleBell`, `InvertScreen`, `VisibleBellColor`, `VisibleBellPause`.
  - Visual mode split: `invertScreen` radio and inverse `flashScreen` radio (`checked: !invertScreen`).
- **Dependencies:** `QtQuick.Dialogs`, `KQuickAddons.ColorButton`, `KCMUtils.SettingStateBinding`, Kirigami form components.
- **Integration role:** Bell subsection of accessibility KCM; mixes direct setting toggles with file chooser and color picker.
- **Risks / study notes:**
  - `flashScreen` toggles `InvertScreen` indirectly; ensure no radio desync during rapid state changes.
  - File path text field allows manual edits without validation here.
  - Accessibility metadata is present on file-chooser button (good reference).

## `ColorblindnessCorrection.qml`
- **Purpose:** Enable/configure color blindness correction effect and show static color preview swatches.
- **Important symbols/config:**
  - `kcm.colorblindnessCorrectionSettings` keys: `ColorblindnessCorrection`, `Mode`, `Intensity`.
  - Mode `ComboBox` model maps explicit values `0..3` with explanatory labels.
  - Intensity slider range `0.05..1.0` (comment notes `0.0` rollover issue).
- **Dependencies:** `KCM.SettingStateBinding`, Kirigami layouts/separator, standard Qt Quick controls.
- **Integration role:** Visual accessibility subsection; combines config controls with explanatory preview UI.
- **Risks / study notes:**
  - Hardcoded preview colors are not dynamically transformed in this file; likely illustrative, not effect-rendered preview.
  - The `0.05` lower bound is a workaround; underlying backend behavior should be inspected.
  - Good example of `valueRole/currentValue` style settings writes.

## `Invert.qml`
- **Purpose:** Toggle screen/window color inversion effect and provide shortcut configuration entry point.
- **Important symbols/config:**
  - `kcm.invertSettings.invert` via `SettingStateBinding("Invert")`.
  - Conditional hint label and shortcut button enabled only when inversion is enabled.
  - Action: `kcm.configureInvertShortcuts()`.
- **Dependencies:** Qt Quick, QQC2, Kirigami, `org.kde.kcmutils as KCM`.
- **Integration role:** Minimal feature page in accessibility KCM for invert effect control + shortcut handoff.
- **Risks / study notes:**
  - Padding logic depends on `invertBox.contentItem` for RTL/LTR alignment; check style compatibility across themes.
  - Straightforward pattern for “toggle + configure shortcuts”.

## `KeyboardFilters.qml`
- **Purpose:** Configure Slow Keys and Bounce Keys behavior and bell feedback options.
- **Important symbols/config:**
  - `kcm.keyboardFiltersSettings` keys include: `SlowKeys`, `SlowKeysDelay`, `SlowKeysPressBeep`, `SlowKeysAcceptBeep`, `SlowKeysRejectBeep`, `BounceKeys`, `BounceKeysDelay`, `BounceKeysRejectBeep`.
  - Delay spinboxes (`ms`) with validators and localized suffix parsing.
  - Context help buttons describe assistive behavior semantics.
- **Dependencies:** Kirigami form/layout/help button, `KCMUtils.SettingStateBinding`, `IntValidatorWithSuffix`, plasma access kcm import.
- **Integration role:** Keyboard accessibility tuning panel with grouped sections and dependent enablement.
- **Risks / study notes:**
  - Ampersands in labels (`&pressed`, etc.) may imply mnemonic behavior; verify expected rendering in QQC2.
  - Delay parsing strips `"ms"` literal; locale/unit translation edge cases should be tested.
  - Good template for sectioned form layout with feature-gated subsettings.

## `ModifierKeys.qml`
- **Purpose:** Configure Sticky Keys and locking-key feedback/notifications.
- **Important symbols/config:**
  - `kcm.keyboardSettings` keys: `StickyKeys`, `StickyKeysLatch`, `StickyKeysAutoOff`, `StickyKeysBeep`, `ToggleKeysBeep`, `KeyboardNotifyModifiers`.
  - Multiple contextual help buttons clarify semantics (sticky latch, locking keys).
  - Notification config handoff via `kcm.configureKNotify()`.
- **Dependencies:** Qt Quick/Layouts/Controls, Kirigami, `KCMUtils.SettingStateBinding`.
- **Integration role:** Modifier-key accessibility page tied to keyboard settings object.
- **Risks / study notes:**
  - Mixed gating: some feedback options depend on `stickyKeys`, others are independent by design; confirm UX intent.
  - Good reference for progressive options under one parent feature.

## `MouseNavigation.qml`
- **Purpose:** Configure “Mouse Keys” (numpad pointer control) and movement tuning parameters.
- **Important symbols/config:**
  - `kcm.mouseSettings` keys: `MouseKeys`, `AccelerationDelay`, `RepetitionInterval`, `AccelerationTime`, `MaxSpeed`, `ProfileCurve`.
  - Range-limited spinboxes; several use `IntValidatorWithSuffix` and localized `"ms"` conversion.
  - Rich tooltip (`xi18nc`) documents numpad mappings.
- **Dependencies:** Kirigami + QQC2 + `KCMUtils`, plasma access kcm module.
- **Integration role:** Pointer accessibility subsection focused on keyboard-driven pointer motion.
- **Risks / study notes:**
  - Many timing/speed parameters are always editable in this file; if backend expects gating by `MouseKeys`, check consistency.
  - `ProfileCurve` wide numeric range (`-1000..5000`) suggests backend-specific curve semantics worth tracing.

## `ScreenReader.qml`
- **Purpose:** Manage Orca screen reader availability, enable toggle, and launcher for Orca config.
- **Important symbols/config:**
  - Local state `screenReaderInstalled` tri-state (`null` unknown, bool resolved).
  - Placeholder shown when not installed.
  - `kcm.screenReaderSettings.enabled` bound to `Enabled`; launcher action `kcm.launchOrcaConfiguration()`.
  - Install check deferred in `onVisibleChanged`: `kcm.orcaInstalled()`.
- **Dependencies:** Kirigami placeholder/form, `KCMUtils.SettingStateBinding`, Qt Quick controls/layout.
- **Integration role:** Accessibility page that bridges KCM settings and external Orca tooling.
- **Risks / study notes:**
  - Install detection occurs once per visibility transition from unknown; stale state until reopen (explicitly indicated in UI text).
  - Launch feedback surfaced via `kcm.orcaLaunchFeedback`; backend messaging quality matters.

## `ShakeCursor.qml`
- **Purpose:** Configure “shake pointer to locate cursor” effect and magnification level.
- **Important symbols/config:**
  - `kcm.shakeCursorSettings` keys: `ShakeCursor`, `ShakeCursorMagnification`.
  - Slider `2..10`, integer stepping with `SnapAlways`, tick marks.
  - Mild-to-large labels contextualize slider extremes.
- **Dependencies:** QQC2, Kirigami, `KCMUtils.SettingStateBinding`.
- **Integration role:** Wayland-specific discoverability aid page (availability handled in `main.qml`).
- **Risks / study notes:**
  - Uses `onMoved` (not `onValueChanged`), so keyboard/programmatic changes behavior should be verified.
  - Clean example of dependent control enablement with `extraEnabledConditions`.

## `ZoomMagnifier.qml`
- **Purpose:** Unified configuration for three states: full-screen zoom, magnify region, or disabled; plus shared zoom factor, gesture modifier, and shortcuts.
- **Important symbols/config:**
  - Mode selection via `QQC2.ButtonGroup` across `zoom`, `magnifier`, `none`; toggles set `kcm.zoomMagnifierSettings.zoom/magnifier`.
  - Zoom settings: `ZoomPixelGridZoom`, `ZoomMouseTracking`, `ZoomUsePatternUpscaler`, `ZoomEnableFocusTracking` (X11 visible), `ZoomEnableTextCaretTracking`.
  - Magnifier settings: `MagnifierWidth`, `MagnifierHeight`.
  - Shared settings: `SharedZoomFactor`, `ZoomPointerAxisGestureModifiers`.
  - Uses int<->double conversion helpers in spinboxes for fractional settings.
  - Shortcut entry via `kcm.configureZoomMagnifyShortcuts()`.
- **Dependencies:** Kirigami, `KCM.SettingStateBinding` + `SettingHighlighter`, `KQuickControls.KeySequenceItem`, `KWindowSystem` platform checks.
- **Integration role:** Most complex page; coordinates mutually exclusive effects and platform-dependent options (Wayland gesture availability, X11 focus tracking visibility).
- **Risks / study notes:**
  - `onToggled` handlers forcibly set paired booleans; verify no transient double-true states from backend updates.
  - Commented workaround for broken `keySequence` binding indicates fragile integration; `Connections` sync path is critical.
  - Platform gating split across `visible`/`enabled`; ensure consistent UX messaging for unsupported platforms.

## `main.qml`
- **Purpose:** Root accessibility KCM UI shell with sidebar navigation and stacked feature pages.
- **Important symbols/config:**
  - `KCMUtils.AbstractKCM` root with `elements` metadata array (`icon`, localized `title`, `defaultnessKey`, optional `available`).
  - Sidebar `ListView` delegates show default-state indicator via `kcm.defaultsIndicatorsVisible` and `kcm[defaultnessKey]`.
  - Content area uses `StackLayout` with pages in fixed order:
    `ZoomMagnifier`, `Bell`, `ModifierKeys`, `KeyboardFilters`, `MouseNavigation`, `ActivationShortcuts`, `ScreenReader`, `ColorblindnessCorrection`, `Invert`, `ShakeCursor`.
  - `Shake Pointer` entry availability: `KWindowSystem.isPlatformWayland`.
- **Dependencies:** Kirigami, KDE delegates (`IconTitleSubtitle`), `KCMUtils`, `KWindowSystem`, all sibling QML pages.
- **Integration role:** Central composition layer mapping category selection to subpage components and defaultness status.
- **Risks / study notes:**
  - Correct behavior depends on strict ordering consistency between `elements` and `StackLayout` children.
  - `available` only affects sidebar visibility; hidden-page index interactions should be checked for keyboard navigation edge cases.
  - Useful map for tracing which backend `*IsDefaults` flags correspond to which page.

