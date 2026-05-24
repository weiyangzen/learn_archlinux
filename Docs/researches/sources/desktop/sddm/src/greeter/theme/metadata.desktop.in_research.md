# Research: sources/desktop/sddm/src/greeter/theme/metadata.desktop.in

Source group: `group-017539-f2725097812f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/sddm/src/greeter/theme/LICENSE`
- **Purpose:** Full legal text for **Creative Commons Attribution-ShareAlike 3.0 Unported**.
- **Important terms:** Attribution required, adaptations must remain share-alike compatible, no additional restrictions/DRM, warranty/liability disclaimers, automatic termination on breach.
- **Dependencies:** Legal dependency for redistribution/packaging; referenced indirectly by theme metadata (`License=CC-BY-SA`).
- **Integration role:** Governs how theme assets can be copied/modified/distributed.
- **Risks/study notes:** Check license alignment with per-file headers (some QML files include permissive code header text), and ensure attribution chain is preserved in downstream packages.

### `sources/desktop/sddm/src/greeter/theme/Main.qml`
- **Purpose:** Main SDDM greeter UI and interaction logic (user selection, password entry, session/layout selection, reboot/shutdown actions, messages).
- **Important symbols/config:**  
  `sessionIndex`, `TextConstants`, `Connections { target: sddm }`, `onLoginFailed`, `onInformationMessage`, `Background.source`, `ListView` (`model: userModel`, `currentIndex: userModel.lastIndex`), `ComboBox` (`model: sessionModel`), `LayoutBox` (`keyboard.layouts`), `btnReboot`/`btnShutdown`, `__sddm_errors`.
- **Dependencies:** `QtQuick 2.0`, `SddmComponents 2.0`, runtime globals (`sddm`, `userModel`, `sessionModel`, `keyboard`, `config`, `__sddm_errors`), and theme assets via `qrc:///theme/...`.
- **Integration role:** Entry script declared by metadata (`MainScript=Main.qml`); orchestrates all theme components and SDDM actions (`login`, `reboot`, `powerOff`).
- **Risks/study notes:** Hardcoded base size (`1024x768`) and fixed split layout may scale poorly; `onLoginSucceeded` is empty; background fallback uses `config.defaultBackground` while this repo’s `theme.conf` defines `background`, so key naming/behavior should be verified in actual SDDM config plumbing.

### `sources/desktop/sddm/src/greeter/theme/README`
- **Purpose:** Human-readable provenance note for theme inspiration and bundled assets.
- **Important content:** Mentions Maui mockup inspiration, wallpaper source/author, GeosansLight font source/author, and that QML files carry license headers.
- **Dependencies:** External URLs and attribution references.
- **Integration role:** Documentation for maintainers/packagers, especially attribution context.
- **Risks/study notes:** URLs are old/plain HTTP and may be stale; provenance is informational here, not enforceable metadata.

### `sources/desktop/sddm/src/greeter/theme/angle-down.png`
- **Purpose:** Dropdown arrow icon (used by session/layout controls).
- **Important symbols/config:** PNG, 32×32 RGBA (from IHDR).
- **Dependencies:** Referenced in `Main.qml` as `qrc:///theme/angle-down.png`.
- **Integration role:** Visual affordance for `ComboBox`/`LayoutBox`.
- **Risks/study notes:** Raster icon only; may blur on high-DPI scaling compared with vector assets.

### `sources/desktop/sddm/src/greeter/theme/angle-left.png`
- **Purpose:** Left navigation arrow for cycling users.
- **Important symbols/config:** PNG, 32×32 RGBA.
- **Dependencies:** Referenced by `prevUser` button in `Main.qml`.
- **Integration role:** User carousel navigation.
- **Risks/study notes:** Same raster scaling concern; ensure contrast against varying backgrounds.

### `sources/desktop/sddm/src/greeter/theme/angle-right.png`
- **Purpose:** Right navigation arrow for cycling users.
- **Important symbols/config:** PNG, 32×32 RGBA.
- **Dependencies:** Referenced by `nextUser` button in `Main.qml`.
- **Integration role:** Complements left arrow for user navigation.
- **Risks/study notes:** Same raster/high-DPI and contrast considerations.

### `sources/desktop/sddm/src/greeter/theme/maui.jpg`
- **Purpose:** Theme screenshot/preview image.
- **Important symbols/config:** JPEG appears to be 1920×1080 (from SOF markers).
- **Dependencies:** Referenced in metadata as `Screenshot=maui.jpg`.
- **Integration role:** Displayed by theme selectors/tools, not core login interaction logic.
- **Risks/study notes:** Binary blob only in this view; cannot assess visual quality/licensing marks beyond README attribution.

### `sources/desktop/sddm/src/greeter/theme/metadata.desktop.in`
- **Purpose:** Theme manifest template consumed by SDDM packaging/runtime discovery.
- **Important symbols/config:**  
  `Name=Maui`, `Type=sddm-theme`, `Theme-Id=maui`, `Theme-API=2.0`, `MainScript=Main.qml`, `ConfigFile=theme.conf`, `TranslationsDirectory=translations`, `Screenshot=maui.jpg`, `License=CC-BY-SA`, `QtVersion=@QT_MAJOR_VERSION@`.
- **Dependencies:** Build-time substitution for `@QT_MAJOR_VERSION@`; runtime expects referenced files to exist.
- **Integration role:** Primary registration and compatibility descriptor for the theme.
- **Risks/study notes:** If template substitution is skipped, `QtVersion` may be invalid; license string is broad (`CC-BY-SA`) while `LICENSE` is specifically 3.0.

### `sources/desktop/sddm/src/greeter/theme/reboot.png`
- **Purpose:** Reboot action icon.
- **Important symbols/config:** PNG, 32×32 RGBA.
- **Dependencies:** Used by `btnReboot` in `Main.qml` when `sddm.canReboot` is true.
- **Integration role:** Power action affordance.
- **Risks/study notes:** Visual consistency and accessibility depend on icon/background contrast.

### `sources/desktop/sddm/src/greeter/theme/shutdown.png`
- **Purpose:** Power-off action icon.
- **Important symbols/config:** PNG, 32×32 RGBA.
- **Dependencies:** Used by `btnShutdown` in `Main.qml` when `sddm.canPowerOff` is true.
- **Integration role:** Power action affordance.
- **Risks/study notes:** Same raster/high-DPI and contrast concerns as other PNG controls.

### `sources/desktop/sddm/src/greeter/theme/theme.conf`
- **Purpose:** Theme configuration file.
- **Important symbols/config:** `[General] background=qrc:/theme/background.png`.
- **Dependencies:** Exposed to QML via SDDM `config` object; intended to provide default background path.
- **Integration role:** Configurable parameter source for theme behavior.
- **Risks/study notes:** `Main.qml` hardcodes background first and only falls back to `config.defaultBackground`; verify expected key mapping between `background` and `defaultBackground` in the actual SDDM theme config loader.

