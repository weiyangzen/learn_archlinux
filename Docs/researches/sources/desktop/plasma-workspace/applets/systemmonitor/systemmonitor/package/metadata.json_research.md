# Research: sources/desktop/plasma-workspace/applets/systemmonitor/systemmonitor/package/metadata.json

Source group: `group-012474-40ac701914cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/systemmonitor/package/metadata.json`

**Purpose**
Defines the Plasma applet package manifest for the **System Monitor Sensor** widget. It declares plugin identity, UI-facing metadata (name/description/translations), compatibility, and discovery/registration fields used by Plasma.

**Important symbols / configuration**
- `KPackageStructure: "Plasma/Applet"`: marks this as a Plasma applet package.
- `KPlugin.Id: "org.kde.plasma.systemmonitor"`: stable plugin ID used for lookup/loading.
- `KPlugin.Name` / `Description`: user-visible strings with extensive i18n locale variants.
- `KPlugin.Category: "System Information"` and `Icon: "ksysguardd"`: categorization and icon binding in UI.
- `KPlugin.FormFactors: ["desktop"]`: limits intended form factor to desktop shells.
- `KPlugin.BugReportUrl`: routes bug filing to KDE Bugzilla component for System Monitor widgets.
- `KPlugin.License: "GPL"`: licensing declaration.
- `X-Plasma-API-Minimum-Version: "6.0"`: runtime compatibility gate for Plasma API.
- `X-Plasma-Provides: ["org.kde.plasma.systemmonitor"]`: capability/provider token for consumers.

**Dependencies**
- Plasma package/plugin loader expecting KDE metadata schema (`KPackage`, `KPlugin`).
- Plasma 6+ environment due to minimum API version.
- KDE translation infrastructure (many localized fields embedded here).

**Integration role**
Acts as the applet’s registration contract with Plasma: without this file, the widget is not discoverable/configurable in shell UI. The `Id` and `X-Plasma-Provides` values are key integration hooks for other components expecting this provider name.

**Risks**
- ID/provides mismatch or accidental rename would break discovery and references.
- Incorrect API minimum can cause load failure on older runtimes.
- Large embedded i18n surface increases maintenance burden and risk of inconsistent translations.
- `FormFactors` restriction to desktop may block expected reuse in other shell contexts.

**Study notes**
- This is declarative only; behavior lives elsewhere (QML/C++), so runtime logic cannot be inferred from this file.
- When tracing plugin wiring, treat `org.kde.plasma.systemmonitor` as the primary search key across code and packaging.


