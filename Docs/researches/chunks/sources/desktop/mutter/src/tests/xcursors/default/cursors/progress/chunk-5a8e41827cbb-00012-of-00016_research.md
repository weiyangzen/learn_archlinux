## Chunk Notes — `sources/desktop/mutter/src/tests/xcursors/default/cursors/progress` (chunk-5a8e41827cbb-00012-of-00016)

- **Purpose**
  - This chunk is binary cursor payload data from an Xcursor file used as a test asset (`progress` cursor) in Mutter’s test cursor theme fixtures.

- **Important symbols / configuration visible in this chunk**
  - File is `Xcur` format (X11 cursor file), little-endian.
  - Repeating image-chunk headers nearby use:
    - `header_len = 0x24` (36 bytes)
    - `type = 0xFFFD0002` (image chunk)
    - `subtype = 0x60` (nominal size 96)
    - `width = 96`, `height = 96`
    - `xhot = 12`, `yhot = 4`
    - `delay = 16` (ms frame delay field)
  - In this byte window, TOC entries around indices `266..273` point to image chunks at offsets around `0x2c1f88` through `0x301084`.
  - The provided range (`0x2c0000..0x2fffff`) contains mostly ARGB pixel arrays (and partial frame boundaries), not textual/source logic.

- **Dependencies**
  - Consumed by Xcursor/libXcursor-compatible loaders in the graphics stack.
  - Indirectly exercised by Mutter test code that loads cursor theme assets from `src/tests/xcursors/default/cursors/...`.

- **Integration role**
  - Acts as fixture data for cursor rendering/lookup behavior in tests.
  - Encodes multiple same-size animation frames for the `progress` cursor variant.

- **Risks / maintenance concerns**
  - Binary fixture corruption risk is high with manual edits; offset/table inconsistencies would break loading.
  - Endianness and field-layout mistakes are easy when debugging by hex only.
  - Large repeated frame data can hide accidental duplication/regressions without dedicated validation tooling.

- **Study notes**
  - Useful validation formula: per-frame size matches `0x24 + width*height*4` (`0x24 + 96*96*4 = 0x9024`), which aligns with observed frame offset spacing.
  - For future research, parse full TOC and all image headers with a small script to confirm frame count, hotspot consistency, and delay sequence across the entire file.
