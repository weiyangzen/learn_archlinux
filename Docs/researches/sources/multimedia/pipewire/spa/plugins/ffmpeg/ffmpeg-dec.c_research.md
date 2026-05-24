# Research: sources/multimedia/pipewire/spa/plugins/ffmpeg/ffmpeg-dec.c

Source group: `group-025593-d04032c09ab2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/plugins/ffmpeg/ffmpeg-dec.c`
- **Purpose**: SPA node implementation for an FFmpeg-based decoder, but currently mostly a scaffold/stub (no actual decode path or FFmpeg codec usage in `process`).
- **Important symbols/config**:
  - Core state: `struct impl`, single input/output ports (`in_ports[1]`, `out_ports[1]`), `started` flag.
  - Port format negotiation: `port_enum_formats`, `port_get_format`, `port_set_format`, `impl_node_port_enum_params`, `impl_node_port_set_param`.
  - Processing entrypoint: `impl_node_process` only checks output IO + negotiated format and returns `SPA_STATUS_OK`.
  - Factory hooks: `spa_ffmpeg_dec_get_size`, `spa_ffmpeg_dec_init`.
- **Dependencies**:
  - SPA node/port/pod APIs (`spa/node/*`, `spa/pod/*`, `spa/param/video/*`).
  - Local header `ffmpeg.h` for exported init/size symbols.
  - No direct libavcodec calls in this file.
- **Integration role**:
  - Provides a `SPA_TYPE_INTERFACE_Node` implementation used by the plugin factory in `ffmpeg.c`.
  - Advertises 1 input + 1 output port; supports `SPA_PARAM_EnumFormat` and `SPA_PARAM_Format` metadata surface.
- **Risks / gaps**:
  - Functional stub: `enum_params`, `set_param`, `set_io`, `port_use_buffers`, `port_reuse_buffer` return `-ENOTSUP`.
  - `port_enum_formats` and `port_get_format` return `*param = NULL`; no real format POD emission.
  - `started` is set on start/pause but ignored by `process`.
  - Validation logic likely too permissive: `if (media_type != video && media_subtype != raw)` should likely be stricter for mismatched subtype/type combinations.
- **Study notes**:
  - This is best read as a minimal SPA node lifecycle template, not a production decoder implementation.
  - Compare with mature SPA codec plugins to understand expected buffer flow and real format enumeration.

### `sources/multimedia/pipewire/spa/plugins/ffmpeg/ffmpeg-enc.c`
- **Purpose**: SPA node scaffold for FFmpeg encoding; structurally parallel to decoder, but likewise mostly unimplemented.
- **Important symbols/config**:
  - Same core layout (`struct impl`, `struct port`, `struct buffer`) and method table wiring as decoder.
  - `impl_node_process` only checks output `SPA_IO_Buffers` and `have_format`; no encode work.
  - Exported entrypoints: `spa_ffmpeg_enc_get_size`, `spa_ffmpeg_enc_init`.
- **Dependencies**:
  - SPA APIs for node lifecycle, parameter negotiation, IO buffer binding.
  - Local `ffmpeg.h`; no direct libavcodec usage here.
- **Integration role**:
  - Encoder-side node backend selected by factory in `ffmpeg.c` for codecs identified as encoders.
- **Risks / gaps**:
  - `port_enum_formats` is hard `-ENOTSUP`, so format discovery is effectively absent.
  - Buffer usage/reuse unimplemented (`-ENOTSUP`), preventing real data path integration.
  - Same likely validation issue in `port_set_format` (`&&` condition may admit invalid type/subtype combinations).
  - `started` flag currently has no runtime effect.
- **Study notes**:
  - File is near-clone of decoder scaffold; useful for understanding expected symmetry of encoder/decoder node contracts.

### `sources/multimedia/pipewire/spa/plugins/ffmpeg/ffmpeg.c`
- **Purpose**: Plugin factory entry that enumerates FFmpeg codecs and exposes each as a SPA handle factory (`encoder.<name>` / `decoder.<name>`).
- **Important symbols/config**:
  - Factory init wrappers: `ffmpeg_dec_init`, `ffmpeg_enc_init`.
  - Interface enumeration: `ffmpeg_enum_interface_info` advertises only `SPA_TYPE_INTERFACE_Node`.
  - Codec iteration abstraction: `find_codec_by_index` with version split:
    - New FFmpeg: `av_codec_iterate`.
    - Old FFmpeg: `av_codec_next` (+ `avcodec_register_all()`).
  - Main export: `spa_handle_factory_enum`.
- **Dependencies**:
  - SPA plugin/factory APIs.
  - FFmpeg libavcodec (`AVCodec`, `av_codec_is_encoder`, iteration APIs, version macros).
- **Integration role**:
  - Dynamic discovery layer connecting FFmpeg codec registry to PipeWire SPA plugin factory model.
  - Assigns backend functions (`spa_ffmpeg_enc_*` or `spa_ffmpeg_dec_*`) per codec role.
- **Risks / gaps**:
  - Uses static mutable iteration state in `find_codec_by_index`; not obviously thread-safe/reentrant.
  - Exposes many factories even though encoder/decoder backends are currently stub-like, which may create “present but nonfunctional” nodes.
- **Study notes**:
  - Key architectural file: explains why plugin exports many factory names from one shared object.

### `sources/multimedia/pipewire/spa/plugins/ffmpeg/ffmpeg.h`
- **Purpose**: Public internal header declaring encoder/decoder SPA init and size functions used by factory glue.
- **Important symbols/config**:
  - `spa_ffmpeg_dec_init`, `spa_ffmpeg_enc_init`.
  - `spa_ffmpeg_dec_get_size`, `spa_ffmpeg_enc_get_size`.
- **Dependencies**:
  - Forward declarations for SPA core structs (`spa_handle`, `spa_support`, `spa_dict`, `spa_handle_factory`).
- **Integration role**:
  - Contract boundary between per-node implementation files (`ffmpeg-dec.c`, `ffmpeg-enc.c`) and plugin entry (`ffmpeg.c`).
- **Risks / gaps**:
  - Minimal and clean; no obvious risk in header itself.
- **Study notes**:
  - Confirms two-path architecture (separate encoder/decoder implementations selected at factory enumeration time).

### `sources/multimedia/pipewire/spa/plugins/ffmpeg/meson.build`
- **Purpose**: Build definition for FFmpeg SPA plugin shared library.
- **Important symbols/config**:
  - `ffmpeg_sources`: `ffmpeg.c`, `ffmpeg-dec.c`, `ffmpeg-enc.c`.
  - Builds `shared_library('spa-ffmpeg', ...)`.
  - Install target: `${spa_plugindir}/ffmpeg`.
- **Dependencies**:
  - `spa_dep`, `avcodec_dep`.
- **Integration role**:
  - Produces runtime-loadable SPA plugin module that PipeWire discovers under plugin dir.
- **Risks / gaps**:
  - Build links only `avcodec`; if future implementation needs `avutil`/`swscale`/`avformat`, meson deps must expand.
- **Study notes**:
  - Current dependency set aligns with current code usage (factory-level codec enumeration only).

