## CHUNK Notes — `sources/gaming/wine/fonts/tahomabd.sfd` (bytes 0–262144)

**Purpose**
- FontForge SplineFontDB source for `WineTahomaBold` (`FamilyName: Tahoma`, `Weight: Bold`), used as Wine’s Tahoma Bold-compatible font source.
- Contains global font metadata plus a large set of glyph outlines/metrics and OpenType behavior definitions.

**Important symbols/configuration**
- Identity/metrics: `FontName: WineTahomaBold`, `TTFWeight: 700`, `OS2Vendor: 'Wine'`, `Encoding: UnicodeBmp`, `Ascent: 1638`, `Descent: 410`.
- Build/install hint: `UComments: "#pragma makedep install"`.
- Layout/shaping lookups defined early:
- Latin: `liga`, `frac`, `kern`.
- Arabic: `init`, `medi`, `fina`, multiple `rlig`/`liga`, plus `mark`/`mkmk`.
- Mark coverage also includes `hebr` and `nko`.
- Tables/config present: `cvt`, `VDMX`, `GaspTable`, extensive OS/2/hhea values, blue zones/stem snap data, TeX data.
- Glyph inventory in this chunk includes:
- Core Latin punctuation/digits/letters.
- Extended Latin accents and precomposed forms via `Refer` composites.
- Math/symbols (`Euro`, `integral`, `infinity`, etc.).
- Cyrillic block entries (`afii...` names).
- Ligature/fraction definitions (e.g., `onehalf`, `threequarters`, `uniFB01`, `uniFB02`).

**Dependencies**
- Authoring/build dependency on FontForge SFD processing to emit final font binaries.
- Runtime dependency on text shaping/rendering engines that consume GSUB/GPOS and kerning data (inferred from lookup tables).

**Integration role**
- Acts as a source asset in Wine font packaging, providing Tahoma Bold metric/coverage behavior for Windows app compatibility.
- Composite glyph strategy (`Refer`) reduces duplicated outlines and keeps consistency across accented/precomposed glyphs.

**Risks**
- This is chunk `1/3`; file view is partial and ends mid-glyph (`afii10098`), so completeness/correctness cannot be confirmed from this chunk alone.
- Any edits to OS/2/hhea/kerning/lookup data can cause layout regressions across scripts and UI metric mismatches.
- License/copyright fields indicate derived work; redistribution compliance needs to be preserved.

**Study notes**
- Useful anchors for further review in later chunks:
- `BeginChars: 65677 977` for total glyph scope.
- `Lookup:` blocks for script behavior.
- `Refer:` usage patterns for composites.
- `Kerns2:` density for spacing tuning hotspots.
