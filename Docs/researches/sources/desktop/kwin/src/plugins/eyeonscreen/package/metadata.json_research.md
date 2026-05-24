# Research: sources/desktop/kwin/src/plugins/eyeonscreen/package/metadata.json

Source group: `group-011306-6d7b54284bea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/eyeonscreen/package/metadata.json`

**Purpose**
Defines package metadata for the KWin desktop effect plugin **`eyeonscreen`** (“Eye on Screen”), including identity, presentation strings, packaging type, and activation defaults. It is declarative plugin registration data, not effect logic.

**Important symbols / configuration**
- `KPackageStructure: "KWin/Effect"`: marks this package as a KWin effect.
- `KPlugin.Id: "eyeonscreen"`: stable plugin identifier used for lookup/configuration.
- `KPlugin.Name` / `Description`: user-facing plugin name and summary, heavily localized.
- `KPlugin.Category: "Show Desktop Animation"`: groups effect in UI/settings.
- `EnabledByDefault: false`: opt-in effect, not active on fresh installs.
- `Icon: "preferences-system-windows-effect-eyeonscreen"`: icon key expected in icon theme.
- `License: "GPL"` and author block: licensing/attribution metadata.
- `X-KWin-Exclusive-Category: "show-desktop"`: mutually exclusive slot with other show-desktop effects.
- `X-KDE-Ordering: 50`: ordering priority among plugins/effects.
- `X-Plasma-API: "javascript"`: implementation expected via Plasma JS effect API.

**Dependencies**
- KWin effect plugin infrastructure (`KWin/Effect` package structure).
- Plasma/KPackage plugin loader reading `KPlugin` metadata.
- Localization system for translated `Name[...]` and `Description[...]`.
- Icon theme containing the referenced icon name.
- JavaScript runtime path for Plasma effect scripts (implied by `X-Plasma-API`).

**Integration role**
Serves as the discovery/registration entrypoint so KWin can list, categorize, and load the Eye on Screen effect in show-desktop workflows. The exclusive category suggests it competes with other show-desktop animation effects and only one should be active.

**Risks**
- Metadata drift: `Id`, category, or API mismatch can break discovery/loading.
- Translation consistency issues (many localized keys) can cause uneven UX quality.
- Icon key missing in theme degrades settings UI polish.
- `EnabledByDefault: false` reduces accidental regressions but may hide breakage until manual enablement.

**Study notes**
- Pair this file with the plugin’s JS implementation and any KCM/settings integration to trace full activation path.
- Verify where `X-KWin-Exclusive-Category` is enforced in KWin source to understand conflict resolution behavior.
- Confirm whether ordering (`X-KDE-Ordering`) affects only UI listing or also runtime selection precedence.

