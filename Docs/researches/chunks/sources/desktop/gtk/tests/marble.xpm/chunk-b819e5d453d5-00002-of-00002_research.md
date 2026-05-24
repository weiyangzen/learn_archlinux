## CHUNK: `sources/desktop/gtk/tests/marble.xpm` (`chunk-b819e5d453d5-00002-of-00002`)

### Purpose
This file is an XPM image fixture (`granite07`) used by GTK test code (likely image/pixbuf parsing or rendering tests).

### Important symbols/configuration
- Declared image table: `static char *granite07[]`.
- XPM header (from file start): `384 x 384`, `16` colors, `1` char/pixel.
- Palette uses single-character symbols (`.`, `#`, `a`-`n`) mapped to grayscale hex colors.

### What this chunk specifically shows
- This tail chunk is largely **not valid XPM row content**.
- It contains control characters, replacement-glyph bytes (`�`), and long runs of NULs.
- The file has an embedded non-XPM block after the XPM terminator `};`, including:
  - `SIMPLE`, `BITPIX`, `NAXIS`, `END` (FITS-like header text).
- Measured facts from local inspection:
  - File length: `302023` bytes.
  - `};` is followed by `SIMPLE` near byte `149380`.
  - First NUL appears near byte `152502`.
  - Total NUL bytes: `3803`.

### Dependencies and integration role
- Depends on consumers that load/parse XPM test assets.
- In test integration, this should be a stable deterministic image input; binary tail contamination can change parser behavior.

### Risks
- Corrupted/concatenated tail can cause:
  - parse failures in strict loaders,
  - inconsistent behavior across parser implementations,
  - accidental fuzz-like input where a clean fixture is expected.
- Tooling treats file as binary (`rg` reports NUL), which can break text-oriented test tooling and diffs.

### Study notes
- Expected clean fixture likely ends at `};`; everything after appears accidental unless this is intentionally malformed-input coverage.
- Next validation step: check test references to confirm whether this file is intended as a normal fixture or a corruption/fuzz case.
