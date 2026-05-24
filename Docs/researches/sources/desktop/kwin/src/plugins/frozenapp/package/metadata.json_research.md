# Research: sources/desktop/kwin/src/plugins/frozenapp/package/metadata.json

Source group: `group-011322-3fbd3898adc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/frozenapp/package/metadata.json`

### Purpose
Declares the KWin “Frozen App” effect package metadata: identity, UI-facing strings, enablement defaults, and how KWin should load/configure the effect.

### Important Symbols / Configuration
- `KPackageStructure: "KWin/Effect"`: marks this as a KWin effect package.
- `KPlugin.Id: "frozenapp"`: stable plugin identifier.
- `KPlugin.Name` / `Description`: user-visible effect name and behavior summary (“desaturate unresponsive apps”), with extensive i18n variants.
- `KPlugin.Category: "Appearance"`: groups effect in appearance-related UI.
- `KPlugin.EnabledByDefault: true`: effect is active unless user/admin disables it.
- `KPlugin.Icon: "preferences-system-windows-effect-frozenapp"`: icon lookup key.
- `KPlugin.License: "GPL"` and `Authors`: licensing/attribution metadata.
- `X-Plasma-API: "javascript"`: scripted effect API type.
- `X-KDE-ConfigModule: "kcm_kwin4_genericscripted"`: generic scripted-effect config module.
- `X-KWin-Config-TranslationDomain: "kwin"`: translation domain for config UI text.
- `X-KDE-Ordering: 60`: ordering hint among effects/modules.

### Dependencies
- KDE Frameworks plugin metadata conventions (`KPlugin`, `KPackageStructure`).
- KWin effect loader expecting `KWin/Effect` packages.
- Plasma scripted-effect runtime (`X-Plasma-API=javascript`).
- Translation infrastructure (many locale keys + `kwin` domain).
- Icon theme containing `preferences-system-windows-effect-frozenapp`.

### Integration Role
Acts as the registration contract between this effect package and KWin/KDE UI:
- Enables discovery/listing in effect settings.
- Supplies localized labels/descriptions for settings UI.
- Controls default activation and ordering.
- Connects the package to generic scripted configuration handling.

### Risks / Maintenance Concerns
- Metadata-only file: actual runtime behavior depends on separate JS effect code; mismatch risk if IDs/API expectations diverge.
- High i18n surface area: translation drift/inconsistency is likely over time.
- `License: "GPL"` is broad; if policy needs SPDX precision/version, this may be too coarse.
- Default-on (`EnabledByDefault: true`) increases impact of any runtime regressions in the effect implementation.

### Study Notes
- For behavior analysis, next files to inspect are the effect’s JS implementation and any config schema/UI files in the same package.
- Validate that plugin `Id`, icon name, and config module references match installed resources and KWin expectations.

