# Research: sources/desktop/plasma-desktop/kcms/access/kcmaccessibilitycolorblindnesscorrection.kcfg

Source group: `group-011861-53766054a005`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/kcms/access/CMakeLists.txt`
- **Purpose:** Build and package the Accessibility KCM (`kcm_access`) and generate typed settings wrappers from `.kcfg` schemas.
- **Important symbols/config:** `kcmutils_add_qml_kcm`, `kconfig_target_kcfg_file` for 10 settings classes, `kcmutils_generate_module_data` creating `AccessibilityData`, translation domain `kcmaccess`.
- **Dependencies:** Qt (`Core`, `DBus`, `Quick`, `GuiPrivate`), KDE Frameworks (`KCMUtils`, `I18n`, `GlobalAccel`, `WindowSystem`, etc.), `X11::X11`.
- **Integration role:** Bridges static settings library (`kaccess_settings`) and runtime KCM plugin; installs selected `.kcfg` files into `${KDE_INSTALL_KCFGDIR}`.
- **Risks:** Install list omits some generated schemas (`activationgestures`, `keyboardfilters`) that are still used at build/runtime; fragile if packaging expects all schemas installed.
- **Study notes:** This file is the map of feature surface area; each `kconfig_target_kcfg_file` entry corresponds to a QML-exposed settings object in `kcmaccess.cpp`.

## `sources/desktop/plasma-desktop/kcms/access/Messages.sh`
- **Purpose:** Extract translatable strings for this KCM.
- **Important symbols/config:** `$EXTRACTRC` over `*.kcfg` into `rc.cpp`; `$XGETTEXT` over `*.cpp` and `*.qml`; output POT is `$podir/kcm_access.pot`.
- **Dependencies:** KDE translation tooling environment variables (`EXTRACTRC`, `XGETTEXT`, `podir`).
- **Integration role:** Localization pipeline input for translators.
- **Risks:** Command uses backticks and broad `find`; unusual files can be unintentionally included.
- **Study notes:** Confirms both schema labels and UI/code strings are localized.

## `sources/desktop/plasma-desktop/kcms/access/kcm_access.json`
- **Purpose:** KPlugin metadata for System Settings discovery, naming, categorization, and search keywords.
- **Important symbols/config:** `KPlugin` block, `X-DocPath`, `X-KDE-System-Settings-Parent-Category: input-devices`, `X-KDE-Weight: 220`, very large multilingual `Name/Description/Keywords`.
- **Dependencies:** KDE plugin loader and System Settings indexing.
- **Integration role:** Determines how/where the module appears and how it is searchable.
- **Risks:** Extremely large keyword tables are hard to maintain; duplicate/awkward terms may degrade search relevance.
- **Study notes:** Feature taxonomy in `X-KDE-Keywords` mirrors code domains (bell, sticky keys, screen reader, shake cursor, color correction, zoom/magnifier).

## `sources/desktop/plasma-desktop/kcms/access/kcmaccess.cpp`
- **Purpose:** Main KCM implementation: QML registration, settings orchestration, save/apply side effects, and helper actions.
- **Important symbols/config:**
  - `K_PLUGIN_FACTORY_WITH_JSON(... "kcm_access.json" ...)`.
  - `IntValidatorWithSuffix` strips non-digits before integer validation.
  - Registers 10 settings types + validator into `org.kde.plasma.access.kcm`.
  - `save()` detects per-item `isSaveNeeded()` and applies via config writes, detached process launch (`kaccess`), and KWin DBus effect load/unload/reconfigure.
  - Shortcut configurators for invert/zoom/magnifier via `KGlobalAccel` + `KShortcutsDialog`.
  - Orca integration: probe (`orca --version`), configure (`gsettings ... screen-reader-enabled true`, `orca --setup`).
- **Dependencies:** Qt (QProcess, DBus, Quick), KDE config/KCM/global shortcut/window APIs, KWin DBus interface `org.kde.kwin.Effects`, external commands `orca`, `gsettings`, `kaccess`.
- **Integration role:** Runtime controller between UI state and backend systems (`kaccessrc`, `kwinrc`, KWin effects, global shortcuts).
- **Risks:**
  - Heavy reliance on external commands and fixed DBus interfaces; failures are partly silent except Orca feedback.
  - `QProcess::execute("orca", "--version")` is called more than once and can block.
  - Effect switching unloads both zoom/magnifier first; transient visual disruption is possible.
- **Study notes:** Most behavioral complexity is in `save()`; tracing each `*_SaveNeeded` flag is key to understanding side effects.

## `sources/desktop/plasma-desktop/kcms/access/kcmaccess.h`
- **Purpose:** Public interface for the KCM class exposed to QML.
- **Important symbols/config:** `Q_PROPERTY` exports for all settings objects, default-state flags, Orca status/feedback, and platform check; `Q_INVOKABLE` methods for notification/shortcut/orca actions.
- **Dependencies:** `KQuickManagedConfigModule`, generated settings classes, `AccessibilityData`.
- **Integration role:** Contract between C++ backend and QML frontend.
- **Risks:** Large property surface means signal wiring must stay synchronized; missed notify signals can cause stale UI states.
- **Study notes:** Default-state properties map directly to grouped “restore defaults” UX behavior.

## `sources/desktop/plasma-desktop/kcms/access/kcmaccessibilityactivationgestures.kcfg`
- **Purpose:** Schema for AccessX activation gesture behavior in `kaccessrc` (`[Keyboard]` group).
- **Important symbols/config:** `Gestures`, `GestureConfirmation`, `KeyboardNotifyAccess` (`kNotifyAccessX` key), `AccessXTimeout`, delay default `30`, `AccessXBeep` default `true`.
- **Dependencies:** KConfigXT-generated `ActivationGesturesSettings`; consumed by KCM and likely `kaccess`.
- **Integration role:** Defines persisted toggle/delay values for keyboard accessibility gesture activation.
- **Risks:** Naming mismatch (`KeyboardNotifyAccess` vs `kNotifyAccessX`) may confuse maintainers.
- **Study notes:** Distinguish this from sticky/slow/bounce keys schemas; this one governs activation workflow, not key filtering mechanics.

## `sources/desktop/plasma-desktop/kcms/access/kcmaccessibilitybell.kcfg`
- **Purpose:** Schema for audible/visual bell settings in `kaccessrc` (`[Bell]`).
- **Important symbols/config:** `SystemBell` default `true`, custom sound file (`ArtsBellFile`), `VisibleBell`, `VisibleBellInvert`, `VisibleBellColor` default `Qt::red`, `VisibleBellPause` default `500`.
- **Dependencies:** `BellSettings`; notification/audio/visual behavior handled by other components.
- **Integration role:** Source of truth for bell options; `save()` also forces `kdeglobals[General] UseSystemBell=true` when any bell mode is enabled.
- **Risks:** Legacy key names (`ArtsBell*`) indicate compatibility constraints.
- **Study notes:** Visual bell duration/color are persisted here, not in KWin-specific configs.

## `sources/desktop/plasma-desktop/kcms/access/kcmaccessibilitycolorblindnesscorrection.kcfg`
- **Purpose:** Schema for KWin colorblindness correction effect settings in `kwinrc`.
- **Important symbols/config:** Plugin toggle `Plugins/colorblindnesscorrectionEnabled`; effect params `Mode` (`UInt`, default `0`) and `Intensity` (`Double`, default `1.0`).
- **Dependencies:** KWin effect `colorblindnesscorrection`; DBus reload/reconfigure in `save()`.
- **Integration role:** Persists both enablement and effect parameters used by KWin compositor.
- **Risks:** `Mode` is numeric without in-file enum docs; semantic mapping depends on external KWin code/UI.
- **Study notes:** Changes split into two paths in `save()`: load/unload on toggle change, reconfigure on parameter change.

## `sources/desktop/plasma-desktop/kcms/access/kcmaccessibilityinvert.kcfg`
- **Purpose:** Schema for KWin invert effect enablement.
- **Important symbols/config:** `Plugins/invertEnabled` mapped as `Invert` bool, default `false`.
- **Dependencies:** KWin invert effect; shortcut configuration exists in `kcmaccess.cpp`.
- **Integration role:** Minimal persisted toggle for compositor effect.
- **Risks:** Only toggle stored; no per-effect tunables here.
- **Study notes:** Runtime activation is done via DBus `loadEffect/unloadEffect` on `"invert"`.

## `sources/desktop/plasma-desktop/kcms/access/kcmaccessibilitykeyboard.kcfg`
- **Purpose:** Schema for sticky/modifier key behavior in `kaccessrc` (`[Keyboard]`).
- **Important symbols/config:** `StickyKeys`, `StickyKeysLatch` default `true`, `StickyKeysAutoOff`, `StickyKeysBeep`, `ToggleKeysBeep`, `KeyboardNotifyModifiers` (`kNotifyModifiers`).
- **Dependencies:** `KeyboardSettings`; consumed by accessibility daemon/features.
- **Integration role:** Persists modifier accessibility behavior and feedback toggles.
- **Risks:** Multiple overlapping beeps/notifications can interact in non-obvious ways for users.
- **Study notes:** Separate from key filtering (`SlowKeys/BounceKeys`) despite same `[Keyboard]` group.

## `sources/desktop/plasma-desktop/kcms/access/kcmaccessibilitykeyboardfilters.kcfg`
- **Purpose:** Schema for Slow Keys and Bounce Keys filters in `kaccessrc` (`[Keyboard]`).
- **Important symbols/config:** `SlowKeys` + delay `500`; accept/reject/press beeps; `BounceKeys` + delay `500`; bounce reject beep.
- **Dependencies:** `KeyboardFiltersSettings`.
- **Integration role:** Defines temporal keyboard filtering behavior for motor accessibility.
- **Risks:** Delay defaults materially affect typing feel; misconfiguration can mimic input lag.
- **Study notes:** If diagnosing “keyboard slow” complaints, this schema is primary.

## `sources/desktop/plasma-desktop/kcms/access/kcmaccessibilitymouse.kcfg`
- **Purpose:** Schema for Mouse Keys (keyboard-controlled pointer) in `kaccessrc` (`[Mouse]`).
- **Important symbols/config:** `MouseKeys`, `MKDelay` (`160`), `MKInterval` (`40`), `MKTimeToMax` (`30`), `MKMaxSpeed` (`30`), `MKCurve` (`0`).
- **Dependencies:** `MouseSettings`; platform input layer interpreting these values.
- **Integration role:** Persists pointer acceleration/repeat profile when using numpad-driven mouse emulation.
- **Risks:** Raw integer tuning lacks in-file bounds/units documentation.
- **Study notes:** Parameter names mirror XKB-style mousekeys terminology.

## `sources/desktop/plasma-desktop/kcms/access/kcmaccessibilityscreenreader.kcfg`
- **Purpose:** Schema for screen reader enabled state in `kaccessrc`.
- **Important symbols/config:** `[ScreenReader] Enabled` bool default `false`.
- **Dependencies:** `ScreenReaderSettings`; Orca launch/config logic in C++ is adjacent but separate.
- **Integration role:** Persistent on/off flag for screen reader integration.
- **Risks:** Enable flag alone does not guarantee Orca availability; runtime checks are separate (`orcaInstalled`).
- **Study notes:** Useful distinction: config state vs executable presence.

## `sources/desktop/plasma-desktop/kcms/access/kcmaccessibilityshakecursor.kcfg`
- **Purpose:** Schema for KWin shake-cursor effect toggle and magnification.
- **Important symbols/config:** `Plugins/shakecursorEnabled` default `true`; `Effect-shakecursor/Magnification` default `3`, min `1`.
- **Dependencies:** KWin `shakecursor` effect and DBus reload/reconfigure logic.
- **Integration role:** Controls effect activation and runtime tuning via compositor.
- **Risks:** Default enabled may surprise users on first exposure; behavior depends on compositor support.
- **Study notes:** `save()` treats enablement and magnification updates separately for efficiency.

## `sources/desktop/plasma-desktop/kcms/access/kcmaccessibilityzoommagnifier.kcfg`
- **Purpose:** Unified schema for KWin zoom and magnifier effects in `kwinrc`.
- **Important symbols/config:**
  - Toggles: `zoomEnabled` (default `true`), `magnifierEnabled` (default `false`).
  - Shared/effect params: `ZoomFactor`, mouse/focus/caret tracking, pixel grid zoom, gesture modifiers, pattern upscaler, magnifier width/height.
- **Dependencies:** KWin effects `zoom` and `magnifier`; shortcut config and DBus orchestration in C++.
- **Integration role:** Central configuration for both mutually managed magnification modes.
- **Risks:** Dual-toggle model can create ambiguous state; C++ resolves by unloading both then loading one selected effect.
- **Study notes:** `SharedZoomFactor` is reused by both effects, which is important for consistent UX tuning.

