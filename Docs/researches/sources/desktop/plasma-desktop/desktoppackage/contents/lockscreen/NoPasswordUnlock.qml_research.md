# Research: sources/desktop/plasma-desktop/desktoppackage/contents/lockscreen/NoPasswordUnlock.qml

Source group: `group-011788-9977dc5ca325`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `LockOsd.qml`
- **Purpose:** Lock-screen OSD popup wrapper (`KSvg.FrameSvgItem`) around `OsdItem`, with auto-hide behavior.
- **Important symbols/config:** Aliases (`timeout`, `osdValue`, `osdMaxValue`, `icon`, `showingProgress`), `show()` API, `hideAnimation` (pause + fade + reset state).
- **Dependencies/integration:** Uses `org.kde.plasma.workspace.osd` `OsdItem`, Kirigami theme override (`Window` colors), and Plasma SVG frame (`dialogs/background`).
- **Risks/study notes:** Explicitly toggles `layer.enabled` to avoid progressbar compositing artifacts; resets icon/value after hide, so callers must re-set state before each show.

## `LockScreen.qml`
- **Purpose:** Thin root container and contract surface expected by `kscreenlocker`.
- **Important symbols/config:** `debug`, `notification`, signals `clearPassword()` and `notificationRepeated()`, required “magical” property `viewVisible`.
- **Dependencies/integration:** Hosts `LockScreenUi` fullscreen; enables RTL mirroring via `Application.layoutDirection`.
- **Risks/study notes:** Minimal logic here; most behavior is delegated to `LockScreenUi`, but property/signal names are integration-critical.

## `LockScreenUi.qml`
- **Purpose:** Main lock-screen interaction layer: auth flow, idle/show-hide UX, clock, footer actions, media controls, virtual keyboard, OSD loader.
- **Important symbols/config:**  
  - `handleMessage()` message aggregation/dedup handling.  
  - `Connections` to `authenticator` (failed/succeeded/prompts), `SessionManagement`, caps-lock state.  
  - `MouseArea` state machine (`uiVisible`, `blockUI`, escape handling, fade timers).  
  - `StackView` with `MainBlock` -> optional switch to `NoPasswordUnlock`.
- **Dependencies/integration:** Heavy runtime coupling to injected globals/objects (`root`, `authenticator`, `config`, `wallpaper`, `kscreenlocker_userName`, etc.), plus KDE components (`PW`, keyboard indicator, sessions, Breeze).
- **Risks/study notes:**  
  - Many timed transitions (fadeout, grace lock, notification clear) can race with user input/auth state.  
  - Behavior depends on implicit external context objects not declared in-file.  
  - Uses software-rendering fallback to disable shadow effects (performance/compat path).

## `MainBlock.qml`
- **Purpose:** Core unlock form (`SessionManagementScreen`) with password input, unlock button, user switching shortcuts, and noninteractive auth hints.
- **Important symbols/config:** `mainPasswordBox` alias, `showPassword` alias, `visibleBoundary` for on-screen keyboard layout handling, `passwordResult(password)` signal, `startLogin()`.
- **Dependencies/integration:** Uses `PasswordSync` singleton binding, `authenticator` state, root signals (`clearPassword`, `notificationRepeated`), and `RejectPasswordAnimation`.
- **Risks/study notes:**  
  - Focus choreography intentionally works around Qt bug (`QTBUG-55460`).  
  - Password persistence via singleton is convenient but sensitive; verify lifecycle/clearing paths (`clearPassword`, grace lock).  
  - Left/right key handling overloads navigation only when password is empty.

## `MediaControls.qml`
- **Purpose:** Optional lock-screen media widget using MPRIS multiplexer; displays track metadata/art and transport controls.
- **Important symbols/config:** `Repeater` over `Mpris.MultiplexerModel`, dynamic title/artist fallback text, play/pause/next/previous button enablement from model capabilities.
- **Dependencies/integration:** Depends on `org.kde.plasma.private.mpris`; expects ambient `fadeoutTimer` ID in outer context (stops lockscreen UI fade when controls are used).
- **Risks/study notes:** Hidden cross-component dependency on `fadeoutTimer` makes this component less standalone and easier to break during refactors.

## `NoPasswordUnlock.qml`
- **Purpose:** Alternate unlock UI path when authenticator indicates no password prompt is needed.
- **Important symbols/config:** Single focused `Unlock` button triggering `Qt.quit()`, Enter/Return key bindings.
- **Dependencies/integration:** Reuses `SessionManagementScreen`; selected from `LockScreenUi` on auth success without prompt (`authenticator.hadPrompt == false` path).
- **Risks/study notes:** Very small surface; correctness depends on caller deciding this mode only when safe.

## `PasswordSync.qml`
- **Purpose:** Singleton `QtObject` holding a shared `password` property.
- **Important symbols/config:** `pragma Singleton`, `property string password`.
- **Dependencies/integration:** Bound in `MainBlock` (`PasswordField.text` <-> `PasswordSync.password`) to preserve/restore typed text across UI transitions/components.
- **Risks/study notes:** Centralized password string in-memory; review clearing semantics and scope lifetime for security hygiene.

## `config.qml`
- **Purpose:** KCM config UI for lock-screen options (clock visibility mode + media controls toggle).
- **Important symbols/config:** `cfg_alwaysShowClock`, `cfg_hideClockWhenIdle`, `cfg_showMediaControls` alias; radio trio models a pseudo-enum; `KCM.SettingHighlighter` tracks modified values.
- **Dependencies/integration:** Kirigami form layout + Qt Quick Controls, wired to KConfig keys via `cfg_*` convention.
- **Risks/study notes:** `cfg_showMediaControlsDefault` is `false` here, but `config.xml` default is `true` (mismatch risk in reset/highlight/default UX).

## `config.xml`
- **Purpose:** KConfigXT schema for lock-screen settings persisted under `General`.
- **Important symbols/config:** `alwaysShowClock` (default `true`), `hideClockWhenIdle` (default `false`), `showMediaControls` (default `true`).
- **Dependencies/integration:** Backing schema for QML config UI and runtime `config.*` values.
- **Risks/study notes:** Default for `showMediaControls` conflicts with `config.qml` local default constant; likely source of confusing “changed” highlighting or reset behavior.

## `qmldir`
- **Purpose:** Registers `PasswordSync.qml` as QML singleton type.
- **Important symbols/config:** `singleton PasswordSync 1.0 PasswordSync.qml`.
- **Dependencies/integration:** Required for `PasswordSync` imports/resolution in lockscreen QML.
- **Risks/study notes:** Version/name must remain consistent with import usage; small but packaging-critical file.

