## `sources/desktop/gtk/tests/marble.xpm` (CHUNK `00001/00002`)
### Purpose
Large XPM test asset (`granite07`) with a 384x384 grayscale texture.  
This chunk also includes non-XPM-looking trailing payload after `};`, suggesting the fixture may be testing parser boundary/robustness behavior.

### Important symbols/configuration
- `static char *granite07[] = { ... }`
- XPM header:
  - `width=384`, `height=384`
  - `num_colors=16`
  - `chars_per_pixel=1`
- Palette is grayscale:
  - `.` `#` `a..n` mapped from `#000000` to `#ffffff`
- Pixel data: very large 1-char-per-pixel raster lines.
- After array close, payload starts with FITS-like header keys:
  - `SIMPLE`, `BITPIX`, `NAXIS`, `NAXIS1`, `NAXIS2`, `HISTORY`, `END`
  - followed by long binary/control-character-heavy text.

### Dependencies
- XPM decoding path in GTK/GdkPixbuf test stack.
- File I/O and parser behavior around mixed/extra trailing data.

### Integration role
- Test fixture under `gtk/tests`, likely consumed by image-loading tests.
- Inference: mixed valid XPM + trailing garbage likely exercises strict-vs-tolerant parsing and end-of-image detection.

### Risks
- Trailing non-text/binary-like content can break editors, linters, or tooling that assume clean text files.
- Parser security/stability risk surface: incorrect termination handling could cause over-read, malformed parse, or non-deterministic test outcomes.
- Large inline raster content increases repo noise and diff difficulty.

### Study notes
- Confirm in chunk `00002/00002` whether trailing payload continues or terminates cleanly.
- Trace test references to `marble.xpm` to verify expected pass/fail semantics (accept valid prefix vs reject whole file).
