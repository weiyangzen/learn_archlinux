### `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (chunk `00002/00016`, bytes `262144-524288`)

- **Purpose**
  - Binary cursor-theme asset for the `wait` cursor used by Mutter tests (not executable source code).
  - This chunk appears to be mid-file image payload plus metadata-like records for animated cursor frames.

- **Important symbols/configuration (observed + inference)**
  - No code symbols/functions; data-only.
  - Repeating structured blocks and palette-like ARGB byte patterns suggest multiple cursor images/frames.
  - Repeated numeric patterns (e.g., `0x20`/`0x30`-like dimensions and hotspot-ish small integers) are consistent with Xcursor image entries (inference).

- **Dependencies**
  - Consumed by Xcursor-compatible loaders (toolkits/compositor test environment), not by compiler/linker.
  - Indirectly depends on cursor theme lookup path used by test harness.

- **Integration role**
  - Serves as a fixture under `src/tests/xcursors/default/cursors/` so tests can resolve a known `wait` cursor appearance/animation.
  - Helps validate cursor loading/rendering behavior in a controlled theme set.

- **Risks**
  - Binary corruption is hard to review in diffs and can silently break cursor loading.
  - Frame metadata mismatch (size/hotspot/delay) could cause visual glitches or wrong click hotspot.
  - Endianness/format mistakes during regeneration can make file unreadable by Xcursor loaders.

- **Study notes**
  - Treat this as generated/binary artifact; avoid manual hex edits.
  - For inspection/regeneration: use `file`, `hexdump`, `xcur2png`, `xcursorgen` (or equivalent) and verify hotspot + animation timing.
  - Compare against neighboring chunks/files to confirm full frame set and dimension variants (e.g., likely 32px/48px entries).
