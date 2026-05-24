# Research: sources/security/gnupg/artwork/gnupg-logo-new.svg

Source group: `group-026418-b329f68eead9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/artwork/gnupg-logo-new.ai`
- **Purpose**: Adobe Illustrator source saved as PDF-compatible `.ai` for the “new” GnuPG logo artwork.
- **Important symbols/config**:
  - PDF wrapper objects (`Catalog`, `Pages`, `Page`, `Metadata`, embedded `Thumb`).
  - Illustrator private blocks (`AIMetaData`, `AIPrivateData1..4`, `RoundtripVersion`, `CreatorVersion`).
  - Embedded font resource `CastleT-Book` (`TT0`).
  - XMP metadata: title `logo`, creator `Adobe Illustrator CS2`, timestamped `2006-12-02`.
- **Dependencies**: Adobe Illustrator/PDF tooling for full-fidelity editing; consumers need PDF/AI support and embedded font handling.
- **Integration role**: High-fidelity master-like design asset for print/export pipelines.
- **Risks**:
  - Large opaque binary/stream-heavy format; poor diffability and reviewability.
  - Tool/version lock-in (Illustrator-specific private data).
- **Study notes**: Treat as canonical artwork blob; avoid manual edits outside vector tools.

---

### `sources/security/gnupg/artwork/gnupg-logo-new.eps`
- **Purpose**: Encapsulated PostScript export of the same/new logo for print workflows.
- **Important symbols/config**:
  - Header: `%!PS-Adobe-3.0 EPSF-3.0`, `%%BoundingBox: 43 151 806 477`, `%%Creator: CorelDRAW 12`.
  - Includes large `wCorel12Dict` procset (Corel-generated PS utility library).
  - CMYK fills used repeatedly (`0.87 0.29 0.00 0.13 k`).
  - Text rendered with `CastleT-Book` glyph instructions (`GnuPG` paths/text placement).
- **Dependencies**: PostScript interpreter (Ghostscript/printers), EPS-capable layout tools.
- **Integration role**: Print/publication interchange format.
- **Risks**:
  - Very verbose generated PS; hard to hand-maintain.
  - PostScript execution surface (not safe to treat as plain text input in untrusted contexts).
- **Study notes**: Keep as export artifact; regenerate from editable source when updating design.

---

### `sources/security/gnupg/artwork/gnupg-logo-new.svg`
- **Purpose**: SVG vector version of the “new” logo (web/document-friendly).
- **Important symbols/config**:
  - Canvas: `width="297mm" height="210mm" viewBox="0 0 297 210"`.
  - Embedded SVG font `CastleT` with glyph outlines (`G`, `P`, `n`, `u`).
  - CSS classes: `.fil0 { fill:#0093DD }`, `.fil1 { fill:white }`.
  - Group/layer id `Ebene_x0020_1`; many path objects + two `GnuPG` text elements.
- **Dependencies**: SVG renderer; embedded SVG font support (varies by browser/tool).
- **Integration role**: Scalable logo asset for docs/web/packaging.
- **Risks**:
  - SVG-font support inconsistencies can alter text appearance.
  - Corel-generated path verbosity increases merge noise.
- **Study notes**: Prefer path-converted text for maximum rendering portability if future edits are needed.

---

### `sources/security/gnupg/artwork/gnupg-logo.svg`
- **Purpose**: Another SVG logo variant (single-row layout; includes Inkscape metadata).
- **Important symbols/config**:
  - Canvas: `width="675" height="220" viewBox="0 0 190.50001 62.08889"`.
  - Heavy namespace/metadata (`sodipodi`, `inkscape`, guides/grid).
  - Embedded `CastleT` SVG font and one `GnuPG` text element.
- **Dependencies**: SVG tooling; font/rendering behavior as above.
- **Integration role**: Likely cleaner/alternate production logo for direct embedding.
- **Risks**:
  - Editor-specific metadata bloat complicates diffs.
  - Embedded-font dependence may still affect deterministic rendering.
- **Study notes**: Good candidate for normalization/minification if reproducible outputs are required.

---

### `sources/security/gnupg/artwork/gnurieg.png`
- **Purpose**: Raster logo/image asset (`PNG`) converted from GIF lineage.
- **Important symbols/config**:
  - `tEXt Software: gif2png 2.4.7`.
  - `tEXt Comment: GifBuilder 0.5 by Yves Piguet`.
  - Contains GIF-related extension markers preserved in converted data.
- **Dependencies**: Any PNG-capable renderer.
- **Integration role**: Legacy/static bitmap fallback asset.
- **Risks**:
  - Resolution-bound; not ideal for scaling/print.
  - Binary-only history; no editable vector structure.
- **Study notes**: Use only where raster is required; prefer SVG/EPS for scalable outputs.

---

### `sources/security/gnupg/artwork/gpglogo.eps.gz`
- **Purpose**: Gzip-compressed EPS archive (`gpglogo.eps` compressed for storage/distribution).
- **Important symbols/config**:
  - Gzip header indicates original filename `gpglogo.eps`.
  - Content not directly inspectable without decompression.
- **Dependencies**: `gunzip` + EPS/PostScript toolchain.
- **Integration role**: Compressed legacy print asset.
- **Risks**:
  - Opaque in review until decompressed.
  - Easy to drift from other logo variants if not regenerated consistently.
- **Study notes**: Decompress before analysis/comparison; keep checksums or regeneration notes.

---

### `sources/security/gnupg/artwork/gpglogo.fig`
- **Purpose**: Xfig editable source for older GPG logo composition.
- **Important symbols/config**:
  - Header: `#FIG 3.2`, `Landscape`, `Metric`, `A4`.
  - Custom color entries (`0 32 ...` through `0 36 ...`).
  - Compound object includes:
    - Ellipse/circle primitives.
    - External bitmap reference: `tmp/gnu1.jpg`.
    - Many per-letter text objects with rotations (e.g., characters forming curved words).
- **Dependencies**: Xfig-compatible editor; **external file** `tmp/gnu1.jpg` must exist.
- **Integration role**: Historical editable source for legacy logo construction.
- **Risks**:
  - Non-portable external path (`tmp/gnu1.jpg`) can break reproducibility.
  - Fine-grained per-character placement is fragile to edit.
- **Study notes**: If preserving/editing, vendor the referenced bitmap or migrate to self-contained SVG.

