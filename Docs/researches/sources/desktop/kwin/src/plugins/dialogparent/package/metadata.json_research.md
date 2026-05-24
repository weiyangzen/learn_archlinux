# Research: sources/desktop/kwin/src/plugins/dialogparent/package/metadata.json

Source group: `group-011298-9708ebf3d1c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/dialogparent/package/metadata.json`

### Purpose
Plugin manifest for a KWin effect package (`dialogparent`) that darkens the parent window when a dialog is active. It defines discovery, presentation, categorization, and default enablement metadata for KWin/Plasma plugin loading.

### Important Symbols / Configuration
- `KPackageStructure: "KWin/Effect"`: Declares this as a KWin effect package type.
- `X-Plasma-API: "javascript"`: Effect implementation is expected via Plasma JS API.
- `KPlugin.Id: "dialogparent"`: Stable plugin identifier used by effect infrastructure/settings.
- `KPlugin.Name`, `Description`, `Authors`: User-facing metadata with extensive i18n locale variants.
- `KPlugin.Category: "Focus"`: Groups effect in focus-related behavior/UI.
- `KPlugin.EnabledByDefault: true`: Ships active unless overridden by user/system config.
- `KPlugin.Icon`: UI icon reference for settings/effect picker.
- `KPlugin.License: "GPL"`: Licensing metadata.
- `X-KDE-Ordering: 70`: Relative ordering hint among effects (likely UI/display or load ordering context).

### Dependencies
- KWin effect plugin system (`KWin/Effect` package structure).
- Plasma plugin metadata schema (`KPlugin`, `X-Plasma-API` conventions).
- Translation/i18n handling for localized `Name`/`Description`/`Authors`.
- Referenced icon theme entry: `preferences-system-windows-effect-dialog-parent`.

### Integration Role
Acts as the package descriptor that enables KWin to:
- recognize the effect as installable/loadable,
- show it in effect configuration UI with translated labels,
- determine default state and category placement,
- bind metadata to JS-based effect runtime.

### Risks / Maintenance Concerns
- `EnabledByDefault: true` can create immediate behavioral impact for all users.
- Large localized metadata surface increases risk of stale/inconsistent translations.
- Any mismatch between `Id`, package path, or actual JS entrypoint conventions can break loading/discovery.
- Licensing or attribution fields must remain accurate for compliance.

### Study Notes
- This file is declarative only; behavior logic is elsewhere (JS effect code not included in this work item).
- For deeper tracing, next useful artifacts would be package contents (main script), effect registration/loader expectations, and KWin effect config integration points.

