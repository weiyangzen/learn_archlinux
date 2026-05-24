# Research: sources/desktop/kwin/src/plugins/minimizeall/package/metadata.json

Source group: `group-011358-f95892b87d75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/minimizeall/package/metadata.json`

- **Purpose**: KWin script package manifest for the `minimizeall` plugin; declares identity, UI metadata, localization strings, and host/runtime binding.
- **Important symbols/config**:
- `KPackageStructure: "KWin/Script"`: marks this as a KWin script package.
- `KPlugin.Id: "minimizeall"`: stable plugin identifier used by KWin/plugin infrastructure.
- `KPlugin.Name` / `Description` (+ many locale variants): user-facing labels and descriptions for plugin listings/config UIs.
- `X-Plasma-API: "javascript"`: script runtime/API family.
- `X-KDE-ConfigModule: "kcm_kwin4_genericscripted"`: points to generic scripted KWin config module.
- `X-KWin-Border-Activate: "true"`: enables border-activation behavior flag for this script.
- `License: "GPL"`, `Icon`, `Authors`: packaging/legal/presentation metadata.
- **Dependencies**:
- KDE Frameworks plugin metadata loader (`KPlugin` semantics).
- KWin scripted-effects/script plugin loader for `KWin/Script`.
- Plasma JS scripting environment (`X-Plasma-API=javascript`).
- Generic KCM module referenced by `X-KDE-ConfigModule`.
- **Integration role**: Entry-point manifest that makes the script discoverable/installable/configurable in KWin; without it, script code may exist but won’t be properly registered in KDE UI/plugin systems.
- **Risks/quality notes**:
- Localization quality drift: some translated `Name[...]` values appear semantically inconsistent with “MinimizeAll” (e.g., strings resembling “MaximizeAll” in a few locales), which can confuse users.
- Metadata-only file: no behavior logic here; functional correctness depends on companion script files not shown in this work item.
- Legacy-looking config module key (`kwin4` in module name) may be compatibility baggage; verify current KWin expectations before refactors.
- **Study notes**:
- Treat `KPlugin.Id` as compatibility-critical; changing it can break existing user settings/mappings.
- When auditing plugin behavior, pair this file with the script entry file (typically package contents) to confirm shortcuts/action wiring matches this description.

