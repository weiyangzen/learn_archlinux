# Research: sources/desktop/kwin/src/plugins/scale/package/metadata.json

Source group: `group-011373-157e07adbed7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/scale/package/metadata.json`

### Purpose
Plugin manifest for KWin’s **Scale** window effect. It registers a JavaScript-based effect that animates windows scaling in/out on show/hide events.

### Important Symbols / Configuration
- `KPackageStructure: "KWin/Effect"`: Declares this package as a KWin effect plugin.
- `KPlugin.Id: "scale"`: Stable plugin identifier used by KWin/plugin tooling.
- `KPlugin.Name`, `Description`, `Authors`: User-facing metadata with extensive i18n localization keys.
- `KPlugin.Category: "Window Open/Close Animation"`: UI grouping in effects settings.
- `KPlugin.EnabledByDefault: true`: Effect is active on default installs unless overridden.
- `KPlugin.Icon: "preferences-system-windows-effect-scale"`: Icon lookup key in KDE icon theme.
- `KPlugin.License: "GPL"`: Licensing declaration.
- `X-Plasma-API: "javascript"`: Effect implementation is expected via Plasma JS scripting API.
- `X-KDE-ConfigModule: "kcm_kwin4_genericscripted"`: Uses generic scripted-effect config module.
- `X-KWin-Exclusive-Category: "toplevel-open-close-animation"`: Mutual exclusivity bucket for competing open/close effects.
- `X-KDE-Ordering: 60`: Ordering hint in listing/UI.
- `X-KWin-Config-TranslationDomain: "kwin"`: Translation domain for config/UI text.

### Dependencies
- KWin effect loading infrastructure (`KWin/Effect` package type).
- KDE plugin metadata parser (`KPlugin` schema).
- Plasma JavaScript runtime for scripted effects.
- KDE i18n and icon theme systems.
- KCM module `kcm_kwin4_genericscripted` for settings integration.

### Integration Role
Acts as discovery and policy metadata, not behavior code. It enables KWin to:
- list the effect in settings,
- localize name/description,
- enforce exclusive animation-category behavior,
- load the corresponding scripted implementation through the JS API.

### Risks
- `EnabledByDefault: true` can create user-visible performance or preference impact on low-end hardware.
- Incorrect `Id`/category/exclusive values could cause conflicts with other open/close animation effects.
- Large localized metadata surface increases maintenance risk (stale or inconsistent translations).
- License field is coarse (`GPL`) and may require stricter SPDX alignment elsewhere in repository policy.

### Study Notes
- To understand runtime behavior, trace the effect’s JS entrypoint/package structure adjacent to this manifest.
- Verify how `X-KWin-Exclusive-Category` is enforced in KWin effect manager (selection precedence/conflict resolution).
- Check whether config UI exposes effect-specific options or only generic scripted toggles via the declared KCM.

