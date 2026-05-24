# Research: sources/multimedia/v4l-utils/contrib/test/test-media-unload.pl

Source group: `group-026267-7898f91ec58a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/v4l-utils/contrib/test/capture-example.c`
- **Purpose:** Minimal V4L2 capture sample showing `read`, `mmap`, and `userptr` streaming paths, optionally dumping raw frames to `stdout`.
- **Important symbols/config:** `enum io_method`, global `dev_name/io/frame_count/force_format/out_buf`; key ioctls `VIDIOC_QUERYCAP`, `VIDIOC_S/G_FMT`, `VIDIOC_REQBUFS`, `VIDIOC_QBUF/DQBUF`, `VIDIOC_STREAMON/OFF`.
- **Dependencies:** Linux V4L2 UAPI (`linux/videodev2.h`), POSIX I/O (`open/read/select/mmap/ioctl`), `getopt_long`.
- **Integration role:** Canonical reference utility in `contrib/test`; useful baseline for validating device open/init/capture flow.
- **Risks/study notes:** Hard exits on most errors; no robust cleanup on early failure; fixed forced format (`640x480 YUYV`) may not be supported; assumes single-planar capture API.

## FILE: `sources/multimedia/v4l-utils/contrib/test/driver-test.c`
- **Purpose:** Exercise multiple driver operations via `libv4l2util` helper APIs (standards, inputs, formats, frequency, streaming).
- **Important symbols/config:** `v4l2_driver drv`; iterates `drv.stds`, `drv.inputs`, `drv.fmt_caps`; callback `recebe_buffer` is a stub returning 0.
- **Dependencies:** Internal utility header `../../utils/libv4l2util/v4l2_driver.h`; selects `/dev/video0`.
- **Integration role:** Smoke-test style sequence for older utility layer coverage.
- **Risks/study notes:** Minimal validation of returned frame data; many operations continue after failures; callback does nothing, so capture-path verification is shallow.

## FILE: `sources/multimedia/v4l-utils/contrib/test/gen_ioctl_list.pl`
- **Purpose:** Generates ioctl metadata code: union of ioctl argument structs and ioctl table, or emits a generator for `CMD32_/CMD64_` constants.
- **Important symbols/config:** `%headers`, `%structs`, `%ioc`; `print_union()`, `print_ioc()`; `--gen_ioctl_numbers` mode.
- **Dependencies:** Perl; parses local kernel-like headers under `../../include/linux/...`.
- **Integration role:** Source-of-truth generator for `ioctl-test.h`, `ioctl_32.h`, `ioctl_64.h` consistency checks.
- **Risks/study notes:** Regex-based parsing can miss unusual macro forms; assumes `_IO...` macro shape and specific include tree layout.

## FILE: `sources/multimedia/v4l-utils/contrib/test/ioctl-test.c`
- **Purpose:** Sends broad ioctl set to a device, verifies ioctl numeric stability (32/64) and checks argument-buffer overwrite boundaries.
- **Important symbols/config:** Uses `ioctls[]`/`S_IOCTLS` from generated header; marker-guarded buffer `p[]`; target device default `/dev/video0`.
- **Dependencies:** Generated `ioctl-test.h`; Linux `_IOC_*` decoding macros; raw `ioctl`.
- **Integration role:** ABI/regression checker for ioctl numbers and compat-layer memory handling.
- **Risks/study notes:** Intentional “dumb” ioctls can trigger expected errors; device filtering by substring (`ioctls[i].type`) is coarse.

## FILE: `sources/multimedia/v4l-utils/contrib/test/ioctl-test.h`
- **Purpose:** Auto-generated ioctl manifest and argument union for test harness.
- **Important symbols/config:** `union v4l_parms`; `ioctls[]` entries with `cmd32/cmd64/cmd/type/name`; macro `ioc(type, cmd)`.
- **Dependencies:** Linux DVB/V4L2 headers + generated `ioctl_32.h`/`ioctl_64.h`.
- **Integration role:** Central data table consumed by `ioctl-test.c`.
- **Risks/study notes:** Must stay in sync with kernel headers and generator script; large static table increases maintenance pressure if generation breaks.

## FILE: `sources/multimedia/v4l-utils/contrib/test/ioctl_32.h`
- **Purpose:** Auto-generated canonical 32-bit ioctl numeric constants.
- **Important symbols/config:** `#define CMD32_<IOCTL> 0x...` for demux/frontend/video/subdev families.
- **Dependencies:** Generated from headers by tooling.
- **Integration role:** Compared against runtime `_IOC` values in `ioctl-test`.
- **Risks/study notes:** Any stale generation yields false ABI mismatch reports.

## FILE: `sources/multimedia/v4l-utils/contrib/test/ioctl_64.h`
- **Purpose:** Auto-generated canonical 64-bit ioctl numeric constants.
- **Important symbols/config:** `#define CMD64_<IOCTL> 0x...`; highlights size/packing differences vs 32-bit for some ioctls.
- **Dependencies:** Generated from headers by tooling.
- **Integration role:** Runtime ABI check companion to `ioctl_32.h`.
- **Risks/study notes:** Same sync risk as 32-bit table; critical for compat testing credibility.

## FILE: `sources/multimedia/v4l-utils/contrib/test/mc_nextgen_test.c`
- **Purpose:** Test app for Media Controller “next-gen” topology API (`MEDIA_IOC_G_TOPOLOGY`), with text and Graphviz outputs.
- **Important symbols/config:** argp flags for entities/interfaces/link classes/dot output; graph model (`graph_obj`, `media_controller`); topology retry on `topology_version` change.
- **Dependencies:** `linux/media.h`, argp, optional `libudev` for devnode name resolution.
- **Integration role:** Validates MC topology retrieval and object-link interpretation; diagnostic/visualization utility.
- **Risks/study notes:** Linear `find_gobj` lookups (fine for test scale); fallback sysfs devnode mapping can be brittle; extensive malloc/free paths require careful error handling review.

## FILE: `sources/multimedia/v4l-utils/contrib/test/meson.build`
- **Purpose:** Build definitions for contrib test executables.
- **Important symbols/config:** Targets (`ioctl-test`, `v4l2grab`, `mc-nextgen-test`, etc.); conditional builds by deps (`X11`, `GL`, `JPEG`, `SDL`).
- **Dependencies:** `dep_argp`, `dep_libv4l2`, `dep_libv4lconvert`, `dep_libudev`, graphics/media libs.
- **Integration role:** Wires optional test tools into Meson build graph.
- **Risks/study notes:** Coverage depends on host libs; missing deps silently reduce built test set.

## FILE: `sources/multimedia/v4l-utils/contrib/test/pixfmt-test.c`
- **Purpose:** Interactive X11 test for V4L2 pixel formats and conversion correctness, especially RGB/Bayer handling.
- **Important symbols/config:** Large `pixel_formats[]` registry with masks/endianness metadata; conversion pipeline (`convert_*`); `self_test()` consistency checks; runtime format cycling via keyboard.
- **Dependencies:** V4L2, X11 (`XImage`), POSIX capture (`read`/`mmap`).
- **Integration role:** Deep format-validation and visual inspection tool for driver-reported formats and converter logic.
- **Risks/study notes:** Complex conversion math/bit ops is bug-prone; assumes single-planar capture; performance secondary to correctness.

## FILE: `sources/multimedia/v4l-utils/contrib/test/sdlcam.c`
- **Purpose:** SDL-based camera UI app targeting still capture workflows (focus/exposure/gain/white-balance/flash controls + JPEG save).
- **Important symbols/config:** `struct sdl` UI/control state; many inline XPM icon assets; control IDs include standard V4L2 CIDs and vendor/private IDs (e.g., `0x00980913`, `0x009c0901`); fixed capture size `2592x1968`.
- **Dependencies:** `libv4l2`, `libjpeg`, `SDL2`, `SDL2_image`, V4L2 controls.
- **Integration role:** Experimental/manual test client combining live-view rendering and camera control.
- **Risks/study notes:** Strongly device-specific assumptions (formats/controls/resolution); mixed direct and helper control calls; minimal error recovery and potentially expensive per-pixel software rendering.

## FILE: `sources/multimedia/v4l-utils/contrib/test/sliced-vbi-detect.c`
- **Purpose:** Autodetect which sliced VBI services appear on which field/line.
- **Important symbols/config:** Iterates service bits via `VIDIOC_S_FMT`; accumulates detected IDs into `service_lines`; maps IDs with `v2s()`.
- **Dependencies:** `/dev/vbi0` style device, V4L2 sliced VBI API.
- **Integration role:** Simple probing utility and API example for sliced-VBI capability discovery.
- **Risks/study notes:** Short sampling window; assumes line range expectations; sparse handling for non-`EINVAL` setup failures.

## FILE: `sources/multimedia/v4l-utils/contrib/test/sliced-vbi-test.c`
- **Purpose:** Reads sliced VBI stream and decodes key services (WSS, VPS, CC/XDS).
- **Important symbols/config:** Decoders `decode_wss`, `decode_vps`, `decode_cc`, `decode_xds`; parity/bit-reverse helpers and packet dispatch in `process()`.
- **Dependencies:** V4L2 sliced VBI API and service-specific bit semantics.
- **Integration role:** Functional VBI decoder test and reference parser logic.
- **Risks/study notes:** Stateful CC parsing is heuristic/legacy; output-oriented, not a strict validator; limited bounds/robustness in decoder state machines.

## FILE: `sources/multimedia/v4l-utils/contrib/test/stress-buffer.c`
- **Purpose:** Infinite stress loop doing repeated open/read/close with random read sizes to expose leaks/crashes.
- **Important symbols/config:** Random `magic_buffer_size` in `[0,999]`; per-run stats file `stats-*.txt`.
- **Dependencies:** Plain POSIX file/device I/O; target passed as CLI arg.
- **Integration role:** Low-complexity fuzz-ish read stressor for driver stability.
- **Risks/study notes:** Infinite runtime, no throttling; timestamp granularity coarse; opens device each iteration (intentional stress).

## FILE: `sources/multimedia/v4l-utils/contrib/test/test-media`
- **Purpose:** Large root-only orchestration script for media subsystem compliance/stress testing across virtual drivers (`vivid`, `vim2m`, `vimc`, `vicodec`, `vidtv`, `visl`) plus CEC.
- **Important symbols/config:** Target flags (`all`, `mc`, per-driver); compat modes (`-32`, `-32-time64`); kmemleak/dmesg/setup/unload controls; extensive modprobe/unbind/rebind cycles; summary aggregation from “Total” lines.
- **Dependencies:** Kernel modules, `v4l2-ctl`, `v4l2-compliance`, `cec-*`, `media-ctl`, `dvbv5-*`, root/sysfs/debugfs.
- **Integration role:** End-to-end regression harness spanning API compliance, module lifecycle, and stress scenarios.
- **Risks/study notes:** Highly environment/kernel-config dependent; intrusive (module unload/rebind, system state changes); long runtime and failure modes can be non-local.

## FILE: `sources/multimedia/v4l-utils/contrib/test/test-media-unload.pl`
- **Purpose:** Discover media modules and unload them in dependency-safe order.
- **Important symbols/config:** Builds dependency maps from `modinfo`; topological-ish removal (`orderdep`); loaded-module filter from `/proc/modules`.
- **Dependencies:** Perl, `modinfo`, `rmmod`, kernel module tree under `/lib/modules/.../drivers/media`.
- **Integration role:** Helper used by `test-media` for pre-test cleanup.
- **Risks/study notes:** Dependency parsing assumes `modinfo` formatting; unresolved deps reported but not auto-fixed; two-pass unload retry only.

## FILE: `sources/multimedia/v4l-utils/contrib/test/test_display.py`
- **Purpose:** Frontend for EDID/CEC display compliance and stress tests, with structured log capture and archiving.
- **Important symbols/config:** Subcommands (`edid-compliance`, `cec-compliance`, `cec-stress*`, `cec-ddc-reliability`); context managers for follower/monitor/DDC reader processes; per-run log directory + optional tarball.
- **Dependencies:** Python 3 stdlib, external tools (`edid-decode`, `cec-ctl`, `cec-compliance`, `cec-follower`), root privileges.
- **Integration role:** Operator-friendly wrapper around existing compliance binaries with reproducible logs.
- **Risks/study notes:** Uses string commands and split-based execution (careful with arg quoting); assumes exclusive CEC usage during tests; long stress runs and console target switching can disrupt host session.

## FILE: `sources/multimedia/v4l-utils/contrib/test/v4l2gl.c`
- **Purpose:** Capture RGB frames and display them via OpenGL texture in an X11 window.
- **Important symbols/config:** GLX setup, texture upload per dequeued frame, `capture()` loop with MMAP buffers.
- **Dependencies:** `libv4l2`, X11/GL/GLU, V4L2 streaming ioctls.
- **Integration role:** Visual capture/display sample combining V4L2 and GL.
- **Risks/study notes:** `out_dir` parameter unused despite CLI option; assumes `RGB24` capture support; limited event handling and no robust teardown on mid-loop failures.

## FILE: `sources/multimedia/v4l-utils/contrib/test/v4l2grab.c`
- **Purpose:** Feature-rich frame grabber supporting `read`/`mmap`/`userptr`, optional threading, raw or PPM output, and software format conversion to RGB24.
- **Important symbols/config:** `supported_formats[]` + conversion pipeline (`convert_to_rgb24`, YUV colorspace mapping); CLI toggles (`--no-libv4l`, `--raw`, `--thread-enable`, `--sleep-time`, `--fourcc`).
- **Dependencies:** `libv4l2` (optional bypass), V4L2 ioctls, pthreads.
- **Integration role:** Practical capture benchmark/debug tool with broad format handling beyond minimal examples.
- **Risks/study notes:** Conversion path only covers known single-planar formats; thread producer/consumer path is test-oriented and sensitive to queue assumptions; error handling still mostly fatal exits.

