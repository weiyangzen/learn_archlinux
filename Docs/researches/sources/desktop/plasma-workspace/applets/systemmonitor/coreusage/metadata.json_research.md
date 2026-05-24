# Research: sources/desktop/plasma-workspace/applets/systemmonitor/coreusage/metadata.json

Source group: `group-012461-304da25497bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/coreusage/metadata.json`

**Purpose**
Defines KDE Plasma applet package metadata for a System Monitor widget focused on per-core CPU usage (`org.kde.plasma.systemmonitor.cpucore`), including discovery, categorization, localization strings, and runtime compatibility.

**Important Symbols / Configuration**
- `KPackageStructure: "Plasma/Applet"`: marks this as a Plasma applet package.
- `KPlugin.Id: "org.kde.plasma.systemmonitor.cpucore"`: canonical plugin identifier.
- `KPlugin.Name` / `Description`: user-facing title and summary, heavily localized.
- `KPlugin.Category: "System Information"` and `Icon: "ksysguardd"`: UI catalog + icon mapping.
- `KPlugin.FormFactors: ["desktop"]`: constrained to desktop form factor.
- `EnabledByDefault: true`: eligible for default availability.
- `License: "GPL-2.0+"`, `Authors`, `BugReportUrl`, `Website`: governance and support metadata.
- `X-Plasma-API-Minimum-Version: "6.0"`: requires Plasma 6+ API.
- `X-Plasma-Provides: ["org.kde.plasma.systemmonitor"]`: capability/provider tagging.
- `X-Plasma-RootPath: "org.kde.plasma.systemmonitor"`: shared root path (likely for common System Monitor applet resources).

**Dependencies**
- KDE Plasma plugin infrastructure (`KPackage`, `KPlugin` metadata contract).
- Plasma 6 runtime/API compatibility due to minimum version gate.
- System Monitor applet ecosystem via `X-Plasma-Provides` and shared root path convention.

**Integration Role**
Acts as the registration/manifest layer that allows Plasma to:
- discover and load the applet,
- present correct localized labels/descriptions,
- group it under System Information,
- enforce compatibility and form-factor constraints,
- route users to bug reporting and project metadata.

**Risks**
- ID/root-path/provider mismatches would break discovery or shared-resource resolution.
- Minimum API version (`6.0`) blocks use on older Plasma versions.
- Large translation surface increases chance of stale/inconsistent localized strings.
- `EnabledByDefault: true` can expose regressions broadly if the widget has runtime issues elsewhere.

**Study Notes**
- This file is declarative only; behavior is implemented in linked code/QML under the declared root path/package.
- For deeper analysis, trace consumers of:
  - plugin ID `org.kde.plasma.systemmonitor.cpucore`,
  - provider `org.kde.plasma.systemmonitor`,
  - root path `org.kde.plasma.systemmonitor`,
  to map runtime loading and shared component reuse.

