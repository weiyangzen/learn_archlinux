# Research: sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/teapot.ppm

Source group: `group-016962-7930a4b08db4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/teapot.ppm`

- **Purpose**: Binary PPM fixture image for the `qimagereader` GUI/image benchmark suite.
- **Important symbols/configuration**:
  - Magic: `P6` (raw/binary PPM).
  - Dimensions: `256 256`.
  - Max channel value: `255` (8-bit/channel RGB).
  - Expected pixel payload size: `256 * 256 * 3 = 196,608` bytes after header.
- **Dependencies**: Consumed by Qt’s PPM image reader path (via `QImageReader` benchmark code in this test tree).
- **Integration role**: Represents a non-trivial real image (teapot scene) to exercise decode throughput and general parser behavior, not just trivial constant data.
- **Risks**:
  - Any byte-level modification/corruption changes benchmark behavior.
  - Text-mode transforms (line-ending/encoding tools) can break `P6` payload integrity.
  - Large binary blobs create noisy diffs and accidental churn risk.
- **Study notes**:
  - Treat as opaque binary test data.
  - Validate with strict PPM-aware tools only (header + exact payload length checks).
  - Useful as the “complex image” counterpart to small synthetic fixtures.

## `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/test.ppm`

- **Purpose**: Small synthetic PPM fixture for parser/path verification in the same benchmark area.
- **Important symbols/configuration**:
  - Header: `P6 10 10 1023`.
  - Dimensions: `10x10`.
  - Max value `1023` means **>8-bit samples** (PPM raw format uses 2 bytes/sample when maxval > 255).
  - Expected payload size: `10 * 10 * 3 * 2 = 600` bytes.
  - Payload appears repetitive (`0x03FF` pattern), likely near/full-intensity uniform pixels.
- **Dependencies**: Exercises Qt’s PPM handling for higher-than-8-bit maxval data through `QImageReader`.
- **Integration role**: Covers a compact high-bit-depth raw-PPM case that complements larger 8-bit assets.
- **Risks**:
  - Misinterpreting sample width or endianness will silently produce wrong colors.
  - Header whitespace/token changes can break strict parser expectations.
- **Study notes**:
  - Keep as a canonical tiny “raw P6 + maxval>255” fixture.
  - Good candidate for targeted checks of normalization/scaling from 10-bit source data.

