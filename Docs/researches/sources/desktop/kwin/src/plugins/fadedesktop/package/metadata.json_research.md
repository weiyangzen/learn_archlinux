# Research: sources/desktop/kwin/src/plugins/fadedesktop/package/metadata.json

Source group: `group-011313-d7dab5580c46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/fadedesktop/package/metadata.json`

**Purpose**
Defines KWin’s `fadedesktop` effect plugin metadata (identity, UI strings, category, load behavior, and integration hints) for a JavaScript-based virtual desktop transition effect.

**Important Symbols / Configuration**
- `KPackageStructure: "KWin/Effect"`: marks this package as a KWin effect plugin.
- `KPlugin.Id: "fadedesktop"`: stable plugin identifier used by KWin/plugin infrastructure.
- `KPlugin.Name: "Fade"` and translated `Name[...]`: user-visible effect name in many locales.
- `KPlugin.Description: "Fade between virtual desktops when switching"` plus translations: explains behavior in effect lists/settings.
- `KPlugin.Category: "Virtual Desktop Switching Animation"`: classification for UI grouping.
- `EnabledByDefault: false`: opt-in effect; not active unless user enables it.
- `X-Plasma-API: "javascript"`: implemented as a scripted effect, not native C++ in this package.
- `X-KDE-ConfigModule: "kcm_kwin4_genericscripted"`: uses generic scripted-effect config module.
- `X-KWin-Exclusive-Category: "desktop-animations"`: mutually exclusive within this effect category.
- `X-KDE-Ordering: 50`: ordering priority among listed effects.
- `X-KWin-Config-TranslationDomain: "kwin"`: translation domain for config/UI text.
- `Icon: "preferences-system-windows-effect-fadedesktop"`, `License: "GPL"`, `Authors[...]`: presentation/legal/ownership metadata.

**Dependencies**
- KWin effect loader expecting `KWin/Effect` package structure.
- KDE plugin metadata parser (`KPlugin` keys and `X-*` extension keys).
- Plasma scripted effect runtime (`X-Plasma-API: javascript`).
- Translation infrastructure for all localized `Name[...]`/`Description[...]` entries.

**Integration Role**
This file is the registration contract between the effect package and KWin/KDE UI:
- exposes the effect to discovery and settings UIs,
- controls default enablement and category behavior,
- connects the package to generic configuration and translation systems.

**Risks / Maintenance Concerns**
- Localization drift: very large translation surface increases chance of inconsistent or stale strings.
- Duplicate/format issues in author email field (`"lmurray@undefinedfire.com, mgraesslin@kde.org"` in one string) may not match stricter tooling expectations.
- Category/exclusivity keys are convention-sensitive; incorrect values could hide or misgroup the effect.
- `EnabledByDefault: false` may reduce test coverage in default user flows.

**Study Notes**
- Pair this metadata with the effect’s JavaScript entrypoint/package contents to confirm runtime hooks and any configurable options.
- Verify how `X-KWin-Exclusive-Category` is enforced in current KWin versions when multiple desktop animation effects are enabled.
- If auditing i18n quality, prioritize checking fallback behavior for missing `Name[...]` or `Description[...]` keys.

