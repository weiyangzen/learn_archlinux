## `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (CHUNK `0-262144`)

**Purpose**
- PostScript CIDFont resource for **Source Han Sans SC Regular** (Simplified Chinese), likely used as a packaged CJK font payload in Proton’s font set.
- Encodes font metadata, CID/FD structure, and embedded binary glyph/program data.

**Important symbols / configuration seen in this chunk**
- Resource/type headers:
  - `%!PS-Adobe-3.0 Resource-CIDFont`
  - `%%IncludeResource: ProcSet (CIDInit)`
  - `%%BeginResource: CIDFont (SourceHanSansSC-Regular)`
- Core identity:
  - `/CIDFontName /SourceHanSansSC-Regular`
  - `/CIDFontVersion 2.004`
  - `/CIDFontType 0`
  - `/CIDSystemInfo` = `Registry (Adobe)`, `Ordering (Identity)`, `Supplement 0`
- Geometry / metadata:
  - `/FontBBox {-1002 -1048 2928 1808}`
  - `/FullName (Source Han Sans Simplified Chinese Regular)`
  - `/FamilyName (Source Han Sans Simplified Chinese)`
  - `/Weight (Regular)`
  - `/FSType 0`
- CID/FD table parameters:
  - `/CIDMapOffset 57`
  - `/FDBytes 1`
  - `/GDBytes 4`
  - `/CIDCount 65535`
  - `/FDArray 18 array` with multiple sub-font dicts (`Alphabetic`, `AlphabeticDigits`, `Bopomofo`, `Dingbats`, `HWidth`, `Ideographs`, `Kana`, etc.).
- Hinting/private dict values per FD:
  - `/BlueValues`, `/OtherBlues`, `/StdHW`, `/StdVW`, `/StemSnapH`, `/StemSnapV`
  - Some FDs set `/LanguageGroup 1` and `/RndStemUp false`
  - `/OtherSubrs ... executeonly|bind` blocks for Type1/CID procedures.
- Binary payload start:
  - `%%BeginData: 26132298 Binary Bytes`
  - `(Binary) 26132269 StartData ...` followed by dense binary/encoded stream.

**Dependencies**
- Requires PostScript `CIDInit` procset and CID-aware font interpreter.
- Relies on Type1-style private dict/hinting semantics in FD entries.
- Upstream font provenance appears Adobe Source Han Sans.

**Integration role**
- Acts as a low-level font resource file in Proton’s bundled font tree (`source-han-sans`), probably for CJK glyph coverage/fallback during game/UI rendering.

**Risks / maintenance concerns**
- Extremely large embedded binary segment; manual edits are high-risk and likely to corrupt offsets/maps.
- Structural fields (`CIDMapOffset`, `FDBytes`, `GDBytes`, `CIDCount`, FD order) are tightly coupled to binary payload.
- License/trademark strings are embedded; redistribution/compliance should be preserved.
- Renderer compatibility risk if toolchains/interpreters no longer fully support this CID/Type1-flavored resource path.

**Study notes**
- This chunk is only the file start + early binary region; footer/trailer validation is not visible here.
- Treat binary region as opaque; use font tooling for inspection/conversion (not text editing).
- If auditing integrity, verify full-file parse and byte-count consistency against `%%BeginData` declarations.
