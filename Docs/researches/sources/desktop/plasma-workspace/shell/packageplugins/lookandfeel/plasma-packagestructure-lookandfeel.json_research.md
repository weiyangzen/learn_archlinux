# Research: sources/desktop/plasma-workspace/shell/packageplugins/lookandfeel/plasma-packagestructure-lookandfeel.json

Source group: `group-013144-28293ac34a5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/shell/packageplugins/lookandfeel/lookandfeel.cpp`

### Purpose
Defines a `KPackage::PackageStructure` plugin for Plasma Look-and-Feel packages (`Plasma/LookAndFeel`).  
It declares expected files/directories inside a look-and-feel package and enforces a Breeze-based fallback package.

### Important symbols / configuration
- `DEFAULT_LOOKANDFEEL`: `"org.kde.breeze.desktop"` hardcoded default/fallback plugin ID.
- `LookAndFeelPackage : KPackage::PackageStructure`
  - `initPackage(...)`
    - Sets package root: `plasma/look-and-feel/`
    - Removes generic `"mainscript"` definition.
    - Adds file/dir definitions:
      - Config-like entries: `defaults`, `layoutdefaults`, `plasmoidsetupscripts`, `colors`
      - Preview assets: `preview`, `fullscreenpreview`, `lockscreenpreview`, `splashpreview`, `windowswitcherpreview`
      - Feature submodules and entry QML:
        - `logout/Logout.qml`
        - `splash/Splash.qml`
        - `windowswitcher/WindowSwitcher.qml`
      - `layouts` dir
    - Sets initial path to Breeze default.
  - `pathChanged(...)`
    - If metadata invalid or plugin ID != default, loads default `Plasma/LookAndFeel` package and sets it as fallback.
    - If current package *is* default and valid, clears fallback.
- `K_PLUGIN_CLASS_WITH_JSON(...)` exports plugin using JSON metadata file.

### Dependencies
- KDE Frameworks KPackage:
  - `KPackage::PackageStructure`
  - `KPackage::Package`
  - `KPackage::PackageLoader`
- Qt:
  - `QLatin1StringView`
  - Qt plugin/moc infrastructure (`Q_OBJECT`, generated `lookandfeel.moc`)

### Integration role
This is a package-structure plugin consumed by Plasma Shell to interpret Look-and-Feel package contents.  
It normalizes expected package layout and guarantees missing assets/scripts can resolve via Breeze fallback.

### Risks / edge cases
- Hardcoded default ID couples behavior to Breeze package availability.
- Fallback decision only checks metadata validity + plugin ID equality, not per-file completeness; partial packages may rely heavily on fallback implicitly.
- Multiple fixed asset/script paths mean naming/layout deviations in third-party themes can silently fail to resolve unless fallback covers them.

### Study notes
- Key behavior is split between schema declaration (`addFileDefinition`/`addDirectoryDefinition`) and runtime resilience (`pathChanged` fallback).
- The community wiki link in comments indicates package format contract source; useful for cross-checking expected contents when auditing themes.


## FILE: `sources/desktop/plasma-workspace/shell/packageplugins/lookandfeel/plasma-packagestructure-lookandfeel.json`

### Purpose
Provides plugin metadata binding this package-structure implementation to KPackage and Plasma Shell.

### Important symbols / configuration
- `"KPackageStructure": "Plasma/LookAndFeel"`
  - Registers the structure type name used by loader calls.
- `"X-KDE-ParentApp": "org.kde.plasmashell"`
  - Scopes/intends plugin for Plasma Shell host app.

### Dependencies
- Consumed by KDE plugin system (`K_PLUGIN_CLASS_WITH_JSON` in C++).
- Must match loader usage in code (`loadPackage("Plasma/LookAndFeel", ...)`).

### Integration role
Acts as the declarative registration bridge: without this JSON, the C++ class would not be discoverable under the expected `Plasma/LookAndFeel` type.

### Risks / edge cases
- String mismatch between JSON type and C++ loader calls would break package loading/fallback.
- Parent app scoping could affect discoverability if host ID changes.

### Study notes
- This file is minimal but critical: it defines the canonical structure key that theme packages and loader paths depend on.

