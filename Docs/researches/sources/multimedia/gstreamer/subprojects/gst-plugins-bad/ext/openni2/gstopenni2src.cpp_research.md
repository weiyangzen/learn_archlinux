# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openni2/gstopenni2src.cpp

Source group: `group-024306-94a6f112c337`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openni2/gstopenni2.cpp`

- **Purpose**: Minimal plugin entrypoint; registers the `openni2src` element with GStreamer.
- **Important symbols/config**:
  - `plugin_init()` calls `GST_ELEMENT_REGISTER(openni2src, plugin)`.
  - `GST_PLUGIN_DEFINE(...)` provides plugin metadata (`name=openni2`, description, license, package origin).
- **Dependencies**:
  - GStreamer core (`gst/gst.h`).
  - Local element declaration (`gstopenni2src.h`).
- **Integration role**: Connects the compiled shared object to GStreamer’s plugin loader; without this file, `openni2src` is not discoverable.
- **Risks**:
  - No runtime checks beyond element registration; all functional correctness is delegated to `gstopenni2src`.
- **Study notes**:
  - This file is registration-only; behavior, caps, and device I/O live entirely in `gstopenni2src.cpp`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openni2/gstopenni2src.cpp`

- **Purpose**: Implements `openni2src`, a `GstPushSrc` that reads OpenNI2 depth/color streams (or `.oni` recordings) and outputs raw video buffers.
- **Important symbols/config**:
  - `G_DEFINE_TYPE(GstOpenni2Src, ..., GST_TYPE_PUSH_SRC)`.
  - Source pad caps template: `{RGBA, RGB, GRAY16_LE}`.
  - Properties:
    - `location` (device URI or file path).
    - `sourcetype` enum: `depth`, `color`, `both` (`both` marked experimental).
  - Key lifecycle hooks:
    - `start/stop`, `get_caps/set_caps`, `decide_allocation`, `change_state`, `fill`.
  - OpenNI setup/IO helpers:
    - `openni2_initialise_library`, `openni2_initialise_devices`, `openni2_read_gstbuffer`.
- **Dependencies**:
  - GStreamer base/video APIs (`GstBaseSrc`, `GstPushSrc`, `GstVideoInfo`, `GstBufferPool`, `GstVideoFrame`).
  - OpenNI2 C++ API (`openni::Device`, `VideoStream`, `VideoFrameRef`, `OpenNI::waitForAnyStream`).
- **Integration role**:
  - Initializes devices on `NULL->READY`.
  - Negotiates caps from detected stream modes/resolution.
  - Produces timestamped buffers in `fill` using OpenNI frame timestamps (normalized to first-frame PTS=0).
- **Risks**:
  - **Bug-prone return type mismatch**: `openni2_initialise_library()` returns `GST_FLOW_ERROR` on failure even though return type is `gboolean`; negative non-zero can evaluate as TRUE.
  - **Initialization result ignored**: class init calls `openni2_initialise_library()` but does not act on failure.
  - **Potential double-unref**: `gst_caps` is unreffed in both `dispose` and `finalize` without nulling in `dispose`.
  - **Color-only path hazard**: `waitForAnyStream()` always waits on `src->depth`; if only color stream is valid, read loop may fail/timeout.
  - **Global shutdown side effects**: failures call `openni::OpenNI::shutdown()` from instance-level paths, potentially impacting other users/instances.
  - `both` mode assumes compatible formats/resolution and encodes depth into 8-bit alpha (precision loss by design).
- **Study notes**:
  - Start/stop behavior is split across state transitions and BaseSrc hooks; verify call ordering when debugging stream start issues.
  - Caps are cached (`src->gst_caps`); renegotiation behavior depends on reset on `READY->NULL`.
  - Performance: per-frame copy/conversion loops are CPU-bound; no zero-copy path.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openni2/gstopenni2src.h`

- **Purpose**: Declares `GstOpenni2Src` type, class, and plugin registration symbol.
- **Important symbols/config**:
  - Standard GObject/GStreamer type macros (`GST_TYPE_OPENNI2_SRC`, cast/check helpers).
  - `struct _GstOpenni2Src` fields:
    - GStreamer state (`GstPushSrc`, caps/info, `oni_start_ts`, properties).
    - OpenNI objects (`Device`, `VideoStream`, `VideoMode`, pixel formats, frame refs, dimensions/fps).
  - `GST_ELEMENT_REGISTER_DECLARE(openni2src)`.
- **Dependencies**:
  - GStreamer core/base/video headers.
  - OpenNI2 header (`OpenNI.h`).
- **Integration role**:
  - Shared ABI contract between registration unit and implementation unit.
- **Risks**:
  - `GstOpenni2State` enum appears unused in provided implementation (possible legacy/stale API surface).
  - Raw pointer ownership requires strict lifecycle discipline (matches manual `new/delete` in `.cpp`).
- **Study notes**:
  - Useful map for tracing memory ownership and which fields are expected to be valid during each lifecycle phase.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openni2/meson.build`

- **Purpose**: Build wiring for the optional `openni2` plugin.
- **Important symbols/config**:
  - Sources: `gstopenni2.cpp`, `gstopenni2src.cpp`; header: `gstopenni2src.h`.
  - Adds plugin docs source mapping via `plugin_sources`.
  - Requires C++ language enablement gated by `get_option('openni2')`.
  - Dependency: `libopenni2 >= 0.26`.
  - Produces shared library `gstopenni2`, installed to `plugins_install_dir`.
- **Dependencies**:
  - Meson options, GStreamer video dep (`gstvideo_dep`), OpenNI2 dep, common plugin args/link args.
- **Integration role**:
  - Ensures plugin is only built when C++ and OpenNI2 are available; plugs into gst-plugins-bad plugin list.
- **Risks**:
  - Build silently skipped if `openni2` option disabled or dependency missing; runtime availability depends on packaging/environment.
- **Study notes**:
  - For deployment debugging, first confirm Meson option + `libopenni2` detection path before runtime/plugin-level investigation.

