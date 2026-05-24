# Research: sources/desktop/kwin/src/plugins/translucency/package/metadata.json

Source group: `group-011415-ff81f10b2265`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/translucency/package/metadata.json`

- **Purpose**
  - Declares the Translucency effect package to KWin/Plasma plugin infrastructure.
  - Provides identity, localization, UI metadata, and loader/config hooks; no effect logic is implemented here.

- **Important symbols / configuration**
  - `KPackageStructure: "KWin/Effect"`: marks this as a KWin effect package.
  - `KPlugin.Id: "translucency"`: stable plugin identifier used for discovery/enablement.
  - `KPlugin.Name`, `Description`, `Authors`: heavily localized metadata for UI presentation.
  - `KPlugin.Category: "Appearance"`, `Icon`, `License: "GPL"`: catalog/display/legal metadata.
  - `X-Plasma-API: "javascript"`: indicates scripted effect runtime (JS-based plugin, not native C++).
  - `X-KDE-ConfigModule: "kcm_kwin4_genericscripted"`: binds to generic scripted-effect config module.
  - `X-KWin-Config-TranslationDomain: "kwin"`: translation domain for config strings.
  - `X-KDE-Ordering: 50`: ordering hint in effect lists.

- **Dependencies**
  - KWin effect plugin loader + KPackage metadata parser.
  - Plasma/KDE i18n system (translation keys/locale handling).
  - Generic KCM module for scripted effects.
  - Icon theme entry `preferences-system-windows-effect-translucency`.

- **Integration role**
  - Acts as the contract between this effect package and desktop-shell components (KWin, settings UI, localization system).
  - Controls how the effect appears in settings and how its config UI is launched.

- **Risks / maintenance concerns**
  - `Id` changes would break user configs, scripts, and references.
  - Translation sprawl increases drift/inconsistency risk across locales.
  - `License: "GPL"` is broad (no version specified), which can create compliance ambiguity.
  - Author `Email` contains two addresses in one string; tooling expecting one email per field may parse imperfectly.

- **Study notes**
  - Next file to inspect is the package’s JS entry/config script to map metadata keys to actual runtime behavior.
  - Trace where `translucency` is referenced in KWin config/state to understand enable/disable and migration behavior.

