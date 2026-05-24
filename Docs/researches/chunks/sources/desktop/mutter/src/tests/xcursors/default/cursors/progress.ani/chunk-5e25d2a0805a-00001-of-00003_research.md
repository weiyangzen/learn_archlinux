### `sources/desktop/mutter/src/tests/xcursors/default/cursors/progress.ani` (CHUNK `chunk-5e25d2a0805a-00001-of-00003`)

**Purpose**
- Binary test asset for an animated “progress” cursor in Mutter’s `xcursors` test data.
- Used to exercise cursor theme loading/rendering paths, not application logic.

**Important symbols / configuration observed in chunk**
- `RIFF` container with `ACON` type: standard Windows animated cursor format.
- `anih` chunk present: animation header metadata (frame/timing/info fields).
- `LIST` + `fram` chunk present: frame list container.
- Multiple `icon` entries include embedded `PNG` images.
- PNG `IHDR` sizes seen repeatedly: `0x60`, `0x40`, `0x30`, `0x20`, `0x18` (96/64/48/32/24 px), suggesting multi-resolution frame assets.

**Dependencies**
- Depends on consumers that can parse ANI/RIFF + embedded icon/PNG payloads.
- In this repo context, consumed by Mutter test/runtime cursor loading stack (and potentially Xcursor/themed cursor fallback behavior).

**Integration role**
- Sits under test fixture path (`src/tests/.../xcursors/default/cursors`), so it is a golden input asset for cursor behavior validation.
- Likely paired with other cursor files in the same theme fixture to validate scaling and animation handling.

**Risks / fragility**
- Binary assets are easy to corrupt in accidental edits/line-ending conversions.
- Parser-sensitive structure (RIFF chunk sizes, frame ordering, ANI header fields): small corruption can break loading silently.
- Embedded PNG multiplicity increases size and maintenance burden.
- If tests assert exact bytes/checksums, any re-encoding of PNG frames can cause regressions.

**Study notes**
- Treat as opaque fixture unless intentionally regenerating cursor assets.
- For deeper validation, inspect with RIFF/ANI tools (`xxd`, `icotool`, custom RIFF parser) to confirm:
  - frame count/order,
  - per-frame hotspot/metadata,
  - timing fields from `anih`/related chunks,
  - consistency of all embedded PNG resolutions.
- If modifying, preserve deterministic encoding and record checksums to avoid flaky fixture diffs.
