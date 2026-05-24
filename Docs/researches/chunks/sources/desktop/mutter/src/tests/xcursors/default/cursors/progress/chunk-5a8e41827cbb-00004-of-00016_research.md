### CHUNK Notes — `sources/desktop/mutter/src/tests/xcursors/default/cursors/progress` (bytes `786432-1048576`)

**Purpose**
- This chunk is binary cursor asset data (not source code), likely part of the animated `progress` cursor used by Mutter’s test cursor theme fixture.

**Important symbols/configuration (observed in-byte patterns)**
- Repeating little-endian chunk headers match Xcursor image chunks (`type` pattern consistent with `0xfffd0002`).
- Repeated nominal size values appear as `0x30` and `0x40` (48px / 64px variants).
- Repeated image metadata fields are consistent with: `width`, `height`, `xhot`, `yhot`, `delay` (e.g., `48x48` with small hotspot values and `delay` around `16` ms; similarly for `64x64`).
- Payload is mostly dense ARGB pixel data with grayscale/alpha-heavy values, repeated in many blocks, indicating animation frames.

**Dependencies**
- Consumed by Xcursor parsers/loaders (e.g., libXcursor-compatible readers in compositor/test runtime).
- Likely generated from source images via `xcursorgen` or equivalent tooling before being committed.

**Integration role**
- Serves as golden test input under `src/tests/xcursors/default/cursors/`, enabling deterministic cursor loading/rendering behavior in tests.

**Risks**
- Binary format is hard to review; corruption is easy to introduce and hard to spot in diffs.
- Header/metadata mismatch (size, hotspot bounds, delay) can break animation or rendering.
- This chunk is a partial view only, so full-file header/TOC integrity cannot be validated from this slice alone.

**Study notes**
- For deeper validation: dump chunk table and frame metadata (size/hotspot/delay) with an Xcursor parser or `xcursorgen` tooling.
- Verify hotspot bounds (`xhot<=width`, `yhot<=height`) and consistent frame timing across all frames/sizes.
