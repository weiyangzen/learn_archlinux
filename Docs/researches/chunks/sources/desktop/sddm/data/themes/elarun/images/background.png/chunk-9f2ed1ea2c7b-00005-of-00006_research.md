## CHUNK Notes — `sources/desktop/sddm/data/themes/elarun/images/background.png` (bytes `1048576-1310720`)

### Purpose
- This chunk is part of the **PNG raster data stream** for the `elarun` SDDM theme background image.
- It does not contain readable source/config logic; it contributes compressed pixel data used at render time.

### Important symbols / configuration in this chunk
- No code symbols, keys, or textual settings are present in this byte window.
- Structurally, this file is PNG with:
  - `IHDR` present (image metadata)
  - many `IDAT` chunks (compressed image payload; this chunk lies inside that region)
  - terminal `IEND`
- Verified file-level metadata:
  - PNG, non-interlaced, RGBA, `2560x1600`
  - file size: `1,489,068` bytes

### Dependencies
- Runtime dependency is the **PNG decoder path** used by SDDM/Qt/theme loader.
- Build-time dependency is effectively none for this chunk itself (static binary asset), but theme packaging/install must preserve binary integrity.

### Integration role
- Acts as a visual asset for the login theme background.
- Loaded by the `elarun` theme during greeter rendering; this chunk is one segment of that image’s compressed data.
- Because it is an image payload segment, it has **no independent semantic meaning** outside the full PNG.

### Risks
- Any byte-level edits here can corrupt decompression/CRC and break image loading.
- Large RGBA background (`2560x1600`) may increase memory/IO cost on low-resource systems.
- Visual regressions (banding, alpha artifacts, scaling blur) are possible if re-encoded with different compression/filter settings.

### Study notes
- Treat this as **binary asset territory**, not source code review territory.
- For future analysis, inspect full-file chunk table (`IHDR/IDAT/IEND` boundaries, CRC validation) rather than raw byte dumps.
- If optimization is needed: regenerate from source artwork and compare size/quality/perf rather than patching raw bytes.
