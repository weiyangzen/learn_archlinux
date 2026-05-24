# Research: sources/desktop/plasma-desktop/containments/folder/metadata.json

Source group: `group-011777-1033b4cf4c25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/containments/folder/metadata.json`

**Purpose**
- Declares plugin/package metadata for Plasma’s **Folder View** desktop containment (`org.kde.plasma.folder`).
- Acts as the discovery/registration contract for Plasma shell (identity, capability, UI-facing strings, compatibility, and behavior hints).

**Important symbols and configuration**
- `KPackageStructure: "Plasma/Applet"`: package type expected by Plasma.
- `KPlugin.Id: "org.kde.plasma.folder"`: canonical plugin ID.
- `KPlugin.Name` / `Description` (+ many `[...]` locale variants): user-facing i18n metadata.
- `KPlugin.Category: "File System"`, `Icon`, `License`, `Website`, `BugReportUrl`: cataloging/support metadata.
- `EnabledByDefault: true`: intended to be available by default.
- `X-Plasma-API-Minimum-Version: "6.0"`: requires Plasma 6 API baseline.
- `X-Plasma-ContainmentType: "Desktop"`: identifies it as a desktop containment, not just a generic widget.
- `X-Plasma-DropMimeTypes: ["inode/directory"]`: accepts directory drops.
- `X-Plasma-Provides: ["org.kde.plasma.filemanagement"]`: advertises file-management capability.
- `X-Plasma-RootPath: "org.kde.desktopcontainment"`: ties to containment root path namespace.

**Dependencies**
- Plasma plugin/packaging system (`KPackage`, `KPlugin` conventions).
- Plasma Desktop containment infrastructure (expects containment APIs at version 6+).
- KDE i18n pipeline (large translated metadata surface).

**Integration role**
- This file is the entry metadata Plasma uses to list/load the Folder View containment and associate it with desktop/file-management behavior.
- Bridges UI catalog data (name/description/icon/translations) with runtime capability flags (containment type, provided feature, MIME drop handling).

**Risks / maintenance concerns**
- API/version drift: wrong `X-Plasma-API-Minimum-Version` can block loading on older/newer environments.
- Identity coupling: changing `KPlugin.Id` can break references, settings migration, or lookup.
- Translation consistency risk due to extensive localized keys.
- MIME/capability declarations are contract-sensitive; misdeclared values can break drag-drop or feature routing.

**Study notes**
- Treat this file as **schema-driven runtime metadata**, not implementation logic.
- For deeper behavior analysis, next files to inspect are the containment’s QML/C++ implementation referenced by this package, then cross-check how `org.kde.plasma.filemanagement` is consumed in Plasma shell.

