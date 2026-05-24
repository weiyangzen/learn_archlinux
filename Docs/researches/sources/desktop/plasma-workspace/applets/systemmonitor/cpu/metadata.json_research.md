# Research: sources/desktop/plasma-workspace/applets/systemmonitor/cpu/metadata.json

Source group: `group-012463-9c6d09829905`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/cpu/metadata.json`

**Purpose**
- Declares the KDE Plasma applet package metadata for the **Total CPU Use** system monitor widget.
- Provides plugin identity, discoverability, localization strings, UI icon/category, enablement defaults, and compatibility constraints.

**Important symbols / configuration**
- `KPackageStructure: "Plasma/Applet"`: marks this as a Plasma applet package.
- `KPlugin.Id: "org.kde.plasma.systemmonitor.cpu"`: unique plugin ID used for loading/registration.
- `KPlugin.Name` / `Description` (+ many `[...]` locale variants): user-facing text and i18n catalog embedded directly in metadata.
- `KPlugin.EnabledByDefault: true`: widget is enabled for default availability.
- `KPlugin.FormFactors: ["desktop"]`: intended target form factor is desktop.
- `KPlugin.Icon: "cpu"`: icon name from Plasma/KDE icon theme.
- `KPlugin.Category: "System Information"`: groups widget in applet browser.
- `KPlugin.BugReportUrl`, `Website`, `License: "GPL-2.0+"`, `Authors`: governance/attribution fields.
- `X-Plasma-API-Minimum-Version: "6.0"`: requires Plasma API 6.0+.
- `X-Plasma-Provides: ["org.kde.plasma.systemmonitor"]`: capability/interface marker for System Monitor ecosystem.
- `X-Plasma-RootPath: "org.kde.plasma.systemmonitor"`: shared root path for implementation assets.

**Dependencies**
- Plasma shell/plugin loader that understands `KPackage` and `KPlugin` metadata.
- Plasma 6 runtime due to minimum API version.
- Shared System Monitor applet code rooted at `org.kde.plasma.systemmonitor` (implied by `X-Plasma-RootPath` and `X-Plasma-Provides`).
- KDE translation/i18n handling for localized metadata fields.

**Integration role**
- Acts as the registration contract between this CPU widget and Plasma.
- Connects this specific widget variant (`...systemmonitor.cpu`) to common system monitor infrastructure and applet discovery UI.

**Risks**
- `X-Plasma-API-Minimum-Version` can block loading on older Plasma.
- Metadata drift risk: if `Id`, `RootPath`, or provided capability diverge from actual code/layout, plugin discovery/loading may fail.
- Large embedded translation surface increases maintenance burden and possibility of inconsistent localized strings.

**Study notes**
- This file is declarative only; no metric collection logic is present here.
- To understand runtime behavior (CPU data source, refresh cadence, rendering), inspect files under the referenced root path (`org.kde.plasma.systemmonitor`) and applet implementation QML/JS/C++.

