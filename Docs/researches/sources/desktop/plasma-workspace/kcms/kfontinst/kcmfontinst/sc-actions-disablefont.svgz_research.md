# Research: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/sc-actions-disablefont.svgz

Source group: `group-012573-24117d7c55d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/kcm_fontinst.json`
**Purpose**
Registers the Font Management KCM plugin in KDE System Settings (display name, description, icon, docs, search metadata).

**Important symbols/config**
- `KPlugin.Name` / `KPlugin.Description`: user-facing module identity.
- Large `Name[...]` and `Description[...]` locale matrix: i18n coverage.
- `BugReportUrl`: routes issues to KDE bug tracker (`component=kcm_fontinst`).
- `Icon`: `preferences-desktop-font-installer`.
- `X-DocPath`: `kcontrol/fontinst/index.html`.
- `X-KDE-Keywords` (+ translations): System Settings search indexing.
- `X-KDE-System-Settings-Parent-Category`: `font`.
- `X-KDE-Weight`: `20` (ordering/prioritization hint).

**Dependencies**
- KDE plugin metadata loader (`KPlugin`).
- System Settings category/search infrastructure.
- Translation catalogs matching listed locale keys.
- Documentation path availability.

**Integration role**
Primary discovery/registration point for the font installer KCM in the settings UI and search.

**Risks**
- Metadata drift (wrong doc path/category/icon/bug component).
- Inconsistent or stale localized strings/keywords can hurt discoverability.
- Search keyword quality directly affects module findability.

**Study notes**
- Compare this JSON with other KCM metadata files to understand category/weight conventions.
- Verify keyword strategy against current font formats/features in the module.

---

## `sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/kfontinst.knsrc`
**Purpose**
Defines KNewStuff source settings for fetching/installing fonts from remote providers.

**Important symbols/config**
- `[KNewStuff]` section.
- Localized `Name[...]` entries (`Fonts`).
- `ProvidersUrl=https://cdn.kde.org/khotnewstuff/v1/fonts-providers.xml`.
- `Categories=KDE-Look.org Fonts`.
- `TargetDir=kfontinst`.
- `Uncompress=archive`.

**Dependencies**
- KNewStuff runtime.
- Network/CDN availability for provider XML.
- Provider schema/content compatibility.
- Archive extraction support for downloaded payloads.

**Integration role**
Connects the font KCM to online “Get New Fonts” style provider flow and install target location.

**Risks**
- External URL outage or provider format change breaks discovery.
- Supply-chain/trust concerns from remote downloadable archives.
- `TargetDir` collisions or permission issues can affect install behavior.

**Study notes**
- Inspect fetched `fonts-providers.xml` when analyzing runtime behavior.
- Trace how `TargetDir=kfontinst` maps to actual filesystem install paths in code.

---

## `sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/sc-actions-addfont.svgz`
**Purpose**
Compressed SVG asset; filename indicates UI icon for “add font” action.

**Important symbols/config**
- `.svgz` gzip-compressed SVG format.
- Semantic role is encoded in filename: `sc-actions-addfont`.

**Dependencies**
- Icon loading/render pipeline with gzip+SVG support (Qt/KDE stack).

**Integration role**
Visual action affordance in font management UI/action lists.

**Risks**
- Binary/compressed storage makes code review/diffing difficult.
- Corruption or malformed SVGZ causes missing icon at runtime.
- Unknown accessibility/theming quality without decompression.

**Study notes**
- Decompress to inspect actual vector content (`gzip -dc ...svgz > ...svg`).
- Check whether icon uses hardcoded colors vs theme-adaptive styling.

---

## `sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/sc-actions-disablefont.svgz`
**Purpose**
Compressed SVG icon asset for “disable font” action.

**Important symbols/config**
- `.svgz` compressed vector icon.
- Filename semantics: `sc-actions-disablefont`.

**Dependencies**
- Same icon rendering/decompression stack as other SVGZ assets.

**Integration role**
Represents disable-state operation in the KCM action UI.

**Risks**
- Same reviewability/corruption/accessibility concerns as above.
- Potential ambiguity with enable/disable icon pair if visual language is weak.

**Study notes**
- Compare decompressed SVG with `enablefont` asset for consistent UX semantics.
- Validate icon legibility at small sizes used in tables/toolbars.

---

## `sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/sc-actions-enablefont.svgz`
**Purpose**
Compressed SVG icon asset for “enable font” action.

**Important symbols/config**
- `.svgz` format.
- Filename semantics: `sc-actions-enablefont`.

**Dependencies**
- KDE/Qt icon engine + gzip decoding.

**Integration role**
Complements disable icon for toggling font active state in UI.

**Risks**
- Pairwise mismatch with disable icon can confuse status/action intent.
- Compressed binary asset complicates provenance and manual review.

**Study notes**
- Decompress and verify state contrast against `disablefont`.
- Check theme/dpi scaling behavior if rendering artifacts appear.

---

## `sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/sc-actions-fontstatus.svgz`
**Purpose**
Compressed SVG icon likely representing generic font status indicator.

**Important symbols/config**
- `.svgz` compressed SVG.
- Filename semantics: `sc-actions-fontstatus`.

**Dependencies**
- Same icon infrastructure as other `sc-actions-*` assets.

**Integration role**
Status visualization for font entries/workflow states in the KCM.

**Risks**
- If status icon meaning is unclear, users may misread font state.
- Hidden complexity in binary asset (hard to audit for styling/accessibility).

**Study notes**
- Decompress and inspect semantic layers (glyphs/colors/shapes).
- Cross-check where this icon is referenced to map exact state meanings.

