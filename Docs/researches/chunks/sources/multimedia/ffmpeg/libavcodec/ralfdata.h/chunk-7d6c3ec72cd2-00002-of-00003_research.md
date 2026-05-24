## CHUNK: `sources/multimedia/ffmpeg/libavcodec/ralfdata.h` (bytes 262144–524288)

### Purpose
This chunk is part of FFmpeg’s static RA144/RA288 (RALF) decoder data tables. In this byte range, the content is overwhelmingly from the large `long_codes_def` table used to build VLC/Huffman decoding tables at runtime.

### Important Symbols / Configuration
- File-level constants (defined earlier in file, relevant to this chunk’s structure):
  - `LONG_CODES_ELEMENTS = 441`
  - Other related families exist in same header (`short_codes`, `filter_coeffs`, `bias`, etc.), but this chunk maps into the long-code region.
- Main table in this area:
  - `static const uint8_t long_codes_def[3][125][224]`
- Data format appears as packed per-entry descriptors (`uint8_t` rows), with recurring terminal/padding bytes (often ending in `0x00, 0x00, 0x00`).

### Dependencies
- Consumed by `sources/multimedia/ffmpeg/libavcodec/ralf.c`.
- `ralf.c` passes these arrays into `init_ralf_vlc(...)` to construct VLC decode tables:
  - `short_codes_def[i][j]` with `SHORT_CODES_ELEMENTS`
  - `long_codes_def[i][j]` with `LONG_CODES_ELEMENTS` (this chunk’s main role)

### Integration Role
- This is immutable codec model data, not algorithmic code.
- Decoder startup/initialization reads these tables to generate fast VLC lookup structures.
- Runtime decode correctness depends directly on these bytes matching the RealAudio bitstream spec/profile variants (`[3]` dimension).

### Risks
- High regression risk if edited manually: a single byte change can corrupt symbol decoding.
- Hard to review semantically in isolation because rows are dense numeric encodings with minimal local annotation.
- Data-heavy header increases maintenance burden and binary/data footprint.

### Study Notes
- Treat this chunk as **compiled knowledge data** rather than logic.
- For understanding behavior, focus on call sites in `ralf.c` (`init_ralf_vlc` usage) and how entry counts (`LONG_CODES_ELEMENTS`) drive parsing.
- If validating or refactoring, prefer generation/verification scripts or golden vectors over manual diff inspection.
