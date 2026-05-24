# Research: sources/desktop/kwin/src/plugins/maximize/package/metadata.json

Source group: `group-011355-15ef8f6583ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/maximize/package/metadata.json`

**Purpose**
Defines the KWin “Stretch” effect plugin package metadata: identity, UI-facing strings, load/category behavior, and API/runtime type. This is declarative registration data, not effect logic.

**Important symbols / configuration**
- `KPackageStructure: "KWin/Effect"`: marks this package as a KWin effect package.
- `KPlugin.Id: "maximize"`: stable plugin identifier used by KWin/plugin infrastructure.
- `KPlugin.Name: "Stretch"` + many `Name[...]` translations: localized display name.
- `KPlugin.Description: "Stretch windows when they are maximized or restored"` + translations: localized feature description.
- `KPlugin.Category: "Appearance"`: groups effect in appearance-related UI/filtering.
- `KPlugin.EnabledByDefault: true`: effect is on unless user/admin disables it.
- `KPlugin.Icon: "preferences-system-windows-effect-maximize"`: icon key for settings/UI.
- `KPlugin.License: "GPL"` and author block: licensing/attribution metadata.
- `X-KDE-Ordering: 60`: ordering hint among effects (likely settings list / load order precedence context).
- `X-KWin-Exclusive-Category: "maximize"`: declares exclusivity bucket so only one maximize-category effect should be active.
- `X-Plasma-API: "javascript"`: implementation is expected in JS script API, not C++ plugin binary.

**Dependencies**
- KDE/KWin plugin loader and KPackage schema support for `KWin/Effect`.
- Plasma/KWin JavaScript effect runtime because `X-Plasma-API` is JS.
- Localization system consuming `Name[...]`/`Description[...]` keys.

**Integration role**
Acts as the manifest KWin reads to discover and present the effect in system settings and to enforce behavioral constraints (default-enabled + exclusive maximize category). It bridges effect implementation (elsewhere) to desktop UI and plugin lifecycle.

**Risks / gotchas**
- `EnabledByDefault: true` can create UX/perf impact on lower-end systems if animation is expensive.
- `X-KWin-Exclusive-Category` may disable competing maximize effects; changing this can alter user expectations/conflict handling.
- Translation completeness/quality issues can degrade UX in localized environments.
- `X-Plasma-API: javascript` ties compatibility to JS effect API stability across KWin versions.

**Study notes**
- Pair this file with the effect’s JS entrypoint and package structure to understand actual animation behavior and config keys.
- Verify how KWin resolves exclusive-category conflicts in practice (first enabled vs ordering vs user choice).
- Check whether `X-KDE-Ordering` affects only presentation or also activation precedence in the current KWin version.

