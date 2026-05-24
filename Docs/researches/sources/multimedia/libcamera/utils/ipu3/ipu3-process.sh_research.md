# Research: sources/multimedia/libcamera/utils/ipu3/ipu3-process.sh

Source group: `group-025503-7c1d852a59b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/utils/ipu3/ipu3-capture.sh`
- **Purpose**
  - End-to-end capture helper for Intel IPU3 CIO2 pipeline: find sensor/media device, configure links/formats, capture RAW frames, optionally unpack + convert to PPM.
- **Important symbols / configuration**
  - Functions: `find_sensor`, `find_media_device`, `parse_pipeline`, `configure_pipeline`, `capture_frames`, `convert_files`, `usage`.
  - CLI options: `-c|--count`, `--no-save`.
  - Runtime vars: `sensor`, `mdev`, `mediactl`, `bus_format`, `sensor_size`, `ipu3_csi2`, `ipu3_capture`, `frame_count`, `save_file`.
  - Conversion path: `/tmp/frame-#.bin` -> `ipu3-unpack` -> `.raw` -> `raw2pnm` -> `.ppm`.
- **Dependencies**
  - External tools: `media-ctl`, `yavta`, `raw2pnm`, `ipu3-unpack`, coreutils (`grep`, `awk`, `cut`, `expr`, `seq`).
  - Kernel/sysfs/media graph availability: `/sys/class/video4linux/...`, `/dev/media*`.
- **Integration role**
  - Acts as a debug/bring-up utility bridging sensor subdevice config and userspace frame extraction for IPU3 raw paths.
  - Depends on media graph naming conventions (`ipu3-csi2`, `ipu3-cio2`, sensor entity name).
- **Risks / edge cases**
  - Fragile parsing of `media-ctl -p` output and sensor-name matching.
  - Hardcoded `/tmp` output paths and overwrite risk.
  - Minimal validation of tool existence and command failures in pipelines/subshells.
  - `for mdev in /dev/media*` loop logic is unusual (`mdev=` each iteration) and easy to misread/maintain incorrectly.
- **Study notes**
  - Trace `parse_pipeline` AWK carefully: it infers queue + format from textual topology, not structured API.
  - Verify bitstream assumptions match `ipu3-unpack` and `raw2pnm` expected formats.

### `sources/multimedia/libcamera/utils/ipu3/ipu3-pack.c`
- **Purpose**
  - Converts unpacked 16-bit container RAW10 samples into IPU3 packed layout (25 input pixels -> 32-byte packed block).
- **Important symbols / configuration**
  - `usage()`, `main()`.
  - Block processing sizes: `in_data[25]` (`uint16_t`), `out_data[32]` (`uint8_t`).
  - Core packing loop computes source bit offsets via `index/msb_shift/lsb_shift`.
  - Supports stdout output when `output-file` is `-`.
- **Dependencies**
  - POSIX I/O: `open/read/write/close`, libc headers (`errno`, `string.h`, etc.).
- **Integration role**
  - Companion utility to `ipu3-unpack`; useful for generating packed test inputs for IPU3 processing/capture scripts.
- **Risks / edge cases**
  - Assumes little-endian 16-bit sample interpretation from file bytes.
  - Partial writes are not retried (checks only `<0`), so short writes could corrupt output on unusual fds.
  - Any non-multiple of 50 input bytes reports stray tail and exits nonzero.
- **Study notes**
  - Compare bit mapping with `ipu3-unpack.c` to confirm inverse behavior.
  - Good candidate for unit tests with round-trip vectors (`unpack(pack(x)) == x` masked to 10 bits).

### `sources/multimedia/libcamera/utils/ipu3/ipu3-process.sh`
- **Purpose**
  - Feeds raw input frames through IPU3 IMGU, captures output/viewfinder/3A streams, and converts outputs to PPM.
- **Important symbols / configuration**
  - `imgu_entity="ipu3-imgu 0"`.
  - Functions: `find_media_device`, `configure_pipeline`, `process_frames`, `convert_files`, `run_test`, `validate_size`, `usage`.
  - CLI options: `--out`, `--vf`; input filename must encode size as `...-<W>x<H>.<ext>`.
  - Formats in `run_test`: `IMGU_IN_PIXELFORMAT=IPU3_SGRBG10`, outputs `NV12`.
  - Default runtime: `output_dir=/tmp`, `frame_count=5`, `nbufs=7`.
- **Dependencies**
  - External: `media-ctl`, `yavta`, `raw2pnm`, shell tools (`awk`, `sed`, `expr`, `seq`).
  - Media entities with expected names (`ipu3-imgu 0`, `... input/output/viewfinder/3a stat`).
- **Integration role**
  - Practical IMGU pipeline exerciser for offline regression/testing of processing outputs from pre-captured raw input.
- **Risks / edge cases**
  - Heavy reliance on entity naming and media topology stability.
  - Uses background `yavta` processes with fixed sleeps; race/timing sensitivity likely.
  - `raw2pnm` conversion for `NV12` depends on tool support/interpretation; width padding assumptions may not generalize.
  - Minimal error propagation from background jobs.
- **Study notes**
  - Understand V4L2 control `0x009819c1` (mode select) externally; script hardcodes `mode=0`.
  - Filename-derived size parsing is strict and can silently reject valid files with unexpected naming.

### `sources/multimedia/libcamera/utils/ipu3/ipu3-unpack.c`
- **Purpose**
  - Unpacks IPU3 packed RAW Bayer blocks into 16-bit container pixels (10-bit payload).
- **Important symbols / configuration**
  - `usage()`, `main()`.
  - Block sizes: read `32` bytes packed, write `50` bytes unpacked (`25` pixels × `2` bytes).
  - Per-pixel bit extraction via `index`, `lsb_shift`, `msb_shift`; pixel masked to `0x3ff`.
- **Dependencies**
  - POSIX file I/O and standard libc only.
- **Integration role**
  - Used by capture workflow (`ipu3-capture.sh`) before `raw2pnm`; foundational conversion utility for debugging/analysis.
- **Risks / edge cases**
  - No stdout mode (unlike `ipu3-pack`), less composable in pipelines.
  - Partial writes not handled robustly (no retry on short positive write).
  - Stray tail bytes treated as error indicator (nonzero return).
- **Study notes**
  - Data layout mirrors IPU3 256-bit line chunks (32-byte block granularity); verify against kernel/IPU3 format docs when validating correctness.

### `sources/multimedia/libcamera/utils/ipu3/meson.build`
- **Purpose**
  - Build definition for IPU3 utility binaries.
- **Important symbols / configuration**
  - Targets:
    - `ipu3_pack = executable('ipu3-pack', 'ipu3-pack.c')`
    - `ipu3_unpack = executable('ipu3-unpack', 'ipu3-unpack.c')`
- **Dependencies**
  - Meson build system and C toolchain; no extra linked libraries specified.
- **Integration role**
  - Ensures both conversion helpers are produced as standalone tools within libcamera utils.
- **Risks / edge cases**
  - No install directives shown here; packaging/install behavior likely handled elsewhere.
- **Study notes**
  - If adding tests, this is the anchor point for wiring test executables/fixtures in Meson.

