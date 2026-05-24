## CHUNK Notes: `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (bytes `786432-1048576`)

**Purpose**
- This chunk is binary cursor asset data (not source code), likely part of an Xcursor-format animated `wait` cursor used by Mutter tests for default cursor-theme behavior.

**Important observed structure / configuration**
- Repeating little-endian integer patterns strongly suggest repeated image-frame records.
- Visible parameter-like tuples include:
  - `0x30 x 0x30` (48x48) with hotspot around `0x16,0x16` (22,22), delay-like field `0x10`.
  - `0x40 x 0x40` (64x64) with hotspot around `0x1e,0x1d` (30,29), delay-like field `0x10`.
- Large repeated pixel blocks and grayscale-like ramps indicate many frames at one or more sizes (typical for animated “wait” cursors with multiple DPIs).

**Dependencies**
- Consumed by cursor-loading code in stack layers that parse Xcursor assets (theme loader/compositor/input cursor path).
- Not directly executable; validity depends on binary format expectations of Xcursor consumers.

**Integration role**
- Test fixture asset under Mutter’s cursor test data tree.
- Used to verify behavior for default `wait` cursor lookup/rendering/animation timing rather than algorithmic logic.

**Risks / fragility**
- Binary fixture is opaque in code review; accidental corruption is easy and hard to diff meaningfully.
- Hotspot/delay mismatches can cause subtle visual regressions (misaligned click point, wrong animation speed).
- Cross-size frame consistency (48 vs 64) can drift if regenerated incorrectly.

**Study notes**
- To fully validate, inspect with `xcursorgen`/`Xcursor` tooling or a parser that prints frame metadata (size, hotspot, delay, frame count).
- For future maintainability, keep a generated manifest (frame count + per-frame metadata hash) alongside binary fixtures.
