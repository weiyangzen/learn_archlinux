# Research: sources/multimedia/v4l-utils/include/linux/videodev2.h

Source group: `group-026274-7cf8ae6f5597`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/include/linux/videodev2.h`

- **Purpose:** Canonical V4L2 userspace API header (UAPI mirror) defining ABI-stable constants, enums, structs, and ioctl numbers for video/radio/SDR/touch/meta devices. It is the contract between applications (e.g., `v4l2-ctl`, ffmpeg/gstreamer backends) and kernel V4L2 drivers.

- **Important symbols/configuration:** Defines core type systems (`enum v4l2_buf_type`, `enum v4l2_memory`, `enum v4l2_colorspace`, transfer/quantization/ycbcr enums), capability bits (`V4L2_CAP_*`), pixel/meta/SDR FOURCC namespaces (`V4L2_PIX_FMT_*`, `V4L2_META_FMT_*`, `V4L2_SDR_FMT_*`), format structs (`v4l2_pix_format`, `_mplane`, `v4l2_format`), streaming/buffer structs (`v4l2_requestbuffers`, `v4l2_plane`, `v4l2_buffer`, `v4l2_create_buffers`), control API (`v4l2_queryctrl`, `v4l2_ext_control(s)`, control flags/types), timings/standards (`v4l2_std_id`, DV timings structs), event API (`v4l2_event*`), and the ioctl table (`VIDIOC_*`).

- **Dependencies:** Pulls `sys/time.h`, `linux/ioctl.h`, `linux/types.h`, plus companion UAPI headers `linux/v4l2-common.h` and `linux/v4l2-controls.h`. Many struct fields reference enums/flags defined across those headers, so they must stay version-aligned.

- **Integration role:** Central glue layer for all V4L2 operations: capability discovery (`VIDIOC_QUERYCAP`), format negotiation (`ENUM_FMT/G_FMT/S_FMT/TRY_FMT`), buffer lifecycle (`REQBUFS/QUERYBUF/QBUF/DQBUF/EXPBUF/STREAMON/OFF`), controls, events, tuner/audio, and advanced codec-stateless control payloads (H264/HEVC/VP9/AV1 structs via pointers in `v4l2_ext_control`).

- **Risks / pitfalls:** ABI sensitivity is high; struct packing/reserved fields/enum values must not be changed casually. Many deprecated aliases remain for compatibility (`*_PRIVATE`, legacy colorspace aliases, old caps), so new code should avoid them. Multi-planar vs single-planar handling is easy to misuse (`bytesused`, `length`, `m.planes` semantics differ). Color metadata defaults (`V4L2_MAP_*_DEFAULT`) can silently produce wrong colorimetry if apps omit explicit fields. Adding new buffer types/ioctls requires updating related validation macros and 32-bit compat paths (explicit reminder in file).

- **Study notes:** Read this as a layered API map: 1) discovery/caps, 2) format negotiation, 3) memory model, 4) queueing/streaming, 5) controls/events, 6) specialized domains (DV timings, VBI, codec controls). Focus first on `v4l2_format`, `v4l2_buffer`, `v4l2_ext_controls`, and `VIDIOC_*` workflow, since most user-visible behavior and bugs cluster there.

