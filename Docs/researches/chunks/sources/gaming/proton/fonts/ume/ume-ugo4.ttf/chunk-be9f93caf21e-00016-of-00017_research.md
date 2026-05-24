### CHUNK: `sources/gaming/proton/fonts/ume/ume-ugo4.ttf` (bytes `3932160-4194304`)

**Purpose (from this chunk)**
- This is the tail region of a TrueType font asset.
- It contains mostly binary table data plus readable metadata, indicating this chunk is part of font indexing/mapping and naming metadata rather than drawable glyph outlines.

**Important symbols / configuration seen**
- Embedded naming/license strings are visible:
  - `Author: HORAI Wataru`
  - `Ume UI Gothic`
  - `Ume-UI-GothicRegular`
  - License text granting broad use/copy/distribution and “AS IS” warranty disclaimer.
- Large dense mapping-like blocks (long numeric/offset sequences and `x:y` style fragments) suggest character-to-glyph mapping/index tables are present in this region.

**Dependencies**
- As a `.ttf`, it is consumed by font rasterization/layout stacks (e.g., FreeType/fontconfig/Pango/HarfBuzz depending on runtime).
- In this repo path (`proton/fonts/ume`), it likely acts as a bundled font fallback/input for game text rendering under Proton.

**Integration role**
- This chunk appears to support lookup behavior (metadata + mapping tables), which is critical for correct Unicode/CJK glyph resolution at runtime.
- It is not human-maintained source; it is a compiled binary asset.

**Risks**
- Binary edits here are high-risk: easy to corrupt internal offsets/checksums and break font loading.
- License text must remain traceable in distribution workflows.
- If this is the only source artifact, reproducible rebuilds of the exact font binary may be difficult.

**Study notes**
- For precise table attribution, inspect full file with `ttx -l` / `ttx -t name -t cmap -t post`.
- Validate integrity with `ftvalid`/`ots-sanitize` and runtime with `fc-scan` + sample render tests.
- If modifications are needed, regenerate from authoritative font sources rather than patching bytes directly.
