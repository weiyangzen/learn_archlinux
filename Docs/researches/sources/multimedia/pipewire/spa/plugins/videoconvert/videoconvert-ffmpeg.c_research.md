# Research: sources/multimedia/pipewire/spa/plugins/videoconvert/videoconvert-ffmpeg.c

Source group: `group-025601-197f536faa40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/plugins/videoconvert/meson.build`
- **Purpose**: Builds the `spa-videoconvert` plugin and conditionally adds FFmpeg-backed conversion support.
- **Important symbols/config**:
  - `videoconvert_sources`: always includes `videoadapter.c`, `videoconvert-dummy.c`, `plugin.c`.
  - FFmpeg gate: `if avcodec_dep.found() and avutil_dep.found() and swscale_dep.found()`.
  - Adds `-D HAVE_VIDEOCONVERT_FFMPEG` and links `videoconvert_ffmpeg` static lib when available.
  - Installs shared lib as `spa-videoconvert` under `spa_plugindir/videoconvert`.
- **Dependencies**:
  - Always: `spa_dep`, `mathlib`.
  - Optional: `avcodec`, `avutil`, `swscale`.
- **Integration role**: Build-time feature switch controls whether runtime factory enumeration can expose FFmpeg converter.
- **Risks**:
  - Static lib target name string is `"videoconvert_fmmpeg"` (double-`m`), likely typo; harmless unless external scripts/tools expect canonical naming.
  - Feature behavior differs by build environment (with/without FFmpeg).

## `sources/multimedia/pipewire/spa/plugins/videoconvert/plugin.c`
- **Purpose**: SPA plugin entry point that enumerates available handle factories.
- **Important symbols/config**:
  - Exports `spa_handle_factory_enum(...)`.
  - Always exposes:
    - `spa_videoadapter_factory`
    - `spa_videoconvert_dummy_factory`
  - Conditionally exposes `spa_videoconvert_ffmpeg_factory` behind `#if HAVE_VIDEOCONVERT_FFMPEG`.
- **Dependencies**: SPA plugin/log support headers; depends on factories defined in sibling C files.
- **Integration role**: Registry bridge between loader and concrete node implementations.
- **Risks**:
  - Factory ordering is index-based; consumers assuming fixed indices across builds may break when FFmpeg is absent/present.

## `sources/multimedia/pipewire/spa/plugins/videoconvert/videoadapter.c`
- **Purpose**: Adapter node that wraps a follower node and optionally a converter node, negotiating formats/buffers and forwarding node API/events.
- **Important symbols/config**:
  - Core state: `struct impl` with `follower`, `target`, optional `convert`.
  - Mode handling: `reconfigure_mode(...)` toggles passthrough vs convert (`SPA_PARAM_PORT_CONFIG_MODE_*`).
  - Negotiation:
    - `negotiate_format()`, `configure_format()`, `negotiate_buffers()`.
    - `update_param_peer_formats()` pushes follower enum formats to converter via `SPA_PARAM_PeerEnumFormat`.
  - Latency/tag propagation: `recalc_latency()`, `recalc_tag()`.
  - Processing orchestration: `impl_node_process()` contains different scheduling loops for input/output/driver paths.
  - Converter loading: `load_converter()` uses `video.adapt.converter` and plugin loader; passes `convert.direction`.
  - Startup logic in `impl_init()`:
    - requires `video.adapt.follower` pointer in `info`.
    - loads optional converter and defaults mode accordingly.
- **Dependencies**:
  - Heavy SPA node/param/pod APIs, plugin loader, CPU alignment API.
  - Runtime dependency on converter factory configured by `video.adapt.converter`.
- **Integration role**:
  - Central orchestrator connecting arbitrary follower nodes to converter implementations.
  - Hides complexity from upstream by presenting unified node interface.
- **Risks**:
  - Complex re-entrant state flags (`in_set_param`, `in_recalc`, `in_enum_sync`, `follower_removing`) are correctness-sensitive.
  - Extensive stack allocations (`alloca`) and dynamic pod operations; malformed/extreme params could stress paths.
  - Uses pointer deserialization (`"pointer:%p"`) for follower injection; invalid pointers are fatal.
  - TODO notes indicate converter bootstrap assumptions are not fully generalized.

## `sources/multimedia/pipewire/spa/plugins/videoconvert/videoconvert-dummy.c`
- **Purpose**: Minimal “dummy” converter factory implementing node/config surface but no real media conversion.
- **Important symbols/config**:
  - Factory: `spa_videoconvert_dummy_factory` (`SPA_NAME_VIDEO_CONVERT_DUMMY`).
  - Supports node params for `EnumPortConfig`, `PortConfig`, `PropInfo`.
  - `reconfigure_mode()` only accepts `SPA_PARAM_PORT_CONFIG_MODE_none`; others return `-ENOTSUP`.
  - Most data-plane methods (`process`, buffer use, format enum/set) return `-ENOTSUP`.
- **Dependencies**: SPA node/pod/format APIs only; no FFmpeg.
- **Integration role**:
  - Safe fallback factory and capability placeholder.
  - Adapter can detect `"video.convert.dummy"` and force passthrough behavior.
- **Risks**:
  - If selected as active converter unexpectedly, negotiation/processing functionality is effectively absent.
  - Useful for wiring/tests, not for actual conversion.

## `sources/multimedia/pipewire/spa/plugins/videoconvert/videoconvert-ffmpeg.c`
- **Purpose**: Full converter node using FFmpeg decode/scale/encode for raw, MJPEG, and H264 paths.
- **Important symbols/config**:
  - Factory: `spa_videoconvert_ffmpeg_factory` name `SPA_NAME_VIDEO_CONVERT".ffmpeg"`.
  - Format map: `format_info[]` maps SPA video formats to `AVPixelFormat` + DSP variants.
  - Mode/profile:
    - `reconfigure_mode()` configures ports for `dsp` or `convert`, optional monitor/control.
    - Per-port format negotiation in `port_param_enum_format()`, `transform_format()`, `calc_diff()`.
  - Core setup path: `setup_convert()` chooses decoder/encoder/sws pipeline based on in/out subtypes and dimensions.
  - Runtime process path: `impl_node_process()`
    - consumes input buffer
    - optional decode
    - optional `sws_scale_frame` conversion
    - optional encode
    - writes/queues output buffer and metadata
  - Buffer model:
    - up to `MAX_BUFFERS=32`, supports mmap for mappable data.
    - passthrough allocation when formats equal (`fmt_passthrough`).
  - Config keys read in `impl_init()`:
    - `clock.quantum-limit`
    - `SPA_KEY_PORT_IGNORE_LATENCY`
    - `SPA_KEY_PORT_GROUP`
    - `monitor.passthrough`
    - `convert.direction`
- **Dependencies**:
  - FFmpeg libs: `libavcodec`, `libswscale`, `libavutil`.
  - SPA node/param/pod/control APIs and optional data loop.
- **Integration role**:
  - Main production converter backend used by `videoadapter` when available/configured.
  - Implements peer-format aware negotiation and bidirectional port parameter propagation.
- **Risks**:
  - Several property plumbing stubs (`videoconvert_set_param` no-op) suggest unimplemented tuning knobs.
  - `impl_node_set_callbacks()` is a no-op; callback-driven behaviors may be intentionally unsupported or incomplete.
  - Decode/encode/convert error handling is strict (`-EIO`), so bad frames/codec edge cases may hard-fail stream.
  - Memory handling relies on correct chunk sizes/planes alignment; mismatch can cause invalid copies or failures.

## Study notes
- Read this subsystem as a 3-layer stack: **plugin registry (`plugin.c`) → adapter orchestration (`videoadapter.c`) → concrete converter backend (dummy/ffmpeg)**.
- Most negotiation complexity lives in adapter + FFmpeg format enumeration logic; start tracing from `SPA_PARAM_PortConfig` and `SPA_PARAM_Format`.
- For debugging runtime issues, key checkpoints are:
  1. factory selection (`video.adapt.converter`, FFmpeg build flag),
  2. mode transitions (`reconfigure_mode`),
  3. format/buffer negotiation (`negotiate_format`, `port_set_format`, `use_buffers`),
  4. process loop statuses (`NEED_DATA`/`HAVE_DATA`/`EPIPE`).

