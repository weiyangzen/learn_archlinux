# Research: sources/desktop/kwin/src/plugins/fullscreen/package/metadata.json

Source group: `group-011325-a9d862b59873`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/fullscreen/package/metadata.json`

**Purpose**
- Declares the KWin fullscreen transition effect plugin package metadata.
- Defines a JavaScript-based effect named `Stretch` that animates windows entering/leaving fullscreen.

**Important Symbols / Configuration**
- `KPackageStructure: "KWin/Effect"`: marks this package as a KWin effect bundle.
- `X-Plasma-API: "javascript"`: implementation is expected in Plasma JS effect runtime, not native C++.
- `KPlugin.Id: "fullscreen"`: stable plugin identifier used by KWin/plugin infrastructure.
- `KPlugin.Name: "Stretch"` and localized `Name[...]`: user-facing effect name in many locales.
- `KPlugin.Description` and localized `Description[...]`: explains behavior (“stretch windows going to and leaving full screen mode”).
- `KPlugin.Category: "Appearance"`: UI categorization.
- `KPlugin.EnabledByDefault: true`: effect is active unless explicitly disabled.
- `X-KDE-Ordering: 60`: relative ordering hint among effects.
- `X-KWin-Exclusive-Category: "fullscreen"`: effect is in an exclusive slot/category for fullscreen-related behavior.
- `KPlugin.Icon`, `License`, `Authors`: presentation/compliance metadata.

**Dependencies**
- KWin effect plugin loader and KPackage metadata parser.
- Plasma JavaScript effect API/runtime.
- KDE i18n/localization system for `Name[...]`/`Description[...]`.
- Icon theme entry `preferences-system-windows-effect-fullscreen`.

**Integration Role**
- Acts as the discovery/registration manifest that allows KWin to list, configure, and load the fullscreen stretch effect.
- Provides metadata used in effect settings UI (name, description, icon, category, default state).
- Coordinates with exclusivity/ordering rules to coexist with other fullscreen effects.

**Risks**
- Metadata/implementation drift: if `Id` or package structure no longer matches runtime files, loading can fail.
- Exclusive-category conflicts: multiple fullscreen-exclusive effects may contend, depending on KWin resolution rules.
- Translation maintenance risk: large localized surface can become inconsistent/stale.
- Generic `License: "GPL"` may be less precise than SPDX-style variants for tooling/compliance workflows.

**Study Notes**
- Next file to inspect should be the JS effect entrypoint in the same package to confirm actual animation logic and API usage.
- Validate how KWin enforces `X-KWin-Exclusive-Category` and `X-KDE-Ordering` in effect selection/activation paths.
- Check packaging/tests for schema validation of required `KPlugin` fields.

