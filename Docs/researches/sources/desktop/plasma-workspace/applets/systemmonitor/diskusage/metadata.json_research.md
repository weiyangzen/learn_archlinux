# Research: sources/desktop/plasma-workspace/applets/systemmonitor/diskusage/metadata.json

Source group: `group-012467-b71c262c303b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/diskusage/metadata.json`

**Purpose**
- Declares a Plasma 6 applet package for a **Disk Usage** system-monitor widget, specifically described as showing **root partition usage**.
- Serves as plugin manifest/registration metadata (identity, UI strings, compatibility, discoverability), not runtime logic.

**Important symbols / configuration**
- `KPackageStructure: "Plasma/Applet"`: package type for Plasma widget loading.
- `KPlugin.Id: "org.kde.plasma.systemmonitor.diskusage"`: canonical plugin ID used for lookup and integration.
- `KPlugin.Category: "System Information"` and `KPlugin.EnabledByDefault: true`: placement and default availability behavior.
- `KPlugin.FormFactors: ["desktop"]`: explicitly desktop-targeted.
- `X-Plasma-API-Minimum-Version: "6.0"`: Plasma API compatibility floor.
- `X-Plasma-Provides: ["org.kde.plasma.systemmonitor"]`: capability/provider tag for system monitor ecosystem.
- `X-Plasma-RootPath: "org.kde.plasma.systemmonitor"`: points to shared root path namespace for implementation/assets.
- Large `Name[...]` / `Description[...]` / author-localized fields: extensive i18n surface embedded in manifest.

**Dependencies (manifest-level)**
- KDE Plasma plugin system (`KPackage`, `KPlugin`) and Plasma 6 API contract.
- Translation/localization pipeline consuming the localized metadata keys.
- Bug reporting and website endpoints are external links only (non-runtime functional dependency).

**Integration role**
- Acts as the registration node that allows Plasma Shell/System Monitor widget infrastructure to discover and present this applet.
- Connects this specific widget variant (`diskusage`) into the broader `org.kde.plasma.systemmonitor` provider/root namespace.

**Risks / maintenance concerns**
- **Metadata drift risk**: if `Id`, `X-Plasma-Provides`, or `X-Plasma-RootPath` diverge from actual package layout, widget discovery can fail.
- **UX consistency risk**: `Icon` is `"cpu"` for a disk-usage widget; potentially intentional reuse, but may be semantically confusing.
- **i18n maintenance cost**: very large localized field set increases chance of stale/inconsistent translations.
- **Scope limitation**: `FormFactors: ["desktop"]` excludes non-desktop form factors by design.

**Study notes**
- For behavior analysis, next files should be under the referenced root path (`org.kde.plasma.systemmonitor`) rather than this manifest.
- Validate where `org.kde.plasma.systemmonitor.diskusage` is referenced in applet catalogs/tests to confirm load path and default enable flow.

