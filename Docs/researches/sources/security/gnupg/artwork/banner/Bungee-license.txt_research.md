# Research: sources/security/gnupg/artwork/banner/Bungee-license.txt

Source group: `group-026420-e9bb8c00005a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/artwork/banner/Bungee-Regular.ttf`

**Purpose**
- Binary OpenType font asset (`.ttf`) used by the GnuPG banner artwork pipeline/assets.

**Important symbols/configuration observed**
- Standard font tables present: `head`, `hhea`, `maxp`, `cmap`, `name`, `OS/2`, `glyf`, `loca`, `hmtx`, `GSUB`, `GPOS`, `gasp`, `prep`, `fpgm`, `cvt `, `post`.
- Name metadata in-file indicates:
  - Family/style: `Bungee-Regular`
  - Version: `1.000` (hotconv/makeotf build metadata present)
  - Author: David Jonathan Ross
  - Trademark string for “Bungee”
  - OFL reference URL.
- Glyph/feature naming suggests many alternates and stylistic sets (`.salt`, `.v`, `ss01..ss10`, supers/subs, arrows, symbols), plus GSUB/GPOS-driven substitutions/positioning.

**Dependencies**
- Depends on font renderers/shapers (e.g., FreeType/HarfBuzz/browser text stack) wherever this asset is consumed.
- Licensing dependency is externalized in companion file `Bungee-license.txt`.

**Integration role**
- Static design dependency for rendering text in `artwork/banner`.
- Likely consumed by build/design tooling rather than runtime crypto logic.

**Risks**
- Binary blob is hard to diff/review; silent upstream changes are easy to miss.
- Font parsing is delegated to system libraries; malformed/crafted fonts can stress parsers.
- License compliance risk if font is redistributed without required OFL notice text.

**Study notes**
- For deeper audit: run `ttx`/`otfinfo`/`fc-scan` to extract exact feature tags, glyph counts, and checksums.
- Track file hash in research notes to detect non-obvious binary drift.

---

## `sources/security/gnupg/artwork/banner/Bungee-license.txt`

**Purpose**
- Carries the full SIL Open Font License 1.1 text for the bundled Bungee font.

**Important symbols/configuration**
- Declares copyright holder and OFL 1.1 grant.
- Core conditions include:
  - Font cannot be sold standalone.
  - Redistribution/bundling allowed with copyright + license text included.
  - Reserved Font Name restrictions for modified versions.
  - Modified/unmodified font must remain under OFL.
  - Warranty/liability disclaimer.

**Dependencies**
- Legal dependency tied directly to `Bungee-Regular.ttf` distribution and any derived font modifications.

**Integration role**
- Compliance artifact required for lawful redistribution/packaging of the font in this repo or derivative distributions.

**Risks**
- If build/package steps omit this file, redistribution may violate OFL notice requirements.
- If font is modified and retains restricted names, that can breach OFL conditions.

**Study notes**
- Keep this license file co-located with the font in all packaging outputs.
- If modified fonts are introduced later, explicitly check naming and attribution requirements before release.

