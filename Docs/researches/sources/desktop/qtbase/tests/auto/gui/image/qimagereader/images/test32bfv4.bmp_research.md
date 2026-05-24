# Research: sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/test32bfv4.bmp

Source group: `group-016159-98ff1c7b2f97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/test32bfv4.bmp`

- **Purpose**
  - Binary BMP fixture for Qt image-reader tests.
  - Repository placement (`tests/auto/gui/image/qimagereader/images`) indicates it is test input for BMP decoding behavior, not source code.

- **Important symbols / configuration (from header bytes)**
  - Signature: `BM`
  - File size: `232874` bytes
  - Pixel data offset: `122` (`0x7A`)
  - DIB header size: `108` (`BITMAPV4HEADER`)
  - Dimensions: `373 x 156`
  - Planes: `1`
  - Bit depth: `32 bpp`
  - Compression: `3` (`BI_BITFIELDS`)
  - Image payload size: `232752` bytes (`373*156*4`)
  - Resolution: `2925 x 2925` pixels/meter (~74 DPI)
  - Channel masks:
    - Red: `0x00FF0000`
    - Green: `0x0000FF00`
    - Blue: `0x000000FF`
    - Alpha: `0xFF000000`
  - Color-space field (`bV4CSType`) raw value: `0x00000001`

- **Dependencies**
  - Depends on BMP V4 + bitfield-mask support in readers.
  - Exercises parser paths that handle explicit RGBA masks and extended DIB headers.

- **Integration role**
  - Acts as regression/coverage asset for `QImageReader` BMP handling.
  - Specifically valuable for validating:
    - 32-bit bitfield decoding
    - alpha-channel mask handling
    - V4 header parsing (beyond legacy `BITMAPINFOHEADER`).

- **Risks / fragility**
  - Re-saving via generic image tools may silently downgrade to different BMP header types or alter masks, invalidating test intent.
  - Misinterpreting signed height (top-down vs bottom-up) can flip output.
  - `bV4CSType=1` is nontrivial enough to expose implementation differences across decoders.

- **Study notes**
  - Fast inspection commands: `file`, `xxd`, `od -tx4`.
  - For BMP fixtures, verify consistency of:
    - `bfOffBits`
    - `bV4Size`
    - `bV4V4Compression`
    - RGBA masks
    - `bV4SizeImage == width*height*bytesPerPixel` when uncompressed bitfields.


