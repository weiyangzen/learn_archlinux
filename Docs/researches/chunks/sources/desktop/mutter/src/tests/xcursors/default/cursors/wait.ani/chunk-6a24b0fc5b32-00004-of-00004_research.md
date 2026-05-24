## CHUNK Notes — `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait.ani` (bytes `786432-953704`)

### Purpose
- This chunk is binary cursor asset data, not executable source.
- It appears to be part of an animated cursor (`.ani`) test fixture for the `wait` cursor in Mutter’s test cursor theme.

### Important symbols / configuration (observed in chunk)
- Repeated embedded `PNG` payloads are visible (`IHDR`, `IDAT`, `IEND`).
- Multiple image dimensions are present in embedded PNG headers, including `0x60` (96), `0x40` (64), `0x30` (48), `0x20` (32), and `0x18` (24).
- Repeated `icon`-like metadata blocks and small binary tables appear between PNG blobs, consistent with frame/size directory records.
- No human-readable code symbols, constants, or test names are present in this chunk.

### Dependencies
- Depends on whatever cursor-loading/parsing path Mutter tests use for `.ani` and embedded PNG cursor frames.
- Indirectly depends on image/cursor decoding behavior (likely through platform/libs used by Mutter tests), but this chunk itself is pure data.

### Integration role
- Acts as fixture input for cursor parsing/rendering tests.
- The many embedded PNGs suggest this file tests handling of:
  - Multi-size cursor images.
  - Animated/multi-frame cursor content.
  - Possibly repeated frame groups for scale/variant coverage.

### Risks
- Binary fixture corruption is hard to review and can silently break tests.
- Large embedded assets increase repository size and diff noise.
- If parser behavior changes (or library decoding changes), this fixture may trigger brittle/failing tests without obvious textual diff clues.

### Study notes
- This is the final chunk and mostly contains repeated PNG frame data; higher-level ANI container headers/control fields are likely in earlier chunks.
- Best follow-up for full understanding: inspect earlier bytes for top-level ANI/RIFF structure (frame count, sequence/rate/hotspot records).
