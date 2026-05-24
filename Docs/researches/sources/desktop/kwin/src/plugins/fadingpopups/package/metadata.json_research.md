# Research: sources/desktop/kwin/src/plugins/fadingpopups/package/metadata.json

Source group: `group-011318-9ae5e1e8ec97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/fadingpopups/package/metadata.json`

**Purpose**
- KWin effect package manifest for the `fadingpopups` effect.
- Declares this plugin as a JavaScript-based KWin visual effect that fades popup windows in/out.

**Important Symbols / Configuration**
- `KPackageStructure: "KWin/Effect"`: registers package type as a KWin effect.
- `KPlugin.Id: "fadingpopups"`: stable plugin identifier used by KWin/plugin infrastructure.
- `KPlugin.EnabledByDefault: true`: effect is active by default unless user/admin changes it.
- `KPlugin.Category: "Appearance"`: UI categorization in effect settings.
- `KPlugin.Icon: "preferences-system-windows-effect-fadingpopups"`: icon key for settings UI.
- `KPlugin.Name`, `Description`, `Authors`: user-facing metadata with extensive i18n variants.
- `KPlugin.License: "GPL"`: licensing declaration.
- `X-KDE-Ordering: 60`: relative ordering hint among effects.
- `X-Plasma-API: "javascript"`: runtime API expectation for effect implementation.

**Dependencies**
- KDE/KWin plugin loader expecting KPackage metadata schema.
- Plasma/KWin JavaScript effect runtime (`X-Plasma-API`).
- Translation/i18n system consuming localized `Name[*]` and `Description[*]` fields.
- Icon theme entry matching the declared icon name.

**Integration Role**
- Acts as discovery/registration metadata so KWin can list, categorize, enable, and load the fading popups effect.
- Bridges backend effect loading and frontend settings presentation (name, description, icon, category, ordering).

**Risks**
- Metadata/runtime mismatch (e.g., wrong `Id`, package structure, or API) can make the effect undiscoverable or unloadable.
- `EnabledByDefault: true` means regressions in the effect impact users broadly.
- i18n drift risk: localized strings can become inconsistent over time.
- Icon key mismatch may degrade UI polish (missing/fallback icon).

**Study Notes**
- This file defines plugin identity and policy, not animation behavior; behavior lives in the effect script(s).
- For full understanding, next correlate `Id` and package path with the JavaScript entrypoint and KWin effect loading code.
- `X-KDE-Ordering` is useful when comparing interaction/precedence with other visual effects.

