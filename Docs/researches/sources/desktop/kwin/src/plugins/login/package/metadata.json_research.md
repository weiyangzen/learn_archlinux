# Research: sources/desktop/kwin/src/plugins/login/package/metadata.json

Source group: `group-011345-f0388566bf44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/login/package/metadata.json`

- **Purpose**: Plugin manifest for KWin’s scripted **Login** effect; defines identity, user-facing metadata, load behavior, and how KWin should treat/configure the effect.
- **Important symbols/configuration**:
  - `KPackageStructure: "KWin/Effect"`: marks this package as a KWin effect plugin.
  - `KPlugin.Id: "login"`: stable plugin ID used by KWin/plugin systems.
  - `KPlugin.Name` / `Description` (+ many `[...]` locale variants): localized UI strings for effect name and summary.
  - `KPlugin.Category: "Appearance"`: groups effect in appearance-related UI.
  - `EnabledByDefault: true`: effect is active unless user/admin disables it.
  - `Icon: "preferences-system-windows-effect-login"`: icon lookup key in theme/icon set.
  - `License: "GPL"` and `Authors`: attribution/compliance metadata.
  - `X-Plasma-API: "javascript"`: implementation is scripted (JS) rather than native C++ effect code.
  - `X-KDE-ConfigModule: "kcm_kwin4_genericscripted"`: points to generic scripted-effect configuration module.
  - `X-KDE-Ordering: 40`: relative ordering hint among effects.
  - `X-KWin-Config-TranslationDomain: "kwin"`: translation domain used for config/UI strings.
- **Dependencies**:
  - KWin effect/plugin loader and KPackage metadata parser.
  - Plasma/KDE i18n infrastructure (localized `Name[...]`, `Description[...]` keys).
  - Generic scripted effect KCM (`kcm_kwin4_genericscripted`) for settings UI.
  - JavaScript effect runtime (`X-Plasma-API`).
- **Integration role**:
  - Serves as the discovery/registration contract between this effect package and KWin.
  - Controls how the effect appears in KWin settings UI and whether it is on by default at login.
- **Risks / maintenance concerns**:
  - Plugin ID, API type, and config module keys are integration-critical; typo/regression can make effect undiscoverable or unconfigurable.
  - Large manual localization blocks increase risk of drift/inconsistent terminology across locales.
  - Default-enabled behavior means any runtime/script issue affects first-login UX directly.
- **Study notes**:
  - To understand runtime behavior, inspect the JS effect source in the same plugin package (not shown here).
  - Cross-check ordering/default behavior against other effect manifests to see startup composition priorities.

