# Research: sources/desktop/sddm/data/themes/maldives/metadata.desktop.in

Source group: `group-017524-e83d3acc8bba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/sddm/data/themes/maldives/LICENSE`
- **Purpose:** Ships the full Creative Commons Attribution-ShareAlike 3.0 Unported legal text for theme assets.
- **Important items:** Defines attribution and share-alike obligations, anti-DRM restriction, warranty disclaimer, and termination on breach.
- **Dependencies:** Legal/packaging dependency only; no runtime effect.
- **Integration role:** Compliance anchor for redistributed asset files in this theme.
- **Risks:** Metadata and per-file headers show mixed licensing signals (CC-BY-SA here vs MIT header in `Main.qml`), which can confuse downstream packagers.
- **Study notes:** Treat this as asset-license baseline unless overridden by stronger per-file headers.

### `sources/desktop/sddm/data/themes/maldives/Main.qml`
- **Purpose:** Main SDDM greeter UI for the Maldives theme (login form, session/layout selectors, power actions, clock, background handling).
- **Important symbols/configuration:**  
  `sessionIndex`, `Connections { target: sddm }` with `onLoginSucceeded/onLoginFailed/onInformationMessage`, `Background.source = config.background`, fallback to `config.defaultBackground`, input fields `name/password`, selectors `session/layoutBox`, action buttons `login/shutdown/reboot`, initial focus logic in `Component.onCompleted`.
- **Dependencies:** `import QtQuick 2.0`, `import SddmComponents 2.0`, and runtime context objects/components (`sddm`, `userModel`, `sessionModel`, `keyboard`, `config`, `TextConstants`, `Background`, `Clock`, `TextBox`, `PasswordBox`, `ComboBox`, `LayoutBox`, `Button`).
- **Integration role:** Entry script referenced by metadata (`MainScript=Main.qml`); drives all interactive auth and system-control behavior for this theme.
- **Risks:** Hardcoded sizing/fonts (`640x480`, `"Oxygen"`), simple error coloring only, and potential missing-background reliance on `config.defaultBackground` can cause degraded UX on some setups.
- **Study notes:** Good example of classic SDDM QtQuick2 theme structure plus fallback image strategy and keyboard tab-order wiring.

### `sources/desktop/sddm/data/themes/maldives/README`
- **Purpose:** Human-readable provenance and licensing notes for bundled assets.
- **Important items:** Source attributions for icons, rectangle image, wallpaper, font, warning icon; states QML files have license headers.
- **Dependencies:** Documentation-only; informs legal/compliance and maintenance.
- **Integration role:** Explains why multiple external assets/licenses exist in the theme.
- **Risks:** Mentions `background.png`, while `theme.conf` uses `background.jpg`; possible historical rename/drift.
- **Study notes:** Use this file when auditing third-party asset origins and confirming attribution requirements.

### `sources/desktop/sddm/data/themes/maldives/angle-down.png`
- **Purpose:** Dropdown arrow icon image.
- **Important symbols/configuration:** Referenced in QML via `arrowIcon: Qt.resolvedUrl("angle-down.png")` for session/layout combo boxes.
- **Dependencies:** PNG asset consumed by `ComboBox`/`LayoutBox`.
- **Integration role:** Visual affordance for selector controls.
- **Risks:** Binary-only here; no vector/scaling metadata visible, so high-DPI quality depends on raster resolution.
- **Study notes:** Keep filename stable; QML references are literal.

### `sources/desktop/sddm/data/themes/maldives/maldives.jpg`
- **Purpose:** Theme screenshot image (not the runtime background in provided config).
- **Important symbols/configuration:** Linked by metadata key `Screenshot=maldives.jpg`.
- **Dependencies:** Consumed by theme discovery UIs/package browsers.
- **Integration role:** Preview/marketing asset for the theme.
- **Risks:** Binary dump only; actual dimensions/quality not human-inspected here.
- **Study notes:** Distinct from runtime wallpaper unless separately referenced.

### `sources/desktop/sddm/data/themes/maldives/metadata.desktop.in`
- **Purpose:** SDDM theme manifest template.
- **Important symbols/configuration:**  
  `Name`, `Description`, `Author`, `License`, `Type=sddm-theme`, `Version`, `Screenshot`, `MainScript=Main.qml`, `ConfigFile=theme.conf`, `TranslationsDirectory`, `Theme-Id`, `Theme-API=2.0`, `QtVersion=@QT_MAJOR_VERSION@`.
- **Dependencies:** Parsed by SDDM/theme tooling; `@QT_MAJOR_VERSION@` expects build-time substitution.
- **Integration role:** Declares entrypoints and metadata required to load/display the theme.
- **Risks:** `License=CC-BY-SA` may underrepresent mixed licensing (code header differs); template token must be substituted correctly during build/install.
- **Study notes:** This file is the authoritative wiring between SDDM and theme assets/scripts.

### `sources/desktop/sddm/data/themes/maldives/rectangle.png`
- **Purpose:** Decorative panel background behind login controls.
- **Important symbols/configuration:** Loaded in `Main.qml` as `source: Qt.resolvedUrl("rectangle.png")` in centered `Image`.
- **Dependencies:** PNG raster asset used by the main layout container.
- **Integration role:** Defines the visual frame for form content.
- **Risks:** Raster scaling artifacts possible on uncommon DPIs/aspect ratios.
- **Study notes:** Layout uses `Math.max(...)` sizing around this asset, so image dimensions affect composition.

### `sources/desktop/sddm/data/themes/maldives/theme.conf`
- **Purpose:** Theme runtime configuration.
- **Important symbols/configuration:** `[General] background=background.jpg`.
- **Dependencies:** Read via QML `config.background`; fallback path handled in `Main.qml` via `config.defaultBackground`.
- **Integration role:** Externalizes wallpaper choice without editing QML.
- **Risks:** If `background.jpg` is missing/renamed, runtime depends entirely on fallback behavior.
- **Study notes:** Minimal config surface; likely intended for user/admin override at deploy time.

