# Research: sources/desktop/plasma-workspace/applets/systemmonitor/net/metadata.json

Source group: `group-012471-7d83268fb1c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/net/metadata.json`

### Purpose
Defines the Plasma widget package metadata for the **Network Speed** system monitor applet (`org.kde.plasma.systemmonitor.net`), including identity, discovery fields, localization strings, and compatibility constraints.

### Important symbols / configuration
- `KPackageStructure: "Plasma/Applet"`: marks this as a Plasma applet package.
- `KPlugin.Id: "org.kde.plasma.systemmonitor.net"`: unique plugin ID used by Plasma/plugin loaders.
- `KPlugin.Name` / `Description`: user-facing title and summary, heavily localized.
- `KPlugin.Category: "System Information"` and `Icon: "network-workgroup"`: UI catalog placement and icon lookup.
- `EnabledByDefault: true`: eligible for default availability in environments using this package set.
- `FormFactors: ["desktop"]`: declares desktop form-factor support only.
- `License: "GPL-2.0+"`, `Authors`, `BugReportUrl`, `Website`: governance/maintenance metadata.
- `X-Plasma-API-Minimum-Version: "6.0"`: requires Plasma API level 6+.
- `X-Plasma-Provides: ["org.kde.plasma.systemmonitor"]`: capability tag for system monitor ecosystem integration.
- `X-Plasma-RootPath: "org.kde.plasma.systemmonitor"`: points to shared root/module path used by this applet family.

### Dependencies
- KDE Plasma plugin infrastructure (`KPackage`, `KPlugin` metadata consumption).
- Plasma 6 runtime/API due to minimum version gate.
- Icon theme entry `network-workgroup` for expected visual rendering.
- Translation/i18n pipeline for the many `Name[...]` and `Description[...]` keys.

### Integration role
This file is the registration contract between the applet and Plasma shell: it enables plugin discovery, categorization, compatibility checks, localization, and linkage to shared system monitor resources via `X-Plasma-RootPath`/`X-Plasma-Provides`.

### Risks
- Metadata drift (ID/root path/provides mismatch) can break discovery or capability grouping.
- `FormFactors` limited to desktop may exclude panel/mobile contexts if those are expected later.
- Missing icon name in active theme can degrade UX (fallback icon).
- Large localized key surface increases maintenance burden and risk of stale/inconsistent translations.
- Strict `X-Plasma-API-Minimum-Version` prevents loading on older Plasma versions by design.

### Study notes
- This is declarative only; no runtime logic here. Behavior depends on corresponding QML/code under the referenced root path.
- For deeper tracing, next files to inspect are package contents resolving `org.kde.plasma.systemmonitor` root and the applet’s main entrypoint (typically `main.qml` or equivalent plugin config).

