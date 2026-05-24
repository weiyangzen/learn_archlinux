### CHUNK `chunk-f9b818be5355-00020-of-00100` (partial binary region of `cidfont.ps.OTC.SC`)

Source file: [sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC](/home/sansha/Github/learn_archlinux/sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC)

- **Purpose**
  - This chunk is opaque font-program payload inside a CID-keyed PostScript font resource (`%!PS-Adobe-3.0 Resource-CIDFont`) for **Source Han Sans SC Regular**.
  - The bytes are high-entropy/non-text, consistent with encoded/encrypted Type 1/CID charstring/subroutine data rather than human-readable PostScript logic.

- **Where this chunk sits**
  - File size: `26,146,874` bytes.
  - `%%BeginData` at byte `14,511`, `%%EndData` at byte `26,146,844`.
  - Chunk range (`4,980,736–5,242,880`) is fully inside that data block.

- **Important symbols/configuration (from same file context)**
  - `/CIDFontName /SourceHanSansSC-Regular`
  - `/CIDFontType 0`
  - `/CIDSystemInfo` with `Registry (Adobe)`, `Ordering (Identity)`, `Supplement 0`
  - `/CIDCount 65535`
  - `/FDArray 18 array`
  - `/CIDMapOffset 57`, `/FDBytes 1`, `/GDBytes 4`
  - Multiple font dicts/private dicts (`/Private`, `/SubrCount`, `/SubrMapOffset`) and many `RD` / `-|` markers, indicating embedded binary charstring/subr streams.

- **Dependencies**
  - PostScript `CIDInit` procset (`%%DocumentNeededResources: ProcSet (CIDInit)`).
  - A renderer/toolchain that understands Adobe CID/Type 1 conventions.
  - Upstream Source Han Sans asset packaging used by Proton’s font set.

- **Integration role**
  - Provides glyph program data for SC (Simplified Chinese) rendering path in Proton’s bundled Source Han Sans font resources.
  - This is not standalone code; it is a data asset consumed by font engines at runtime.

- **Risks**
  - Any byte-level corruption in this region can break parsing or glyph rendering for large CID ranges.
  - Very hard to review manually; semantic diffs are poor without font-aware tooling.
  - Partial extraction/chunk viewing cannot validate glyph correctness or mapping integrity.

- **Study notes**
  - Treat this chunk as **binary font payload**, not editable text.
  - For meaningful analysis, inspect with font-aware tools (CID/Type1 dump/disassembly) and compare generated structures, not raw hex.
  - Verify integrity with deterministic checksum + render smoke tests (representative SC text) after any change.
