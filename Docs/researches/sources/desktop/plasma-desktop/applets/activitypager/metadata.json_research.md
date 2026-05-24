# Research: sources/desktop/plasma-desktop/applets/activitypager/metadata.json

Source group: `group-011737-7b581401b393`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/applets/activitypager/metadata.json`

### Purpose
Defines the Plasma applet package metadata for **Activity Pager** (`org.kde.plasma.activitypager`), which provides UI to switch between activities. This is declarative plugin registration/config, not runtime logic.

### Important Symbols / Configuration
- `KPackageStructure: "Plasma/Applet"`: declares this as a Plasma applet package.
- `KPlugin.Id: "org.kde.plasma.activitypager"`: canonical plugin ID used for discovery/loading.
- `KPlugin.Name` / `Description` + many locale variants: user-facing i18n strings for widget picker/UI.
- `KPlugin.Category: "Windows and Tasks"`: groups applet in Plasma widget categories.
- `KPlugin.Icon: "org.kde.plasma.pager"`: icon name from theme/icon system.
- `KPlugin.EnabledByDefault: true`: applet is available by default.
- `KPlugin.BugReportUrl`, `Website`, `License`, `Authors`: project metadata and support routing.
- `X-Plasma-API-Minimum-Version: "6.0"`: requires Plasma 6 API baseline.
- `X-Plasma-Provides`:
  - `org.kde.plasma.virtualdesktops`
  - `org.kde.plasma.activities`
  Signals capabilities/features this applet exposes.
- `X-Plasma-RootPath: "org.kde.plasma.pager"`: points to shared/root package path (notably pager-related path, distinct from this plugin ID).

### Dependencies
- KDE Plasma plugin infrastructure (`KPackage`, `KPlugin` metadata handling).
- Plasma 6 API compatibility due to minimum version key.
- Activity and virtual desktop capability contracts implied by `X-Plasma-Provides`.
- Localization tooling/runtime for translated `Name`/`Description`/`Authors` fields.

### Integration Role
Acts as the applet’s integration contract with Plasma Shell:
- Enables plugin discovery and listing in widget UI.
- Defines categorization, branding, and translatable strings.
- Advertises provided interfaces/features for shell-level interoperability.
- Establishes compatibility floor and package root linkage.

### Risks / Maintenance Concerns
- `X-Plasma-RootPath` targeting `org.kde.plasma.pager` could be a coupling hotspot; changes in shared pager package layout can affect this applet.
- Metadata drift risk: declared capabilities (`activities`, `virtualdesktops`) may diverge from actual implementation if code evolves separately.
- Large translation surface increases chance of inconsistent terminology across locales.
- API version lock (`6.0`) may require updates when Plasma metadata schema or capability expectations change.

### Study Notes
- This file is best read alongside the applet implementation and shared pager package to validate `X-Plasma-Provides` and root-path assumptions.
- For behavior debugging, this file is only the entry point; runtime logic will be elsewhere (QML/C++ under referenced root/package paths).

