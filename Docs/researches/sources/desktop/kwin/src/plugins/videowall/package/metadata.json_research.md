# Research: sources/desktop/kwin/src/plugins/videowall/package/metadata.json

Source group: `group-011420-11bcbacc3b5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/videowall/package/metadata.json`

### Purpose
Defines plugin/package metadata for the KWin scripted plugin `videowall`. It registers a JavaScript-based KWin script that stretches fullscreen video playback across all connected displays (video wall behavior).

### Important Symbols / Configuration
- `KPackageStructure: "KWin/Script"`: Declares this as a KWin script package type.
- `KPlugin.Id: "videowall"`: Stable plugin identifier used for discovery/loading.
- `KPlugin.Name: "Video Wall"` + localized `Name[...]`: User-facing plugin title in many locales.
- `KPlugin.Description`: Functional summary (also heavily localized).
- `KPlugin.Icon: "preferences-system-windows-script-test"`: Icon shown in KDE UI.
- `KPlugin.License: "GPL"`: Licensing declaration.
- `KPlugin.Authors`: Attribution metadata.
- `X-Plasma-API: "javascript"`: Runtime API language binding for the script.
- `X-KDE-ConfigModule: "kwin/effects/configs/kcm_kwin4_genericscripted"`: Connects plugin settings to generic scripted KWin config module.

### Dependencies
- KWin script infrastructure (expects `KWin/Script` package layout).
- Plasma/KPlugin metadata parser (`KPlugin` keys and localization handling).
- JavaScript scripting API in KWin (`X-Plasma-API`).
- Generic scripted KCM module path for configuration UI integration.

### Integration Role
Acts as the plugin manifest/contract between package contents and KWin/Plasma plugin systems. It does not implement behavior itself; it enables discovery, localization, licensing display, and configuration entry-point wiring for the actual script logic elsewhere in the package.

### Risks / Maintenance Concerns
- `Id` or config-module mismatches can break loading or settings integration.
- Icon name appears test-oriented; may be non-final or inconsistent with production UX.
- Very large i18n surface means metadata drift risk if source text changes but translations lag.
- License string is short-form (`GPL`) without version specificity, which may be ambiguous for compliance workflows.

### Study Notes
- Pair this file with the package’s script entrypoint and `contents/` structure to trace actual runtime behavior.
- Verify how KWin resolves `kcm_kwin4_genericscripted` in current KDE versions (compatibility/legacy naming).
- Confirm whether plugin enable/disable and config keys are derived solely from `Id` in this plugin family.

