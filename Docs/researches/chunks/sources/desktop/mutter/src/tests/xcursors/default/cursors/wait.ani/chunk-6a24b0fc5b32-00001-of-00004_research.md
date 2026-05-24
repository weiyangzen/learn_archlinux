### Chunk Notes — `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait.ani` (partial)

**Purpose**
- Binary animated cursor asset (`.ani`) used as a test fixture for Mutter’s cursor-loading path (especially animated cursor parsing/rendering).

**Important structures seen in this chunk**
- `RIFF ... ACON`: confirms Windows ANI container.
- `anih` chunk present with values consistent with:
  - header size `0x24`
  - `cFrames = 0x3c` (60)
  - `cSteps = 0x3c` (60)
  - `cBitCount = 0x20` (32-bit)
  - `cPlanes = 1`
  - `jifRate = 0x10` (16)
  - `flags = 1` (icon/cursor frame format)
- `LIST ... fram` plus many `icon` subchunks.
- Each `icon` payload appears to contain CUR/ICO-style multi-size images with embedded PNG data.
- Repeated PNG `IHDR` sizes visible: `96x96`, `64x64`, `48x48`, `32x32`, `24x24` (multiple frame variants).

**Dependencies / format expectations**
- Depends on ANI/RIFF parsing plus CUR/ICO directory parsing plus PNG decoding.
- In practice this exercises loader behavior across nested formats (ANI → icon frame → PNG image).

**Integration role**
- Acts as “real-world” animated wait-cursor input for tests under `src/tests/xcursors/default/cursors/`.
- Validates that Mutter can consume animated cursor frames and per-size variants.

**Risks / review concerns**
- Binary fixture is opaque in normal code review (no semantic diff).
- Parser-safety surface is broad: RIFF chunk sizes/offsets, CUR hotspots, PNG decode paths.
- Large/repeated embedded frame data can hide subtle corruption unless tooling validates structure.

**Study notes**
- Because this is only chunk `1/4`, optional ANI chunks (`rate`, `seq `) may exist later and are not confirmed here.
- Useful follow-up tooling: RIFF chunk dump + ANI header parser + CUR directory validator + PNG header scan to verify frame count, timing, and hotspot consistency end-to-end.
