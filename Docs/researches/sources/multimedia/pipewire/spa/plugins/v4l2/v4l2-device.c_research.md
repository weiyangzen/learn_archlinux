# Research: sources/multimedia/pipewire/spa/plugins/v4l2/v4l2-device.c

Source group: `group-025600-97959d264c8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/plugins/v4l2/meson.build`
- **Purpose:** Builds the `spa-v4l2` shared SPA plugin and installs it under `spa_plugindir/v4l2`.
- **Important config/symbols:** `v4l2_sources`, `v4l2_dependencies`, output target `shared_library('spa-v4l2', ...)`.
- **Dependencies:** Always `spa_dep`, `libinotify_dep`, `mathlib`; conditionally `libudev_dep` and `logind_dep`.
- **Integration role:** Controls which runtime factories are actually compiled in (`v4l2-udev.c` only when udev is available).
- **Risks:** Feature surface differs by build host (udev/logind optional), so runtime behavior can vary across distros.
- **Study notes:** Match this with `#ifdef HAVE_LIBUDEV` / `#ifdef HAVE_LOGIND` in C files to understand compiled capability matrix.

### `sources/multimedia/pipewire/spa/plugins/v4l2/v4l2-device.c`
- **Purpose:** Implements a SPA `Device` factory (`spa_v4l2_device_factory`) for a single V4L2 device path.
- **Important symbols/configuration:** `struct impl`, `struct props`, `emit_info()`, methods table `impl_device`.
- **Dependencies:** SPA device/event APIs and `spa_v4l2_open/close/is_capture` from `v4l2-utils.c`.
- **Integration role:** Emits device metadata and, when capture-capable, emits one child object of type `Node` with factory `SPA_NAME_API_V4L2_SOURCE`.
- **Risks:** Uses fixed-size buffers and `strncpy`; truncation and edge-case string termination need care. Opens hardware during info emission, so info queries can fail when permissions/device state changes.
- **Study notes:** `enum_params`/`set_param` are currently `-ENOTSUP`; this object is mainly discovery/description glue rather than a configurable runtime controller.

### `sources/multimedia/pipewire/spa/plugins/v4l2/v4l2-source.c`
- **Purpose:** Core SPA `Node` implementation for camera capture (`spa_v4l2_source_factory`).
- **Important symbols/configuration:** single output port (`CHECK_PORT` enforces only output/port0), `port_set_format`, `impl_node_process`, node/port param tables (`NODE_*`, `PORT_*`).
- **Dependencies:** SPA node/param/IO/control APIs; includes `v4l2-utils.c` for V4L2 I/O, format/control enumeration, streaming, buffer handling.
- **Integration role:** Negotiates format, buffers, IO areas, and commands (`ParamBegin/End`, `Start/Pause/Suspend`) to bridge PipeWire graph scheduling to V4L2 capture.
- **Risks:** Complex state machine across format/buffer/stream lifecycle; invalid ordering causes `-EIO`. Concurrency concerns exist between data-loop callbacks and control path if caller ordering is wrong.
- **Study notes:** Read alongside `v4l2-utils.c` as one logical unit; many “methods” here are thin orchestration around utility functions.

### `sources/multimedia/pipewire/spa/plugins/v4l2/v4l2-udev.c`
- **Purpose:** Implements udev-backed SPA `Device` enumerator (`spa_v4l2_udev_factory`) for dynamic `/dev/video*` discovery.
- **Important symbols/configuration:** `MAX_DEVICES`, `struct device`, `start_monitor/stop_monitor`, `enum_devices`, `process_udev_device`.
- **Dependencies:** `libudev`, SPA loop/device APIs, `inotify`; optional `sd-login` when `HAVE_LOGIND`.
- **Integration role:** Emits/removes device objects as hardware appears/disappears and as access permissions change.
- **Risks:** Hard cap of 64 tracked devices; ID extraction assumes `/dev/videoN` naming; permission-driven visibility can flap (udev + inotify + logind interactions).
- **Study notes:** Access control path is key: device may exist but stay un-emitted until readable/writable; this explains “device present but not listed” cases.

### `sources/multimedia/pipewire/spa/plugins/v4l2/v4l2-utils.c`
- **Purpose:** Shared V4L2 backend logic for open/close, format negotiation, control mapping, buffer import/allocation, and streaming I/O.
- **Important symbols/configuration:** `xioctl`, `spa_v4l2_enum_format`, `spa_v4l2_set_format`, `spa_v4l2_enum_controls`, `spa_v4l2_use_buffers`, `spa_v4l2_alloc_buffers`, `spa_v4l2_stream_on/off`, large `format_info[]` and colorimetry maps.
- **Dependencies:** Linux V4L2 ioctls (`QUERYCAP`, `ENUM_FMT`, `REQBUFS`, `QBUF/DQBUF`, `STREAMON/OFF`, etc.), mmap/dmabuf/userptr memory models, SPA pod builders.
- **Integration role:** Provides nearly all hardware-facing behavior used by `v4l2-source.c` and some helpers used by `v4l2-device.c`.
- **Risks:** Driver variability is heavily handled via fallbacks; still sensitive to non-compliant drivers. Buffer lifecycle is intricate (mmap/exported fd/userptr) and leak/corruption risk is concentrated here.
- **Study notes:** Best entry flow: `spa_v4l2_open` → format enum/set → buffer setup (`use` vs `alloc`) → stream on/off → recycle/clear.

### `sources/multimedia/pipewire/spa/plugins/v4l2/v4l2.c`
- **Purpose:** Plugin entrypoint exposing factory enumeration for this module.
- **Important symbols/configuration:** `spa_handle_factory_enum`, exported factories: source, optional udev enumerator, device.
- **Dependencies:** SPA plugin ABI, compile-time flag `HAVE_LIBUDEV`.
- **Integration role:** Defines discovery order of factories consumed by SPA loader.
- **Risks:** Factory availability depends on build flags; caller code must tolerate missing index 1 when libudev is disabled.
- **Study notes:** This file is small but defines module surface; check first when debugging “factory not found.”

### `sources/multimedia/pipewire/spa/plugins/v4l2/v4l2.h`
- **Purpose:** Shared local header for V4L2 plugin internals.
- **Important symbols/configuration:** `struct spa_v4l2_device`, log topic setup (`v4l2_log_topic`, `v4l2_log_topic_init`), prototypes for open/close/is_capture.
- **Dependencies:** Linux V4L2 types and SPA logging.
- **Integration role:** Minimal contract between plugin translation units (`v4l2-source.c`, `v4l2-device.c`, `v4l2-utils.c`, `v4l2.c`).
- **Risks:** Small fixed `path[64]` in `spa_v4l2_device`; path truncation is possible.
- **Study notes:** Keep this header and `v4l2-utils.c` aligned; fields like `active`/`have_format` are lifecycle guards used across files.

