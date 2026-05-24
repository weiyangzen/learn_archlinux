### `sources/desktop/mutter/src/tests/xcursors/default/cursors/progress` (chunk-5a8e41827cbb-00001-of-00016)

- **Purpose**
  - Binary Xcursor asset for the `progress` pointer in Mutter’s test cursor theme (`tests/xcursors/default`).
  - This is test data, not source code; it validates cursor loading/rendering behavior.

- **Important symbols / configuration observed**
  - Starts with `Xcur` magic, consistent with the Xcursor file format.
  - Large table-of-contents-like region appears at the start, with many entries pointing to image payload offsets.
  - Repeated subtype-like values strongly suggest multiple nominal sizes (e.g., `0x18`, `0x20`, `0x30`, `0x40`, `0x60` => likely 24/32/48/64/96 px classes).
  - Many repeated image blocks imply an **animated** progress cursor (multiple frames per size).

- **Dependencies**
  - Consumed by Xcursor-compatible loaders (libXcursor/X11 cursor stack and Mutter test infrastructure).
  - Depends on binary format compatibility (endianness/layout as defined by Xcursor spec), not on compile-time symbols.

- **Integration role**
  - Provides fixture input for cursor-theme tests under Mutter.
  - Lets tests exercise size selection, frame parsing, hotspot handling, and animation sequencing.

- **Risks**
  - Binary blob is hard to diff/review; corruption is easy to miss in code review.
  - If frame metadata/hotspots are inconsistent across sizes, runtime cursor behavior can flicker/jump.
  - Format/version mismatch could break loaders silently in tests.
  - Asset provenance/licensing can be harder to audit than text sources.

- **Study notes**
  - Treat as generated artifact; inspect with Xcursor tooling (`xcursorgen`, `xcursor-view`, or a parser) rather than manual byte reading.
  - Verify: frame count per size, hotspot consistency, delay/timing fields, and TOC offsets.
