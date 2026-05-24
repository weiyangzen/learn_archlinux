### CHUNK Research Notes — `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (bytes `4456448-4718592`)

**Purpose (chunk-local)**
- This window is inside the large embedded font data region, not human-readable PostScript logic.
- It appears to be high-entropy binary payload used by the CIDFont resource.

**Important symbols/configuration (from file context, not visible in this chunk text)**
- File header identifies a CIDFont resource: `SourceHanSansSC-Regular`, `CIDFontType 0`, `CIDCount 65535`.
- Key config seen near top of file: `/CIDMapOffset 57`, `/FDBytes 1`, `/GDBytes 4`, `/FDArray 18 array`.
- `StartData` begins at byte offset `14564`; this chunk is well inside that payload (~17.04% to ~18.05% of file).

**Dependencies**
- Declares dependency on PostScript procset resource: `CIDInit` (`%%DocumentNeededResources` / `%%IncludeResource`).
- Intended for PostScript/CID-aware consumers in the font packaging/rendering chain (likely consumed during Proton font setup/build steps).

**Integration role**
- Acts as the Simplified Chinese CID font program resource in the repository’s Proton font assets (`source-han-sans` subtree).
- This chunk is part of the data body that backs glyph/CID mapping and drawing data; integration is asset-level, not code-execution logic.

**Risks**
- Treat as binary-like payload despite `.ps` extension: line/text tooling can corrupt it.
- Any normalization, charset conversion, or accidental merge edits in this region can silently break font validity/rendering.
- Large static blob (~25 MB file) increases repo weight and review difficulty.

**Study notes**
- For analysis, separate:
  1. readable prolog/metadata before `StartData`,
  2. opaque payload after `StartData`.
- Use byte-safe inspection (`dd`, `xxd`, `file`, `strings`) and avoid manual edits unless regenerating from authoritative upstream source.
- If provenance validation is needed, compare checksums against upstream Source Han Sans CIDFont artifacts rather than diffing this payload manually.
