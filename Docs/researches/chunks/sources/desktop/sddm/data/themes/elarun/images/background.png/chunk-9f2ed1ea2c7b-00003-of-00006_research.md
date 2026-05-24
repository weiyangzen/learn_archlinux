### CHUNK Notes — `sources/desktop/sddm/data/themes/elarun/images/background.png` (bytes `524288-786432`)

- **Purpose (inferred from path):** Static background image asset for the SDDM `elarun` theme login screen.
- **What this chunk shows:** High-entropy binary PNG payload, including repeated `IDAT` markers, indicating this is part of the compressed pixel-data stream (not human-readable source).
- **Important symbols/config in this chunk:** No theme variables or code symbols are visible here; only PNG internal chunk structure (`IDAT`) appears.
- **Dependencies:** Consumed by the SDDM theme runtime via Qt image loading/PNG decoding (`QImage`/image plugins, libpng/zlib stack).
- **Integration role:** Visual backdrop asset referenced by theme layout/QML; affects login UI appearance and startup rendering cost.
- **Risks:**
  - Binary blob is not review-friendly; meaningful diffs are hard.
  - Manual edits at byte level can corrupt PNG chunk/CRC structure.
  - Large image assets may increase memory/IO cost during greeter startup.
- **Study notes / next checks:**
  - Inspect full file headers/metadata with `file`, `pngcheck -v`, `identify`, `exiftool`.
  - Confirm dimensions/colorspace/alpha and whether multiple `IDAT` chunks are expected.
  - If size/perf matters, test lossless optimization (`oxipng`/`zopflipng`) and verify theme rendering afterward.
