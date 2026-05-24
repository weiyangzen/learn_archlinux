### `sources/security/gnupg/doc/gnupg-badge-openpgp.eps` (chunk 1/3)

- **Purpose**
  - Encapsulated PostScript (EPS) image asset for an OpenPGP/GnuPG badge, likely for documentation/print-style outputs.
  - This chunk is mostly file header + start of encoded pixel payload.

- **Important symbols/configuration**
  - Header metadata:
    - `%!PS-Adobe-3.0 EPSF-3.0`
    - `%%Creator: GIMP PostScript file plugin V 1.10`
    - `%%CreationDate: Thu May 4 10:58:15 2000`
    - `%%BoundingBox: 14 14 250 250`
    - `%%LanguageLevel: 2`
  - PostScript setup:
    - `10 dict begin` (local dictionary to avoid symbol conflicts)
    - Coordinate transforms via `translate` / `scale`
  - Image definition:
    - `491 491 8` (width, height, 8-bit samples)
    - Matrix: `[ 491 0 0 491 0 0 ]`
    - Channel buffers: `/rstr 491 string def`, `/gstr ...`, `/bstr ...`
    - Per-channel decoders: `ASCII85Decode` + `RunLengthDecode`
    - Render op: `colorimage true 3`

- **Dependencies**
  - Requires a PostScript Level 2 interpreter supporting:
    - `colorimage`
    - `ASCII85Decode`
    - `RunLengthDecode`

- **Integration role**
  - Non-source executable logic; this is a static art asset in `doc/`.
  - Expected to be consumed by document toolchains that embed EPS (e.g., PS/PDF build paths).

- **Risks / maintenance concerns**
  - Large encoded blob is fragile to manual edits; easy to corrupt rendering.
  - Legacy generator/plugin (GIMP PS plugin from 2000) may reduce reproducibility.
  - EPS/PostScript parsing can be sensitive across renderers; output consistency may vary.

- **Study notes**
  - Chunk 1 shows structure and decode pipeline, but not full payload completion or EOF.
  - For deeper validation, inspect remaining chunks for:
    - complete `%%EndData`/trailer
    - any additional drawing commands beyond raster `colorimage`
    - exact final data length vs declared `%%BeginData: 538041 ASCII Bytes`.
