# Research: sources/desktop/sddm/data/themes/maya/metadata.desktop.in

Source group: `group-017525-ebb2fa8e7c23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/sddm/data/themes/maya/.gitattributes`
- **Purpose**: Enforces repository-level file handling for this theme subtree.
- **Important configuration**: `*.qml`, `*.desktop`, `*.svg` forced to `text eol=lf`; `*.ttf`, `*.png` marked `binary`.
- **Dependencies**: Relies on Git attribute processing only.
- **Integration role**: Prevents cross-platform EOL churn in theme source files and avoids corrupting binary assets during diffs/merges.
- **Risks**: If contributors add new asset types (e.g., `.jpg`, `.woff`), they are not explicitly covered.
- **Study notes**: Good baseline for packaging reproducibility; verify top-level repo `.gitattributes` does not conflict.

### FILE: `sources/desktop/sddm/data/themes/maya/LICENSE`
- **Purpose**: Declares licensing split by asset category.
- **Important symbols/configuration**:
  - QML files: MIT.
  - Material icons: CC-BY 4.0.
  - Open Sans Condensed font: Apache-2.0.
- **Dependencies**: Upstream icon and font license terms/attribution requirements.
- **Integration role**: Defines redistribution/compliance obligations for downstream packagers.
- **Risks**: Potential mismatch with `metadata.desktop.in` (`License=CC-BY-SA`) creates ambiguity.
- **Study notes**: License metadata should likely be harmonized across files for distro/legal tooling.

### FILE: `sources/desktop/sddm/data/themes/maya/Main.qml`
- **Purpose**: Main SDDM greeter UI and behavior for the `maya` theme.
- **Important symbols/configuration**:
  - Root `Rectangle` with color token properties sourced from `config.*` and defaults.
  - Layout scale constants: `spUnit`, padding, font sizes.
  - `Connections { target: sddm }` handlers: `onLoginSucceeded`, `onLoginFailed`, `onInformationMessage`.
  - Custom signal `tryLogin()` calling `sddm.login(maya_username.text, maya_password.text, maya_session.index)`.
  - Uses `screenModel` repeater for per-screen background.
  - Loads font via `FontLoader` (`fonts/OpenSans_CondLight.ttf`).
  - Uses custom components from `./components`: `SpClock`, `LayoutBox`, `ComboBox`, `SpButton`, `TextBox`, `PasswordBox`, `Button`, `TextConstants`.
  - Keyboard/session integration via `keyboard.layouts`, `sessionModel`, and key navigation graph.
  - Includes busy indicator animation and prompt success/failure animations.
- **Dependencies**:
  - QML modules: `QtQuick 2.0`, `SddmComponents 2.0`.
  - SDDM runtime objects: `sddm`, `screenModel`, `sessionModel`, `keyboard`, `config`.
  - Theme-local assets: icons, font, translations (`TextConstants` likely backed by translations directory).
- **Integration role**: Central executable UI script referenced by metadata (`MainScript=Main.qml`); binds user interaction to SDDM auth/session/power APIs.
- **Risks**:
  - `onInformationMessage` colors message as failure; informational states may be visually misclassified.
  - Hard-coded geometry (`6 * spUnit`, fixed bars) may scale poorly on unusual DPI/aspect ratios.
  - `warningText` is defined but not used in this file.
  - Login/password handling is UI-only; correctness depends on SDDM API behavior not visible here.
- **Study notes**: Next useful pass is component-level review in `./components` to confirm accessibility, focus order correctness, and translation key coverage.

### FILE: `sources/desktop/sddm/data/themes/maya/README`
- **Purpose**: Human-readable rationale and provenance for the theme.
- **Important symbols/configuration**: Explains translation-testing motivation; material-style intent; icon/font sources.
- **Dependencies**: References Google Material Icons and Font Squirrel.
- **Integration role**: Context for maintainers; not runtime-loaded.
- **Risks**: Informal wording and older links may drift; not authoritative for licensing details vs dedicated LICENSE file.
- **Study notes**: Useful for intent validation when evaluating whether UI strings should come from SDDM translation set.

### FILE: `sources/desktop/sddm/data/themes/maya/metadata.desktop.in`
- **Purpose**: Theme metadata template consumed by SDDM/distribution build.
- **Important symbols/configuration**:
  - Core identity: `Name`, `Description`, `Theme-Id`, `Version`, `Author`.
  - Runtime pointers: `MainScript=Main.qml`, `ConfigFile=theme.conf`, `TranslationsDirectory=translations`, `Theme-API=2.0`.
  - Build-time token: `QtVersion=@QT_MAJOR_VERSION@`.
- **Dependencies**: SDDM theme loader and build system substitution for `@QT_MAJOR_VERSION@`.
- **Integration role**: Entry point for theme discovery/registration and runtime wiring.
- **Risks**:
  - `License=CC-BY-SA` appears inconsistent with `LICENSE` file’s mixed-license declaration.
  - Stale metadata fields (e.g., screenshot path, website/email) can affect catalog quality but not core runtime.
- **Study notes**: Confirm how SDDM/package tooling interprets `License`; mismatch may break compliance automation.

### FILE: `sources/desktop/sddm/data/themes/maya/theme.conf`
- **Purpose**: User/admin override surface for color palette values.
- **Important symbols/configuration**: `[General]` keys mirror `Main.qml` color properties (`primary*`, `accent*`, text/status/power colors); empty values mean fallback defaults in QML.
- **Dependencies**: Loaded through SDDM `config` object accessed in `Main.qml`.
- **Integration role**: Decouples look-and-feel customization from code changes.
- **Risks**:
  - No validation schema here; invalid color strings could cause runtime rendering issues.
  - Some keys may be underused (`warningText` currently appears unused in `Main.qml`).
- **Study notes**: Good candidate for documenting expected color format (`#RRGGBB`/`#AARRGGBB`) and mapping each key to visible UI regions.

