# Research: sources/desktop/kwin/src/plugins/synchronizeskipswitcher/package/metadata.json

Source group: `group-011402-268028f6924e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/synchronizeskipswitcher/package/metadata.json`

**Purpose**
- Declares a KWin JavaScript script package (`KPackageStructure: "KWin/Script"`) that synchronizes “Skip Taskbar” windows with window switcher visibility (e.g., Alt+Tab), so skipped taskbar windows are also skipped by switchers.

**Important Symbols / Configuration**
- `KPackageStructure: "KWin/Script"`: identifies package type for KWin script loading.
- `X-Plasma-API: "javascript"`: runtime API binding; script implementation is expected in JS files in the package.
- `KPlugin.Id: "synchronizeskipswitcher"`: stable plugin identifier used for discovery/config enablement.
- `KPlugin.Name` / `Description`: user-facing metadata with extensive i18n localization keys.
- `KPlugin.Icon`: UI icon key (`preferences-system-windows-script-synchronizeskipswitcher`).
- `KPlugin.License: "GPL"` and `Authors`: legal/authorship metadata.

**Dependencies**
- KDE Plasma/KWin plugin infrastructure (KPackage + KPlugin metadata parsing).
- Plasma translation/i18n system for localized `Name[...]` and `Description[...]`.
- JavaScript scripting API support in KWin (`X-Plasma-API`).

**Integration Role**
- Serves as the package manifest that makes the script installable/listable in KWin settings and ties package identity, localization, and licensing to the runtime script logic.
- Acts as contract between UI/plugin manager and actual script code (not shown in this file).

**Risks**
- Metadata-only file: behavior depends entirely on companion JS code; cannot validate functional correctness from this file alone.
- `Id`/icon/name coupling risk: renaming IDs or icon keys may break existing user config references or UI assets.
- Localization drift risk: many translated entries increase maintenance overhead and potential inconsistency.
- `License: "GPL"` is non-version-specific, which may be ambiguous for downstream compliance workflows.

**Study Notes**
- Next verification target should be the script entrypoint(s) in the same package (commonly `contents/code/*.js`) to confirm how skip-taskbar flags are mapped to switcher exclusion.
- Check how KWin discovers/loads this package and whether any plugin enable/disable defaults are defined elsewhere.

