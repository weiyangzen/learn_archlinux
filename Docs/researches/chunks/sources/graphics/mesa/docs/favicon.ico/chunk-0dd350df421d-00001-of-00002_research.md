### `sources/graphics/mesa/docs/favicon.ico` (chunk `0dd350df421d-00001-of-00002`)

**Purpose**
- Binary favicon asset for Mesa docs.
- Provides browser/UI icon images at multiple sizes in a single `.ico` container.

**Important symbols / configuration observed**
- ICO signature appears at start: `00 00 01 00` (icon file).
- Directory appears to contain multiple image entries (count byte pattern suggests many variants).
- Embedded PNG stream is visible (`89 50 4E 47`, `IHDR`, `IDAT`, `IEND`).
- The visible `IHDR` indicates a `256x256` RGBA image (`8-bit`, color type `6`), consistent with modern high-res favicon entries.
- Entry fields around the header suggest `32-bpp` style icon payloads (common ARGB favicon format).

**Dependencies**
- Consumed by browsers and OS icon loaders that parse `.ico` (and embedded PNG-in-ICO).
- No code-level runtime dependency; this is static data.

**Integration role**
- Used as the docs site favicon / tab icon.
- Multi-size container allows different render targets (tab, bookmarks, high-DPI surfaces) without extra requests.

**Risks**
- Binary asset in repo is hard to diff/review.
- If malformed or with missing fallback sizes, some user agents may show blurry/default icon.
- Large/bloated icon payload can add minor static asset weight.
- Potential drift risk if source artwork is not tracked (difficult regeneration).

**Study notes**
- Treat as generated/media, not hand-edited source.
- For verification, parse with an ICO inspector (`icotool`, ImageMagick identify, or browser devtools) to confirm exact size list and formats.
- For future maintenance, keep original editable source (SVG/PNG master) alongside generation instructions.
