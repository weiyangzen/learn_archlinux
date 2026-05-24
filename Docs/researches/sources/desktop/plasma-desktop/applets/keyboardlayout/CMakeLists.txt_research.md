# Research: sources/desktop/plasma-desktop/applets/keyboardlayout/CMakeLists.txt

Source group: `group-011739-e70f52d4f0bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/applets/keyboardlayout/CMakeLists.txt`
- **Purpose**: Build-definition entry for the Plasma keyboard layout applet package.
- **Important symbols/config**:
  - `plasma_add_applet(org.kde.plasma.keyboardlayout ...)` defines plugin ID and applet target.
  - `QML_SOURCES`: `qml/main.qml`, `qml/config.qml`, `qml/configGeneral.qml` are bundled into the applet.
  - `RESOURCES`: `main.xml` (KConfigXT schema) is packaged.
  - `GENERATE_APPLET_CLASS` asks build tooling to generate the applet wrapper class automatically.
- **Dependencies**: KDE/Plasma CMake macros (`plasma_add_applet`), Qt/QML packaging pipeline, and presence of referenced QML/resource files.
- **Integration role**: Connects declarative UI/config assets to Plasma plugin infrastructure under the canonical plugin ID.
- **Risks**:
  - Renaming/removing listed QML or `main.xml` without updating CMake will break build/install.
  - Plugin ID mismatch vs metadata/runtime references can cause discovery/load failures.
- **Study notes**: This file is the authoritative manifest for what ships in the applet binary/package; start here when tracing “why file X isn’t loaded.”

### `sources/desktop/plasma-desktop/applets/keyboardlayout/Messages.sh`
- **Purpose**: Translation extraction script for this applet.
- **Important symbols/config**:
  - Uses `$XGETTEXT` over files found by `find . -name \*.js -o -name \*.qml -o -name \*.cpp`.
  - Outputs POT to `$podir/plasma_applet_org.kde.plasma.keyboardlayout.pot`.
- **Dependencies**: KDE l10n tooling expects environment variables `XGETTEXT` and `podir`; relies on POSIX shell and `find`.
- **Integration role**: Feeds localization pipeline so UI strings from QML/JS/C++ are translatable.
- **Risks**:
  - `find` expression lacks grouping; in some shells/find variants precedence can be fragile if expanded later.
  - Only `.js/.qml/.cpp` are scanned; strings in other file types are ignored.
- **Study notes**: POT filename aligns with applet/plugin naming; useful for mapping translation catalogs to plugin IDs.

### `sources/desktop/plasma-desktop/applets/keyboardlayout/main.xml`
- **Purpose**: KConfigXT schema defining applet settings persisted by Plasma config system.
- **Important symbols/config**:
  - Group: `General`.
  - Entry: `displayStyle` (`Enum`) with choices `Label`, `Flag`, `LabelOverFlag`.
  - `<default>0</default>` means default is `Label` (first enum choice).
- **Dependencies**: KDE KConfigXT parser/runtime; QML config UI is expected to bind to this key.
- **Integration role**: Contract between config UI (`config*.qml`) and runtime display behavior in compact representation.
- **Risks**:
  - Enum order is semantic; reordering choices can silently remap existing user settings.
  - `kcfgfile name=""` implies default config target behavior; wrong assumptions in consumers can cause read/write confusion.
- **Study notes**: Any behavior or migration around visual mode selection should be validated against this enum’s numeric stability.

### `sources/desktop/plasma-desktop/applets/keyboardlayout/metadata.json`
- **Purpose**: Plasma plugin metadata and registration manifest for discovery, presentation, and compatibility gating.
- **Important symbols/config**:
  - `KPlugin.Name`: “Keyboard Layout”; `Description`: “Show/switch keyboard layout”; both heavily localized.
  - `EnabledByDefault: true`, `Category: "Language"`, `Icon: "input-keyboard"`.
  - `BugReportUrl` and `Website` provide maintenance/support endpoints.
  - `X-Plasma-API-Minimum-Version: "6.0"` gates compatibility to Plasma 6 API+.
  - `X-Plasma-NotificationAreaCategory: "Hardware"` affects placement/categorization in system tray contexts.
  - Plugin identity must align with build/plugin packaging (`org.kde.plasma.keyboardlayout` from CMake context).
- **Dependencies**: KDE plugin loader, Plasma metadata parser, translation catalogs for localized fields.
- **Integration role**: Primary descriptor used by Plasma to list, load, categorize, and expose the widget in UI.
- **Risks**:
  - Metadata/build ID drift can make plugin installed but not discoverable.
  - Raising minimum API version can break older Plasma environments.
  - Large localized metadata requires synchronized translation maintenance to avoid stale/inconsistent names.
- **Study notes**: This file is the quickest source for runtime compatibility and UX-facing identity; check here first when applet visibility/discovery differs across systems.

