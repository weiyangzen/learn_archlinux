## CHUNK Notes — `sources/desktop/mutter/src/tests/xcursors/default/cursors/progress.ani` (`chunk-5e25d2a0805a-00003-of-00003`)

- **Purpose:** Binary test asset for the `progress` animated cursor in Mutter’s `xcursors/default` test theme.
- **Chunk scope:** This tail chunk (`524288–777108`) is mostly frame payload, not high-level headers.

- **Important symbols/configuration observed:**
- `progress.ani` is a **RIFF animated cursor** (`ACON`) file.
- Repeated `icon` blocks are present in this range (many frame records).
- Each `icon` block contains an embedded cursor-image bundle with PNG subimages (`IHDR`/`IDAT`/`IEND` sequences).
- A sampled `icon` header near the end shows `type=2` and `count=5` (CUR-style directory), with entries for sizes consistent with `96x96`, `64x64`, `48x48`, `32x32`, `24x24`.
- Directory fields appear to include per-size hotspot/offset metadata (CUR-style layout), followed by PNG data.

- **Dependencies:**
- Consumer must support **ANI (RIFF/ACON)** parsing.
- Frame decoding depends on **CUR/ICO-style icon directory** parsing and **PNG** decoding.
- Used by Mutter cursor-loading tests via the default test cursor theme.

- **Integration role:**
- Serves as fixture data to validate animated cursor handling (name `progress`) in test runs.
- Coexists with other cursor fixtures (`.cur`, aliases) under the same theme tree.

- **Risks / maintenance concerns:**
- Opaque binary: hard to review in diffs; easy to corrupt offsets/hotspots accidentally.
- Parser sensitivity: malformed `icon` directory or PNG boundaries can silently break cursor loading paths.
- Asset size/repetition: many embedded frame blocks increase repository weight and test artifact churn.

- **Study notes:**
- This chunk begins inside compressed image bytes, then transitions into repeated `icon`+PNG frame records.
- Fast inspection commands for future work: `file`, `strings`, `grep -abo` (PNG/icon offsets), `xxd` at targeted offsets.
- If edits are needed, prefer regeneration from a source animation/toolchain rather than manual hex edits.
