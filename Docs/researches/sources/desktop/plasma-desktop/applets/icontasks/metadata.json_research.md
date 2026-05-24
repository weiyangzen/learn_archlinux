# Research: sources/desktop/plasma-desktop/applets/icontasks/metadata.json

Source group: `group-011738-d09c4c7d3357`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/applets/icontasks/metadata.json`

**Purpose**
- Declares the KDE Plasma applet package metadata for `org.kde.plasma.icontasks` (Icons-Only Task Manager).
- Defines how Plasma discovers, categorizes, localizes, and loads this widget.

**Important Symbols / Configuration**
- `KPackageStructure: "Plasma/Applet"`: marks this as a Plasma applet package.
- `KPlugin.Id: "org.kde.plasma.icontasks"`: unique plugin identifier used by Plasma/plugin infrastructure.
- `KPlugin.Name` / `Description` (+ many `[...]` locale variants): user-facing i18n strings.
- `EnabledByDefault: true`: applet is available by default in relevant Plasma setups.
- `Category: "Windows and Tasks"` + `Icon`: controls UI grouping/presentation in widget picker.
- `BugReportUrl`, `Website`, `License`, `Authors`: governance/maintenance metadata.
- `X-Plasma-API-Minimum-Version: "6.0"`: requires Plasma 6+ API level.
- `X-Plasma-Provides: ["org.kde.plasma.multitasking"]`: capability tag for task-management role.
- `X-Plasma-RootPath: "org.kde.plasma.taskmanager"`: points to shared taskmanager implementation root.

**Dependencies**
- Runtime dependency on Plasma shell/plugin loader and KPackage metadata handling.
- Semantic dependency on Plasma 6 API compatibility (`X-Plasma-API-Minimum-Version`).
- Functional dependency on code/assets under `org.kde.plasma.taskmanager` root path.

**Integration Role**
- Acts as the registration and compatibility contract between this widget package and Plasma.
- Exposes this specific variant (“icons-only”) while reusing common taskmanager code via root path indirection.
- Provides discoverability and locale coverage for end users in widget selection UI.

**Risks**
- ID/root-path mismatch would cause load failures or wrong component wiring.
- API minimum version drift can silently hide the widget on older shells.
- Large i18n metadata surface increases maintenance risk (stale or inconsistent translations).
- Capability tag (`X-Plasma-Provides`) changes may affect feature-based discovery/integration.

**Study Notes**
- Treat this file as declarative contract, not behavior logic; pair with the referenced `org.kde.plasma.taskmanager` sources for actual functionality.
- For debugging “widget not visible/loadable” issues, validate `Id`, `KPackageStructure`, API minimum version, and root path first.
- For packaging/release work, verify metadata fields (license, bug URL, website, translations) are synchronized with project policy.

