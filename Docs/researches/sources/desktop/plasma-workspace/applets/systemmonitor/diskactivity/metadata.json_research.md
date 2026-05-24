# Research: sources/desktop/plasma-workspace/applets/systemmonitor/diskactivity/metadata.json

Source group: `group-012465-5a63c1a5fbdc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/diskactivity/metadata.json`

### Purpose
Declares the KDE Plasma applet package metadata for the **Hard Disk Activity** system monitor widget (identity, UI text, compatibility, placement, licensing, and discovery attributes).

### Important Symbols / Configuration
- `KPackageStructure: "Plasma/Applet"`: marks this as a Plasma applet package.
- `KPlugin.Id: "org.kde.plasma.systemmonitor.diskactivity"`: canonical plugin ID used for lookup/loading.
- `KPlugin.Name`, `Description`, `Authors`: user-visible metadata with extensive i18n translations.
- `KPlugin.Category: "System Information"` and `Icon: "drive-harddisk"`: catalog grouping and icon theme key.
- `EnabledByDefault: true`: widget is available by default.
- `FormFactors: ["desktop"]`: targeted at desktop shell form factor.
- `License: "GPL-2.0+"`, `Website`, `BugReportUrl`: legal/support metadata.
- `X-Plasma-API-Minimum-Version: "6.0"`: requires Plasma 6 API baseline.
- `X-Plasma-Provides: ["org.kde.plasma.systemmonitor"]` and `X-Plasma-RootPath: "org.kde.plasma.systemmonitor"`: associates this applet with the system monitor provider/root namespace.

### Dependencies
- Plasma package/plugin loader expecting `KPackageStructure` + `KPlugin` schema.
- Plasma 6+ runtime due to minimum API version.
- KDE translation/i18n infrastructure for localized `Name`/`Description` entries.
- Icon theme providing `drive-harddisk`.

### Integration Role
Acts as the registration/manifest layer so Plasma can discover and present this disk-activity widget within the system monitor applet family and desktop widget catalogs.

### Risks
- Metadata drift: ID/root/provides mismatch can break discovery or grouping.
- Compatibility risk if deployed on Plasma < 6.0.
- Localization maintenance burden: large translation surface can become inconsistent/stale.
- Default-enabled behavior may expose under-tested UI paths broadly if implementation changes elsewhere.

### Study Notes
- Next files to inspect for behavior are the applet’s QML/logic under the declared root (`org.kde.plasma.systemmonitor`) and any metric source bindings.
- Validate that `Id`, `X-Plasma-Provides`, and root path align with actual directory/package layout and plugin loader expectations.

