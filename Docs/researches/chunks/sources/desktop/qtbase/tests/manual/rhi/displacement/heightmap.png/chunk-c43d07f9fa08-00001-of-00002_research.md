### `sources/desktop/qtbase/tests/manual/rhi/displacement/heightmap.png` (chunk `00001/00002`)

- **Purpose**
  - Binary PNG image asset used by Qt manual RHI displacement test.
  - From path/name, it is **likely** the height/displacement texture input (inference from `tests/manual/rhi/displacement/heightmap.png`).

- **Important symbols / format facts (observed in bytes)**
  - PNG signature present: `\x89PNG\r\n\x1a\n`.
  - `IHDR` is visible with:
    - Width: `0x00000200` = **512**
    - Height: `0x00000200` = **512**
    - Bit depth: **8**
    - Color type: **6** (RGBA)
  - Large `IDAT` payload starts in this chunk.
  - No clear textual metadata chunks (`tEXt`, `iTXt`, etc.) seen in this partial view.

- **Dependencies**
  - Depends on PNG decoding support in Qt/image stack at runtime.
  - Depends on the manual RHI displacement test code loading this file by path.

- **Integration role**
  - Test data asset, not executable code.
  - Feeds GPU texture data for manual visual validation of displacement behavior.

- **Risks**
  - Binary asset corruption is hard to review via normal diffs.
  - Format/transcoding changes (color profile, channel layout, compression) can alter visual output and invalidate comparisons.
  - Path/name coupling: renames/moves can silently break asset loading in manual tests.

- **Study notes**
  - Validate file integrity and structure with `pngcheck`/`file`/ImageMagick.
  - Confirm whether test expects grayscale-like height semantics but receives RGBA data.
  - Compare against a rendered baseline to detect subtle regressions after any asset update.
