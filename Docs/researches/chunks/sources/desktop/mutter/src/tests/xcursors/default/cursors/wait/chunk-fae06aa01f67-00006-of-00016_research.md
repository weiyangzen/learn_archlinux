### Chunk Notes: `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (bytes `1310720-1572864`)

- **Purpose (inferred from path + bytes)**  
  Binary test asset for the `wait` cursor in Mutter’s test cursor theme (`tests/xcursors/default`). This chunk is image/frame payload data, not source code.

- **Important symbols / configuration visible in chunk**  
  Repeating binary structure strongly matches Xcursor image blocks:
  - Repeated header-like sequence includes values consistent with:
    - image type tag (`0xfffd0002`, little-endian form appears as `02 00 fd ff`)
    - subtype/size around `0x40` (64)
    - version `1`
    - `width=64`, `height=64`
    - hotspot around `x=30`, `y=29`
    - frame delay around `16`
  - Large repeating ARGB-like pixel runs and smooth numeric ramps suggest anti-aliased grayscale cursor frames.
  - Repetition of similar blocks indicates likely animated cursor frames (typical for “wait/spinner” cursors).

- **Dependencies**  
  Depends on Xcursor file format compatibility in the test stack (Mutter test loaders and related cursor parsing/rendering code). No code-level symbols appear in this chunk itself.

- **Integration role**  
  Acts as fixture data to validate cursor loading/rendering behavior in tests. Ensures deterministic cursor assets are available without external theme dependencies.

- **Risks / maintenance concerns**  
  - Opaque binary blob: hard to review in diffs, easy to corrupt unnoticed.
  - Format-specific assumptions (endianness, frame metadata) can break tests if tooling rewrites incorrectly.
  - Large duplicated patterns increase repo size and make partial corruption hard to detect manually.

- **Study notes**  
  - Treat as generated/binary artifact, not hand-edited content.
  - If deeper analysis is needed, parse with Xcursor-aware tools (`xcursorgen`, `xcur2png`, hexdump parser) to confirm exact frame count, hotspots, and delays.
  - For validation, compare decoded frame metadata before/after any asset update rather than raw byte diff alone.
