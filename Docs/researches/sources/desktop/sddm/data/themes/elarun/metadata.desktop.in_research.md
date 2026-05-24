# Research: sources/desktop/sddm/data/themes/elarun/metadata.desktop.in

Source group: `group-017522-6a08d704131b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/sddm/data/themes/elarun/Main.qml`
- **Purpose**: Main SDDM greeter UI for the Elarun theme (login form, session/layout selectors, power controls, clock, background handling).
- **Important symbols/config**:
  - Imports: `QtQuick 2.0`, `SddmComponents 2.0`.
  - SDDM integration objects/signals: `sddm`, `userModel`, `sessionModel`, `keyboard`, `config`.
  - `property int sessionIndex: session.index` feeds selected session into `sddm.login(...)`.
  - `Connections` resets password on `onLoginFailed`; success/info handlers are empty.
  - Background uses `config.background`; fallback to `config.defaultBackground` on image load error.
  - `Component.onCompleted` focuses username or password depending on `userModel.lastUser`.
- **Dependencies**:
  - External components/assets not defined here: `Background`, `TextBox`, `PasswordBox`, `ImageButton`, `ComboBox`, `LayoutBox`, `TextConstants`, plus many images under `images/`.
- **Integration role**:
  - Entry script declared by metadata (`MainScript=Main.qml`), drives all user interaction in greeter.
  - Uses SDDM API methods: `login`, `powerOff`, `reboot`, `suspend`, `hibernate`.
- **Risks/limitations**:
  - `Timer` updates clock every `100ms` (very frequent for minute-level UI text).
  - Minimal error UX: failed login only clears password; no visible feedback string.
  - Assumes `config.defaultBackground` exists; `theme.conf` only defines `background`.
  - Hardcoded pixel sizes/layout may scale poorly on HiDPI/small screens.
- **Study notes**:
  - Keyboard traversal is explicitly wired (`KeyNavigation.*`) into a cycle.
  - RTL support is enabled globally via `LayoutMirroring`.

## `sources/desktop/sddm/data/themes/elarun/README`
- **Purpose**: Provenance/licensing note for theme port.
- **Important symbols/config**:
  - States this is a KDM Elarun theme port to SDDM.
  - Credits original authors and background-image author.
- **Dependencies**:
  - Human documentation only; no runtime dependency.
- **Integration role**:
  - Context for maintainers/packagers (origin and attribution).
- **Risks/limitations**:
  - Mentions mixed licenses (LGPLv3 for backgrounds, GPL for original theme) while code header in `Main.qml` is MIT and metadata says GPL; licensing interpretation may need cleanup.
- **Study notes**:
  - Explicitly says not all original functionality was ported.

## `sources/desktop/sddm/data/themes/elarun/angle-down.png`
- **Purpose**: Arrow icon used by dropdown controls.
- **Important symbols/config**:
  - Referenced in `Main.qml` as `arrowIcon: Qt.resolvedUrl("angle-down.png")` for `ComboBox` and `LayoutBox`.
- **Dependencies**:
  - Loaded by QML image handling.
- **Integration role**:
  - Visual affordance for session/layout selectors.
- **Risks/limitations**:
  - Binary file in manifest view; no semantic metadata beyond PNG bytes.
- **Study notes**:
  - Present at theme root, matching `Qt.resolvedUrl("angle-down.png")` usage.

## `sources/desktop/sddm/data/themes/elarun/elarun.jpg`
- **Purpose**: Theme screenshot asset.
- **Important symbols/config**:
  - Referenced by metadata: `Screenshot=elarun.jpg`.
- **Dependencies**:
  - Used by theme browsers/config tools, not by `Main.qml` runtime flow shown here.
- **Integration role**:
  - Preview image for theme selection/packaging UX.
- **Risks/limitations**:
  - Binary JPEG; content not reviewable from this dump.
- **Study notes**:
  - Not the active greeter background source (that comes from `theme.conf` + `Main.qml`).

## `sources/desktop/sddm/data/themes/elarun/metadata.desktop.in`
- **Purpose**: SDDM theme manifest template.
- **Important symbols/config**:
  - `Type=sddm-theme`, `MainScript=Main.qml`, `ConfigFile=theme.conf`, `Theme-API=2.0`.
  - Declares localized `Name[...]` variants.
  - `TranslationsDirectory=translations`.
  - Build-time token: `QtVersion=@QT_MAJOR_VERSION@`.
- **Dependencies**:
  - Consumed by SDDM theme loader/build system.
- **Integration role**:
  - Registers theme identity, entry points, compatibility, and preview (`Screenshot=elarun.jpg`).
- **Risks/limitations**:
  - Description is static and includes escaped `\n`; rendering depends on parser behavior.
  - License field (`GPL`) may need reconciliation with mixed notices elsewhere.
- **Study notes**:
  - `Theme-Id=elarun` is the stable identifier used by config/selection tools.

## `sources/desktop/sddm/data/themes/elarun/theme.conf`
- **Purpose**: Runtime theme configuration values.
- **Important symbols/config**:
  - `[General]`
  - `background=images/background.png`
- **Dependencies**:
  - Read through `config.background` in `Main.qml`.
- **Integration role**:
  - Separates background selection from hardcoded QML.
- **Risks/limitations**:
  - No `defaultBackground` key even though QML fallback checks `config.defaultBackground`.
- **Study notes**:
  - Simple minimal config; good extension point for additional customizable keys.

