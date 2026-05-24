## CHUNK Research Notes — `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (bytes `17301504-17563648`)

- **Purpose (inferred from file + chunk):**
  - This file is a PostScript CIDFont resource for `SourceHanSansSC-Regular` (Simplified Chinese).
  - The provided chunk is not human-readable PostScript logic; it is a dense binary-encoded payload region, consistent with glyph program/charstring data blocks inside a large CID font.

- **Important symbols/configuration (from same source file metadata):**
  - `CIDFontName /SourceHanSansSC-Regular`
  - `CIDFontType 0`, `CIDCount 65535`
  - `CIDSystemInfo`: `Registry (Adobe)`, `Ordering (Identity)`, `Supplement 0`
  - `FDArray 18 array` with multiple Type 1 font dicts and private hint config (`BlueValues`, `StdHW`, `StdVW`, `StemSnap*`, `SubrCount`, etc.)
  - These settings define how the binary payload is interpreted by the rasterizer.

- **Dependencies:**
  - PostScript `CIDInit` ProcSet and CID-capable font interpreter.
  - Type 1/CID charstring decoding and subroutine handling.
  - Tooling for inspection generally needs font-specialized parsers, not text tools.

- **Integration role:**
  - Acts as a core CJK font asset in the Proton font bundle path.
  - Provides large CID-indexed glyph coverage for UI/text rendering where CJK fallback is needed.

- **Risks / maintenance concerns:**
  - Chunk content is opaque binary-like data, so manual review/diffing is low-signal.
  - Byte-level corruption would be hard to spot in code review but can break rendering for specific glyph ranges.
  - Very large asset size impacts repository/storage and patch churn.
  - License/compliance must be preserved with upstream Source Han Sans terms.

- **Study notes:**
  - Treat this region as data, not editable source.
  - For analysis, prefer font-aware tools (`tx/cffdump/fonttools`) and render-based validation over textual inspection.
  - If changes are required, regenerate from trusted upstream sources and compare functional output (glyph rendering/coverage), not raw chunk text.
