# Research: sources/desktop/plasma-desktop/sddm-theme/KeyboardButton.qml

Source group: `group-012394-8e6503b32d54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [Background.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/sddm-theme/Background.qml)
- Purpose: Encapsulates greeter background rendering, switching between solid color and image modes.
- Important symbols/configuration: `sceneBackgroundType`, aliases `sceneBackgroundColor` and `sceneBackgroundImage`; two explicit `State`s (`imageBackground`, `colorBackground`) toggle visibility.
- Dependencies: `QtQuick` primitives (`FocusScope`, `Rectangle`, `Image`, `State`, `PropertyChanges`).
- Integration role: Used by top-level UI to render per-screen background instances from `screenModel` and `config`.
- Risks: `sceneBackgroundType` is stringly-typed (`"image"`), so unexpected values silently fall back to color state.
- Study notes: `Image.PreserveAspectCrop` + `sourceSize` bound to parent dimensions indicates intentional full-bleed wallpaper behavior.

### [KeyboardButton.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/sddm-theme/KeyboardButton.qml)
- Purpose: Footer toolbutton for switching keyboard layouts.
- Important symbols/configuration: `currentIndex` mirrors `keyboard.currentLayout`; label uses `keyboard.layouts[currentIndex]?.longName`; menu model is lazily built/sorted on first open.
- Dependencies: `QtQuick`, `org.kde.plasma.components`, `org.kde.kirigami`; runtime `keyboard` object from greeter environment.
- Integration role: Emits `keyboardLayoutChanged()` so parent can restore password-field focus after selection.
- Risks: Menu model is initialized once from a sorted copy; if available layouts change later, menu may become stale.
- Study notes: `visible: keyboard.layouts.length > 1` avoids useless control when only one layout exists.

### [Login.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/sddm-theme/Login.qml)
- Purpose: Core login form block (username/password inputs, submit button, focus handling, login request signal).
- Important symbols/configuration: `showUsernamePrompt`, `lastUserName`, `loginScreenUiVisible`, `visibleBoundary`; `startLogin()` disables UI and emits `loginRequest(username,password)`.
- Dependencies: `org.kde.breeze.components` (`SessionManagementScreen`), `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`, Plasma/Kirigami modules, `sddm` and user-list objects provided by parent.
- Integration role: Instantiated by `Main.qml` for both user-list and manual-username flows; parent handles actual `sddm.login(...)`.
- Risks: Heavy focus-state coupling (`forceActiveFocus`, keyboard escape/arrow behavior) can regress accessibility/keyboard UX if surrounding structure changes.
- Study notes: Contains explicit workaround for `QTBUG-55460` by moving focus before login request.

### [Main.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/sddm-theme/Main.qml)
- Purpose: Root SDDM Breeze greeter composition and orchestration (background, login stack, footer controls, keyboard/session/power actions, notifications, animations).
- Important symbols/configuration: `softwareRendering`, `notificationMessage`, `loginScreenRoot.uiVisible/blockUI`, fade-out timer (60s), `mainStack` transitions, `Connections` to `sddm` for login success/failure.
- Dependencies: QtQuick/Layouts/QQC2, `Qt5Compat.GraphicalEffects`, Plasma/Kirigami, Breeze components, keyboard indicator plugin, many sibling QML components (`Background`, `Login`, `KeyboardButton`, `SessionButton`, etc.).
- Integration role: `MainScript` entrypoint from theme metadata; consumes `config`, `screenModel`, `userModel`, and `sddm` runtime APIs from SDDM.
- Risks: Extensive state/animation/focus interactions; subtle regressions possible around UI auto-hide, virtual keyboard focus retention, and stack transitions.
- Study notes: Includes compatibility workarounds for known SDDM/Qt issues (focus activation timer, hover propagation comments, software-rendering shadow fallback).

### [Messages.sh](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/sddm-theme/Messages.sh)
- Purpose: Translation extraction helper for QML strings.
- Important symbols/configuration: `$XGETTEXT \`find . -name \*.qml\` -L Java -o $podir/plasma-desktop-sddm-theme.pot`.
- Dependencies: Shell, `find`, `xgettext` wrapper provided by KDE l10n tooling.
- Integration role: Generates POT catalog for strings using `i18n*` calls in theme QML.
- Risks: Relies on backticks and unquoted glob command substitution; unusual filenames with spaces could break extraction.
- Study notes: `-L Java` reflects historical extraction mode for QML/JS-like syntax.

### [SessionButton.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/sddm-theme/SessionButton.qml)
- Purpose: Footer toolbutton for selecting desktop session.
- Important symbols/configuration: `currentIndex` initialized from `sessionModel.lastIndex`; menu entries from `sessionModel`; `sessionChanged()` emitted on selection.
- Dependencies: `QtQuick`, Plasma components, Kirigami themeing, runtime `sessionModel`.
- Integration role: Parent uses `sessionButton.currentIndex` during `sddm.login(username, password, sessionIndex)`.
- Risks: Label uses `instantiator.objectAt(currentIndex).text`; invalid index timing could cause null access risk depending on instantiation order.
- Study notes: Visibility tied to `menu.count > 1`, preventing session picker when only one session exists.

### [default-logo.svg](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/sddm-theme/default-logo.svg)
- Purpose: Default Breeze logo asset shown on greeter when logo display is enabled.
- Important symbols/configuration: Large fixed `viewBox` (`0 0 4626 1044`), white path fills.
- Dependencies: SVG rendering support in Qt `Image`.
- Integration role: Referenced by `theme.conf.cmake` (`logo=.../default-logo.svg`) and rendered in `Main.qml` as `logo.source`.
- Risks: White-only artwork may have low contrast on light backgrounds unless backdrop/overlay ensures readability.
- Study notes: Pure vector path asset, no script/style complexity.

### [metadata.desktop](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/sddm-theme/metadata.desktop)
- Purpose: SDDM theme manifest and metadata.
- Important symbols/configuration: `MainScript=Main.qml`, `ConfigFile=theme.conf`, `Theme-Id=breeze`, `Theme-API=2.0`, `QtVersion=6`, localized `Name`/`Description`.
- Dependencies: SDDM theme loader/parser.
- Integration role: Entry point that binds runtime to this theme package and translation directory.
- Risks: Incorrect `Theme-API`/`QtVersion`/paths would prevent loading; localized metadata maintenance burden is high.
- Study notes: Declares licensing/attribution and upstream website; `Type=sddm-theme` confirms package type.

### [theme.conf.cmake](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/sddm-theme/theme.conf.cmake)
- Purpose: Template for default runtime theme configuration values.
- Important symbols/configuration: `showlogo`, `showClock`, `type` (`image`), `color`, `fontSize`, `logo` and `background` install-path variables, `needsFullUserModel=false`.
- Dependencies: CMake variable substitution (`${KDE_INSTALL_FULL_*}`) at install/configure time.
- Integration role: Supplies `config.*` values consumed heavily by `Main.qml`/`Background.qml`.
- Risks: Hardcoded wallpaper path can break if asset not installed at expected location; string booleans (`"true"`/`"shown"`) require exact comparisons in QML.
- Study notes: Acts as policy defaults for visual mode and user-model behavior without changing QML logic.

