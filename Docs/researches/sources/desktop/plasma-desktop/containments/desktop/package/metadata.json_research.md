# Research: sources/desktop/plasma-desktop/containments/desktop/package/metadata.json

Source group: `group-011770-0627d5def9a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/containments/desktop/package/metadata.json`

**Purpose**
- Declares the Plasma Desktop containment package/plugin metadata for `org.kde.desktopcontainment`.
- Identifies this package as a `Plasma/Applet` structure and a containment of type `Desktop`, with API minimum `6.0`.

**Important Symbols / Configuration**
- `KPackageStructure: "Plasma/Applet"`: tells KDE’s package loader which package structure rules apply.
- `KPlugin.Id: "org.kde.desktopcontainment"`: stable plugin identity used for lookup/registration.
- `KPlugin.Category: "Containments"` and `X-Plasma-ContainmentType: "Desktop"`: classifies it as a desktop containment.
- `KPlugin.EnabledByDefault: true`: this containment is available by default.
- `X-Plasma-API-Minimum-Version: "6.0"`: hard compatibility floor with Plasma 6 API.
- UX-facing metadata: `Name`, `Description`, `Icon`, `Website`, `BugReportUrl`, `License`, `Authors`.
- Extensive i18n keys (`Name[...]`, `Description[...]`, author localized names) provide localization coverage.

**Dependencies**
- Depends on KDE Plasma plugin infrastructure consuming `metadata.json` fields (`KPackage`, `KPlugin`, `X-Plasma-*` keys).
- Operational dependency on Plasma 6+ due to minimum API version.
- No runtime code dependencies are declared directly here; this file is declarative metadata only.

**Integration Role**
- Serves as the discovery/registration contract between this containment package and Plasma Shell.
- Controls how this containment appears in UI/catalogs (name, description, icon, category) and where issues are reported.
- Provides compatibility gating so incompatible Plasma versions can reject or ignore the package.

**Risks**
- ID/schema mistakes can make the containment undiscoverable or misclassified.
- `X-Plasma-API-Minimum-Version` drift can block loading after framework changes.
- Large localized metadata surface increases risk of stale/inconsistent translations.
- Mismatch between declared metadata and actual package contents (outside this file) can cause runtime UX confusion.

**Study Notes**
- For Plasma packaging, this file is the first place to verify when a containment fails to appear.
- Key triage fields: `Id`, `KPackageStructure`, `X-Plasma-ContainmentType`, `EnabledByDefault`, `X-Plasma-API-Minimum-Version`.
- Localization-heavy manifests benefit from tooling/CI checks for missing or malformed locale keys.

