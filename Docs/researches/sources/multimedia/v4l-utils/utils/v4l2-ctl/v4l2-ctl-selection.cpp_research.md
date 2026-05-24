# Research: sources/multimedia/v4l-utils/utils/v4l2-ctl/v4l2-ctl-selection.cpp

Source group: `group-026330-ee32c27a86d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/v4l-utils/utils/v4l2-ctl/codec-fwht.c`
- **Purpose:** Core FWHT codec implementation for 8x8 block encode/decode (transform, quantization, run-length coding, intra/inter prediction).
- **Important symbols/config:** `zigzag[]`, `quant_table[]`, `quant_table_p[]`, `PFRAME_BIT`, `DUPS_MASK`, `FWHT_FRAME_*` flags, public entry points `fwht_encode_frame()` and `fwht_decode_frame()`.
- **Dependencies:** Linux/V4L2 types/endian helpers; `codec-fwht.h` frame structs and flag definitions.
- **Integration role:** Compression engine used by higher V4L2 FWHT wrapper code; handles per-plane coding and reference-frame reconstruction.
- **Risks:** Lossy fallback path rewrites raw `0xff` to `0xfe`; malformed stream handling is defensive but complex; heavy pointer arithmetic and block-size assumptions (8x8 aligned paths).
- **Study notes:** Trace one macroblock lifecycle: block-type decision → FWHT/FWHT16 → quantize → `rlc`; decode path mirrors with `derlc` → dequantize → `ifwht` → optional delta add.

### FILE: `sources/multimedia/v4l-utils/utils/v4l2-ctl/codec-v4l2-fwht.c`
- **Purpose:** V4L2-facing wrapper around FWHT codec: pixel-format mapping, frame layout setup, header packing/unpacking, encode/decode orchestration.
- **Important symbols/config:** `v4l2_fwht_pixfmts[]`, `prepare_raw_frame()`, `v4l2_fwht_encode()`, `v4l2_fwht_decode()`.
- **Dependencies:** V4L2 pixel format constants and FWHT structs/APIs.
- **Integration role:** Bridges raw memory layout (YUV/RGB/packed/semi-planar) to `fwht_encode_frame()`/`fwht_decode_frame()`.
- **Risks:** Per-format pointer/step mapping is fragile; strict width/height/version checks reject resolution changes; header/flag mismatch causes hard decode failure.
- **Study notes:** Validate each packed-format branch in `prepare_raw_frame()` when debugging color-channel swaps.

### FILE: `sources/multimedia/v4l-utils/utils/v4l2-ctl/media-info.cpp`
- **Purpose:** Media-device discovery and topology introspection utilities for `v4l2-ctl`.
- **Important symbols/config:** `mi_media_detect_type()`, `mi_get_media_fd()`, `read_topology()`, `mi_media_info_for_fd()`, flag/string conversion helpers.
- **Dependencies:** `/sys/dev/char/*/uevent`, `MEDIA_IOC_*` ioctls, Linux media API structs.
- **Integration role:** Supports device classification, `-z`/bus-info workflows, and verbose media graph reporting.
- **Risks:** Linux sysfs parsing assumptions; stack arrays sized from topology counts; many error paths only report to stderr.
- **Study notes:** Understand new (`MEDIA_IOC_G_TOPOLOGY`) vs legacy (`MEDIA_IOC_ENUM_ENTITIES/LINKS`) fallback behavior.

### FILE: `sources/multimedia/v4l-utils/utils/v4l2-ctl/meson.build`
- **Purpose:** Build definition for `v4l2-ctl` binaries and variants.
- **Important symbols/config:** `v4l2_ctl_sources`, `v4l2_ctl_deps`, `NO_LIBV4L2`, `NO_STREAM_TO`, optional 32-bit targets.
- **Dependencies:** Meson options, thread/rt deps, optional `libv4l2/libv4lconvert`.
- **Integration role:** Controls feature macros and which source modules are compiled into each executable.
- **Risks:** Option-dependent behavior can diverge significantly at runtime; 32-bit static builds require host/toolchain support.
- **Study notes:** For behavior differences, first check compile-time macros from this file.

### FILE: `sources/multimedia/v4l-utils/utils/v4l2-ctl/v4l-stream.c`
- **Purpose:** Packet-level RLE utilities plus FWHT codec context lifecycle and compress/decompress wrappers.
- **Important symbols/config:** `rle_compress()`, `rle_decompress()`, `fwht_alloc()`, `fwht_compress()`, `fwht_decompress()`, `rle_calc_bpl()`.
- **Dependencies:** FWHT wrapper APIs and stream packet magic constants.
- **Integration role:** Used by streaming path to encode raw frame buffers and maintain reference frame state.
- **Risks:** RLE only works on 4-byte aligned buffers/sizes; magic-escape scheme is stateful; ignores `uncomp_size` in encode/decode wrappers.
- **Study notes:** Bayer handling doubles effective line size for line-repeat detection.

### FILE: `sources/multimedia/v4l-utils/utils/v4l2-ctl/v4l2-ctl-common.cpp`
- **Purpose:** Shared command handling for device listing, control discovery/get/set, control subsets, priorities, and status logging.
- **Important symbols/config:** global control maps (`ctrl_str2q`, `ctrl_id2str`), `common_process_controls()`, `common_set()`, `common_get()`, `list_devices()`.
- **Dependencies:** V4L2 `QUERY*CTRL`, `G/S_EXT_CTRLS`, media topology helpers, optional `klogctl`.
- **Integration role:** Central plumbing used by many CLI options across modules.
- **Risks:** Payload control allocations are manually managed and easy to leak/mismanage; global mutable state across commands; strict parser exits process on many invalid inputs.
- **Study notes:** Learn `query_ext_ctrl_ioctl()` fallback logic (`VIDIOC_QUERY_EXT_CTRL` → `VIDIOC_QUERYCTRL`) first.

### FILE: `sources/multimedia/v4l-utils/utils/v4l2-ctl/v4l2-ctl-edid.cpp`
- **Purpose:** EDID read/write/show/info tooling with built-in templates and modifier toggles.
- **Important symbols/config:** many `toggle_*` masks, `read_edid_file()`, `fix_edid()`, `get_edid_*_location()`, `edid_set()/edid_get()`, large static EDID templates.
- **Dependencies:** `VIDIOC_G_EDID`/`VIDIOC_S_EDID`, suboption parsing helpers, CTA/HDMI block parsing.
- **Integration role:** Implements `--set-edid`, `--get-edid`, `--show-edid`, `--info-edid`, template type selection.
- **Risks:** In-place mutation of EDID buffers/templates can persist during process lifetime; parsing of extension blocks is minimal; potential flag-definition typo (`CTA861_HDR_UNDERSCAN` and `CTA861_HDR_AUDIO` share `1<<6` here).
- **Study notes:** Distinguish format I/O (`hex/raw/carray`) from semantic modifiers (CTA/VSDB/speaker/hdr bits).

### FILE: `sources/multimedia/v4l-utils/utils/v4l2-ctl/v4l2-ctl-io.cpp`
- **Purpose:** Video/audio input/output selection, querying, and enumeration.
- **Important symbols/config:** `io_cmd()`, `io_set()`, `io_get()`, `io_list()`, `inputtype2s()`, `outputtype2s()`.
- **Dependencies:** `VIDIOC_G/S_INPUT`, `VIDIOC_G/S_OUTPUT`, `VIDIOC_ENUM*`, audio ioctls.
- **Integration role:** Backs `-i/-o/-n/-N` and audio route options.
- **Risks:** Minimal index validation before ioctl; output depends on driver enum behavior.
- **Study notes:** Enumeration loops terminate on ioctl failure; names/status are fetched lazily per current index.

### FILE: `sources/multimedia/v4l-utils/utils/v4l2-ctl/v4l2-ctl-meta.cpp`
- **Purpose:** Metadata format set/get/list plus debug formatting/filling of metadata buffers.
- **Important symbols/config:** `__meta_set()`, `meta_list()`, `print_meta_buffer()`, `meta_fillbuffer()`, UVC/VIVID metadata structs.
- **Dependencies:** META buffer ioctls, endian helpers, generic format printers.
- **Integration role:** Handles `--*-fmt-meta*` CLI and metadata stream diagnostics.
- **Risks:** Cast-based parsing of packed metadata can be alignment-sensitive; format index-vs-fourcc heuristic (`<256`) can confuse users.
- **Study notes:** UVC path interprets optional PTS/SCR flags and offsets in payload.

### FILE: `sources/multimedia/v4l-utils/utils/v4l2-ctl/v4l2-ctl-misc.cpp`
- **Purpose:** Misc runtime controls: stream parms (fps), JPEG compression settings, encoder/decoder command ioctls.
- **Important symbols/config:** `misc_cmd()`, `misc_set()`, `misc_get()`, `parse_cmd()`, `parse_*flags()`.
- **Dependencies:** `VIDIOC_G/S_PARM`, `VIDIOC_G/S_JPEGCOMP`, `VIDIOC_(TRY_)ENCODER_CMD`, `VIDIOC_(TRY_)DECODER_CMD`.
- **Integration role:** Supports several non-format operational controls in one module.
- **Risks:** FPS conversion uses fixed numerator (precision/truncation effects); limited validation for compound command argument combinations.
- **Study notes:** Decoder command printing normalizes speed `0` to `1000` (1.0x).

### FILE: `sources/multimedia/v4l-utils/utils/v4l2-ctl/v4l2-ctl-modes.cpp`
- **Purpose:** Compute CVT/GTF modelines into `v4l2_bt_timings`.
- **Important symbols/config:** `calc_cvt_modeline()`, `calc_gtf_modeline()`, constants for blanking/polarity/interlace rules.
- **Dependencies:** Only V4L2 timing struct definitions from shared headers.
- **Integration role:** Used by standards/timings module when users request generated DV timings.
- **Risks:** Integer rounding can deviate from external calculators; warnings for non-standard aspect/refresh are non-fatal.
- **Study notes:** CVT reduced-blanking v2 path is distinct and handles reduced-fps flag gating.

### FILE: `sources/multimedia/v4l-utils/utils/v4l2-ctl/v4l2-ctl-overlay.cpp`
- **Purpose:** Overlay format/framebuffer/clip/bitmap configuration and discovery helpers.
- **Important symbols/config:** `do_try_set_overlay()`, `fbuf_fill_from_fb()`, `find_fb()`, `overlay_set/get/list`.
- **Dependencies:** V4L2 overlay ioctls and Linux framebuffer ioctls (`FBIOGET_*`).
- **Integration role:** Implements `--set/try/get-fmt-overlay`, `--set/get-fbuf`, clipping/bitmap options, `--find-fb`.
- **Risks:** User-provided dimensions can trigger large allocations; fb bitfield-to-pixfmt mapping is limited to known patterns.
- **Study notes:** Existing clip/bitmap can be preserved or invalidated depending on dimension changes and clear flags.

### FILE: `sources/multimedia/v4l-utils/utils/v4l2-ctl/v4l2-ctl-sdr.cpp`
- **Purpose:** SDR capture/output format enumeration and set/get/try.
- **Important symbols/config:** `sdr_cmd()`, `sdr_set()`, `sdr_get()`, `sdr_list()`.
- **Dependencies:** `VIDIOC_ENUM_FMT`, `VIDIOC_G/S/TRY_FMT` for SDR buffer types.
- **Integration role:** Isolated handler for `--*-fmt-sdr*` option family.
- **Risks:** Same index-vs-fourcc ambiguity via `<256` heuristic.
- **Study notes:** Capture and output paths are parallel; troubleshoot by checking `V4L2_BUF_TYPE_SDR_CAPTURE` vs `..._OUTPUT`.

### FILE: `sources/multimedia/v4l-utils/utils/v4l2-ctl/v4l2-ctl-selection.cpp`
- **Purpose:** Crop and selection rectangle parsing and ioctl handling across capture/output/overlay types.
- **Important symbols/config:** `parse_crop()`, `parse_selection()`, `do_crop()`, `do_selection()`, `selection_get/set`.
- **Dependencies:** `VIDIOC_G/S_CROP`, `VIDIOC_CROPCAP`, `VIDIOC_G/S_SELECTION`, helper target/flag parsers.
- **Integration role:** Backs `--set/get-crop*` and `--set/get-selection*` CLI workflows.
- **Risks:** State flags (`set_*`) persist in-process; invalid target/options exit immediately; target default handling depends on external initialization flow.
- **Study notes:** `--all` path iterates known selection targets via helper index functions.

### FILE: `sources/multimedia/v4l-utils/utils/v4l2-ctl/v4l2-ctl-stds.cpp`
- **Purpose:** Analog standard handling and digital video timing query/list/set logic.
- **Important symbols/config:** `parse_pal()/parse_ntsc()/parse_secam()`, `parse_dv_bt_timings()`, `stds_set/get/list()`, `print_dv_timings()`.
- **Dependencies:** standard/timings ioctls (`VIDIOC_*STD*`, `VIDIOC_*DV_TIMINGS*`), timing calculators from `v4l2-ctl-modes.cpp`.
- **Integration role:** Implements `--set-standard`, `--query-standard`, `--set/get/list/query dv timings`, including subdev pad support.
- **Risks:** Multiple timing input modes (`query`, `index`, manual/cvt/gtf) share mutable state and can conflict by order; partial update path depends on `set_dv_timing_opts`.
- **Study notes:** For deterministic behavior, prefer one timing mode per invocation and inspect verbose `print_dv_timings()` before `VIDIOC_S_DV_TIMINGS`.

