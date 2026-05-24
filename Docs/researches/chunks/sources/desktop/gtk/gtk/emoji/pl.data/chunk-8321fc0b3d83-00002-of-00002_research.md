### `sources/desktop/gtk/gtk/emoji/pl.data` (chunk `8321fc0b3d83-00002-of-00002`)

**Purpose**
- This chunk is a **binary/localized emoji annotation payload** for Polish (`pl`), likely used by GTK emoji search/picker.
- The visible text is dominated by **flag emoji names and keywords**, e.g. `flag: South Korea` + `flaga: Korea Południowa`, country/region code (`KR`), and keyword tokens (`flag`, `flaga`).

**Important symbols/configuration observed**
- Repeating record pattern appears to be:
  - English label: `flag: <name>`
  - Polish label: `flaga: <name>`
  - Region code token (`KR`, `KW`, `PL`, `US`, etc.)
  - Search keywords (`flag`, `flaga`)
- Special/non-ISO-like flag identifiers are present (e.g. `UN`, `XK`, and GB subdivisions like `gbeng`, `gbsct`, `gbwls`), indicating support beyond strict ISO-3166 country set.
- Tail of the chunk contains dense numeric/binary tables (likely **offset/index/lookup structures** for fast runtime access).

**Dependencies and integration role**
- Depends on GTK’s emoji data loader/parser expecting this exact serialized format.
- Likely generated from upstream annotation sources (commonly CLDR-style naming/keywords), then compiled into GTK’s runtime emoji dataset.
- Integrates into locale-aware emoji lookup: typing Polish keyword `flaga` should surface relevant flag emoji entries.

**Risks**
- **Binary format fragility**: manual edits are unsafe; offsets/index tables can break.
- **Localization drift**: politically sensitive or renamed entities (`Türkiye`, `Palestinian Territories`, `Kosovo`, etc.) may go stale.
- **Encoding correctness**: Polish diacritics (`Ł`, `Ś`, `ó`, etc.) must remain intact in generation pipeline.
- **Search quality risk**: if only minimal keywords (`flag`/`flaga`) are present, discoverability relies heavily on exact country names.

**Study notes**
- This is the **second-half chunk**, covering late-alphabet flag entries and the apparent final index tables.
- For deeper validation, compare with sibling locale files (`*.data`) and identify the generator/build step rather than editing this file directly.
