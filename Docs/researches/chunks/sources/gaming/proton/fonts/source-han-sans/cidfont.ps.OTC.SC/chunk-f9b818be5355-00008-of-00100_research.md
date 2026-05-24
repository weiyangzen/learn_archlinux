### CHUNK Notes — `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (bytes `1835008-2097152`)

- **Purpose (observed in-file):**
  - This file is a **PostScript DSC level 3.0 CIDFont resource** (`%!PS-Adobe-3.0 Resource-CIDFont`), identified as Source Han Sans SC Regular.
  - It appears to package CJK glyph/program data for font rendering in the Proton gaming stack.

- **What this chunk is:**
  - The provided range is **not readable PostScript dictionary text**; it is high-entropy binary-like payload.
  - `StartData` occurs at byte `14564`; this chunk begins at ~`7.02%` of file size and is deep inside the **font data block** (`7.02%` → `8.02%`), consistent with glyph/subroutine/cmap binary sections.

- **Important symbols/configuration (found elsewhere in same file, relevant to interpreting this chunk):**
  - Header keys detected near start:
    - `CIDFontName`, `CIDFontType`, `FontBBox`
    - `CIDMapOffset`, `FDBytes`, `GDBytes`, `CIDCount`, `FDArray`
    - multiple `SubrMapOffset`
    - `StartData`
  - These indicate the binary region is likely addressed via offset tables and FD/CID metadata rather than line-oriented PostScript source.

- **Dependencies / runtime requirements:**
  - `ProcSet (CIDInit)` is declared in document resources, so a PostScript/CID-capable consumer is required.
  - Downstream renderers/parsers must support CID-keyed fonts and associated binary data decoding.

- **Integration role in repository:**
  - Acts as a **static font asset** used by Proton’s font fallback/rendering path for Simplified Chinese (`SC`).
  - Not an executable script/module; integration risk is mostly through packaging, loading, and parser compatibility.

- **Risks / maintenance concerns:**
  - **Opaque chunk:** manual review is low-value; corruption is hard to detect visually.
  - **Binary-in-PS complexity:** tooling that assumes pure text PostScript may fail.
  - **Large asset (~26 MB):** impacts repo size, clone time, and diff ergonomics.
  - **Integrity risk:** small byte changes can break font maps/subr offsets without obvious symptoms.

- **Study notes:**
  - Treat this as a **generated/vendor artifact**.
  - If validation is needed, prefer:
    - structural checks with font/PostScript tools (`otfinfo`, `fontforge`, Ghostscript/CID parsing),
    - checksum/version pinning in build or asset manifests,
    - render smoke tests for CJK glyph coverage.
  - Avoid semantic edits to payload bytes unless regenerating from authoritative upstream source.
