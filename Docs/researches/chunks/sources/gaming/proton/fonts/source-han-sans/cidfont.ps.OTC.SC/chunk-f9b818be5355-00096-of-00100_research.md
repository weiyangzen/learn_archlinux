### CHUNK Notes — `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (bytes `24,903,680–25,165,824`)

**Purpose (inferred)**
- This chunk appears to be **binary font-program payload** (likely glyph/charstring data) inside the Source Han Sans SC CID font source used by Proton’s font stack.

**What is actually visible**
- The region is dominated by high-entropy binary bytes; no stable human-readable PostScript blocks, CID maps, or dictionary keys are visible here.
- Repeated byte motifs (for example recurring control-like fragments) look like **compressed/encoded stream structure**, not semantic symbols.

**Important symbols/configuration**
- No trustworthy symbol names, operators, or config tokens can be extracted from this chunk alone.
- If this file normally contains CID/PostScript dictionaries, they are likely outside this byte window or in non-plain encoded form.

**Dependencies / integration role**
- Depends on consumers that can parse CID/CFF-style font internals (font toolchain, FreeType/fontconfig stack, game runtime text rendering path).
- In Proton integration, this kind of data typically serves CJK glyph coverage and fallback rendering for Simplified Chinese text.

**Risks**
- Editing this region manually is high risk: corruption would likely break glyph decoding/rendering (missing glyphs, crashes in strict parsers, or fallback regressions).
- Binary diffs are hard to review; integrity checks and rendering smoke tests are required after any change.

**Study notes / next steps**
- Analyze with font-aware tools (`otfinfo`, `ttx`, `fonttools`, `strings`) instead of raw chunk reading.
- Cross-check nearby regions for readable CID dictionaries/metadata to map this payload to specific font tables/subsets.
