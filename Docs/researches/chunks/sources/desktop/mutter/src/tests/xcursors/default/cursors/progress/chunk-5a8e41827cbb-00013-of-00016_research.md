### CHUNK: `sources/desktop/mutter/src/tests/xcursors/default/cursors/progress` (bytes `3145728-3407872`)

- **Purpose**
  - This chunk is binary cursor payload data from the `progress` cursor asset used by Mutter’s test cursor theme fixtures.
  - It is not source code; it is test resource content (image/frame data).

- **Important symbols / configuration (inferred from binary structure)**
  - Repeated binary header-like pattern (`$... 02 00 fd ff ... 60 ...`) is consistent with **Xcursor image chunk records** (`type 0xfffd0002`).
  - The repeated `0x60` values likely indicate **96x96 cursor frames** (common cursor size in Xcursor assets).
  - Large repeating numeric blocks strongly suggest **multi-frame animated cursor data** (pixel matrices + per-frame metadata such as hotspot/delay), but exact frame timing/hotspot values are not reliably readable from this partial slice alone.

- **Dependencies**
  - Consumed by Xcursor-compatible loaders (toolkits/compositor cursor stack).
  - In this repo context, it is depended on by Mutter test paths that validate cursor loading/rendering behavior using bundled default cursor fixtures.

- **Integration role**
  - Acts as a golden/static fixture in `src/tests/xcursors/default/cursors/`.
  - Enables deterministic test behavior without requiring system theme assets.

- **Risks**
  - Binary assets are opaque in code review; corruption is hard to detect by visual diff.
  - Repeated/large payload increases repository size and can hide accidental duplication.
  - If hotspot/delay metadata is wrong, regressions may appear as subtle UI/test failures.

- **Study notes**
  - To inspect meaningfully, decode with Xcursor tooling (`xcursorgen`, `xcur2png`, or custom parser) rather than raw hex/text.
  - For future research, extract:
    - frame count
    - per-frame size, hotspot `(xhot, yhot)`, delay
    - whether duplicate frames are intentional optimization or accidental duplication.
