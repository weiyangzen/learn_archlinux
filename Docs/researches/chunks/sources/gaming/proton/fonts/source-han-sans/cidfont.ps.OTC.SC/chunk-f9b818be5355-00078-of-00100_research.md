### CHUNK Notes — `chunk-f9b818be5355-00078-of-00100`
**Source file:** [cidfont.ps.OTC.SC](/home/sansha/Github/learn_archlinux/sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC)

**Purpose**
- This file is a PostScript **CIDFont resource** (`%!PS-Adobe-3.0 Resource-CIDFont`), likely part of Source Han Sans SC font assets used in Proton font packaging.

**What this chunk is**
- Byte range `20185088–20447232` (~`77.20%–78.20%` of file).
- Located inside the large `%%BeginData ... StartData ... %%EndData` block.
- Content is high-entropy/binary-like payload, not readable PostScript operators; likely embedded encoded glyph/program data.

**Important symbols/config seen in file (outside/around this chunk)**
- Header/toolchain marker: `ADOt1write: (1.0.35)`
- DSC/resource markers found by offset:
  - `%%BeginResource` at `136`
  - `%%BeginData` at `14511`
  - `StartData` at `14564`
  - `%%EndData` at `26146844`
  - `%%EndResource` at `26146854`
- CID-related keys near top:
  - `/CIDFontName`
  - `/FontBBox`
  - `/CIDMapOffset`
  - `/CIDCount`
  - `/FDArray`

**Dependencies**
- Requires PostScript CID support (`ProcSet (CIDInit)` declared in header).
- Consumed by font/PostScript tooling rather than source-code runtime logic.

**Integration role**
- Acts as a large static font data asset in `sources/gaming/proton/fonts/source-han-sans/`.
- This chunk appears to be internal font payload data, not metadata/control logic.

**Risks**
- Manual edits are unsafe: tiny byte changes can corrupt the font.
- Text tooling (formatters, newline conversion, charset conversion) can silently break payload.
- Diff/review visibility is low due binary-like data blocks.

**Study notes**
- For future analysis/editing, focus on:
  - Header + DSC section boundaries.
  - CID dictionary keys near file start.
  - Treat `StartData..EndData` as opaque unless using proper font tooling (AFDKO/font tools).

