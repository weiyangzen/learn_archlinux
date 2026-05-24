# Research: sources/multimedia/libcamera/utils/rkisp1/rkisp1-capture.sh

Source group: `group-025505-046b5de12075`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/utils/rkisp1/gen-csc-table.py`

**Purpose**
Generates fixed-point CSC (color space conversion) coefficient tables as C arrays for RKISP1 workflows, supporting multiple YCbCr encodings, quantization ranges, output formats, and optional matrix inversion (`YUV->RGB` vs `RGB->YUV`).

**Important symbols / configuration**
- `encodings`: hardcoded 3x3 matrices for `rec601`, `rec709`, `rec2020`, `smpte240m`.
- `Precision`: parses Q-format string (e.g. `Q1.7`), exposes `integer`, `fractional`, `total` (includes sign bit).
- `Quantization`: `FULL` or `LIMITED`.
- CLI options:
  - `--format {dec,hex}` (default `hex`)
  - `--invert` (invert matrix)
  - `--precision` (default `Q1.7`)
  - `--quantization {full,limited}` (default `limited`)
  - positional `encoding`
- Output symbol naming:
  - `rgb2yuv_<encoding>_<quant>_coeffs` or `yuv2rgb_<encoding>_<quant>_coeffs`.

**Key logic**
- `scale_coeff()`: adjusts coefficients for output code range (limited/full; luma/chroma differ for limited).
- `round_array()`: constrained rounding preserving rounded row sum (important for non-inverted RGB->YUV path).
- `np.linalg.inv()` used only when `--invert`.
- Hex mode applies two’s-complement masking to fixed bit width.

**Dependencies**
- Python stdlib: `argparse`, `enum`, `sys`
- External Python package: `numpy`

**Integration role**
Utility generator for embedding deterministic CSC coefficient tables in C code used by RKISP1-related components/tools. Helps keep coefficient generation reproducible and parameterized rather than manually maintained.

**Risks / caveats**
- No explicit overflow/range guard before masking; out-of-range fixed-point values will wrap in hex mode.
- `round_array()` uses absolute rounding error ordering; comment notes relative-error alternative is unresolved.
- Quantization scaling assumes 8-bit input range.
- Precision parsing errors are handled, but other matrix/linear algebra issues rely on runtime exceptions.

**Study notes**
- Inspect produced tables for each encoding/precision and compare error against float reference.
- Validate limited-range behavior against hardware register expectations.
- If adding new encodings, verify row-sum constraints and inversion stability.

---

### `sources/multimedia/libcamera/utils/rkisp1/rkisp1-capture.sh`

**Purpose**
Shell utility to configure a Rockchip ISP1 media pipeline, capture frames via `yavta`, and optionally convert saved raw frames to PPM for inspection.

**Important symbols / configuration**
- Defaults:
  - `capture_size=1024x768`
  - `frame_count=10`
  - `raw=false`
  - `save_file=1`
- Options:
  - `-c|--count`
  - `--no-save`
  - `-r|--raw`
  - `-s|--size`
- Core functions:
  - `mc_remote_entity()`: parses media graph to find connected entity.
  - `find_sensor()`, `find_csi2_rx()`, `find_media_device()`
  - `get_sensor_format()`: extracts sensor bus code and size.
  - `configure_pipeline()`: resets links/routes and sets formats/crops.
  - `capture_frames()`: invokes `yavta`.
  - `convert_files()`: invokes `raw2rgbpnm`.

**Dependencies**
- Kernel modules/tools:
  - `modprobe phy_rockchip_dphy_rx0`
  - `modprobe rockchip_isp1`
- Userspace binaries:
  - `media-ctl`
  - `yavta`
  - `raw2rgbpnm`
  - plus `awk`, `grep`, `sed`, `cut`, `seq`, `printf`, `rm`

**Integration role**
Operational helper around rkisp1 media-controller topology; bridges sensor discovery, graph setup, stream capture, and offline visualization. Useful for bring-up/debug outside a larger camera stack.

**Risks / caveats**
- Shebang is `#!/bin/sh` but script uses `[[ ... ]]` and `==` tests (bash/ksh style); may fail on strict POSIX `sh` (e.g., `dash`).
- Heavy reliance on hardcoded entity names (`rkisp1_isp`, `rkisp1_resizer_mainpath`, `rkisp1_mainpath`) and pad indices.
- Minimal input validation (`count`, `size`, tool availability, conversion format compatibility).
- Writes to `/tmp/frame-*.bin|ppm`; potential collisions/stale artifacts.
- Parsing of media-ctl output is brittle to formatting changes.

**Study notes**
- Confirm runtime shell (`bash` vs `/bin/sh`) on target distro.
- Map entity/pad assumptions to current kernel/media graph version.
- Test both RAW and YUYV paths, including `--no-save`.
- Consider adding dependency checks and stricter argument validation for field use.

