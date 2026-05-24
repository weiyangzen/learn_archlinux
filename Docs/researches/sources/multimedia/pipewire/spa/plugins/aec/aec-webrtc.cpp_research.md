# Research: sources/multimedia/pipewire/spa/plugins/aec/aec-webrtc.cpp

Source group: `group-025565-781a9c2fcf6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/plugins/aec/aec-null.c`
- **Purpose**: Minimal AEC plugin implementing `SPA_TYPE_INTERFACE_AUDIO_AEC` as a passthrough. It copies capture (`rec`) to output (`out`) without echo cancellation.
- **Important symbols/config**
  - `struct impl`: holds `spa_handle`, `spa_audio_aec`, logger, hook list, and `channels`.
  - `null_init(...)`: stores `info->channels` into `impl->channels`.
  - `null_run(...)`: per-channel `memcpy` from `rec[i]` to `out[i]`.
  - `impl_aec`: method table with `.init` and `.run`.
  - Factory/export chain: `spa_aec_null_factory` and `spa_handle_factory_enum(...)`.
- **Dependencies**
  - SPA interfaces/utilities: `spa/interfaces/audio/aec.h`, logging, names, plugin support.
  - No external DSP library dependency.
- **Integration role**
  - Loadable SPA plugin under AEC category (`SPA_NAME_AEC`), likely used as fallback/test backend when real AEC is unavailable.
  - Advertises exactly one interface: `SPA_TYPE_INTERFACE_AUDIO_AEC`.
- **Risks / limitations**
  - No processing/latency handling beyond direct copy.
  - Assumes `rec/out` channel arrays match `impl->channels`; no runtime bounds validation in `null_run`.
- **Study notes**
  - Good reference for SPA handle/factory lifecycle (`get_size` → `init` → `get_interface` → `clear`).
  - Baseline behavior useful for comparing functional regressions in real AEC implementations.

### `sources/multimedia/pipewire/spa/plugins/aec/aec-webrtc.cpp`
- **Purpose**: Full AEC plugin integrating WebRTC AudioProcessing with SPA AEC interface; supports init paths for multiple WebRTC API variants.
- **Important symbols/config**
  - `struct impl_data`: plugin state including `apm`, stream infos (`rec_info/out_info/play_info`), and channel-pointer scratch buffers.
  - `webrtc_get_spa_bool(...)`: bool arg parsing from SPA dict.
  - `webrtc_init2(...)`: main configuration and APM initialization.
    - Reads tunables like `webrtc.high_pass_filter`, `webrtc.noise_suppression`, `webrtc.gain_control`, plus version-specific keys.
    - `HAVE_WEBRTC` branch supports beamforming with JSON geometry:
      - `parse_point(...)`, `parse_mic_geometry(...)`
      - keys: `webrtc.mic-geometry`, optional `webrtc.target-direction`.
    - Enforces output channel rule: `out == rec` or mono output.
    - Builds `webrtc::ProcessingConfig`, initializes `apm`, stores infos/buffers.
  - `webrtc_init(...)`: legacy init wrapper using one `spa_audio_info_raw`; rejects channel mismatch after `init2`.
  - `webrtc_run(...)`:
    - Requires buffer duration be an integer multiple of 10ms.
    - Splits into 10ms blocks, calls `ProcessReverseStream` then `ProcessStream`.
    - Sets stream delay based on multi-block framing.
  - Lifecycle/factory: placement-new in `impl_init`, explicit destructor in `impl_clear`, `spa_aec_webrtc_factory`.
- **Dependencies**
  - SPA core headers/utilities and plugin APIs.
  - External WebRTC dependency via compile-time branches:
    - `HAVE_WEBRTC`, `HAVE_WEBRTC1`, or `HAVE_WEBRTC2`.
  - C++ STL (`memory`, `utility`) and version-specific WebRTC classes.
- **Integration role**
  - Primary real AEC backend (`impl->aec.name = "webrtc"`), installable as SPA AEC plugin.
  - Exposes both `.init` and `.init2` methods, enabling richer stream config when caller supports it.
- **Risks / limitations**
  - Strict 10ms frame-multiple requirement can hard-fail (`-EINVAL`) for incompatible buffer sizes.
  - Compile-time API branching increases maintenance risk; behavior/tuning differs by WebRTC version.
  - Several `FIXME/TODO` markers indicate incomplete tuning surface (AGC parameters, gains, suppression mapping).
  - Error handling logs failures in processing loops but continues; degraded audio may persist silently to callers except logs.
- **Study notes**
  - Key file for understanding SPA-to-WebRTC data flow: channel-planar float buffers, reverse/render then capture processing.
  - `init2` path is richer than `init`; callers needing beamforming/multistream semantics should prefer it.

### `sources/multimedia/pipewire/spa/plugins/aec/meson.build`
- **Purpose**: Build/install rules for AEC SPA plugins.
- **Important symbols/config**
  - Always builds `spa-aec-null` from `aec-null.c`.
  - Conditionally builds `spa-aec-webrtc` from `aec-webrtc.cpp` only if `webrtc_dep.found()`.
  - Installs both into `spa_plugindir / 'aec'`.
- **Dependencies**
  - Shared: `spa_dep`, `configinc`.
  - WebRTC plugin: additional `webrtc_dep`.
- **Integration role**
  - Governs availability of AEC backends at package/build time; null backend is guaranteed, WebRTC backend is optional.
- **Risks / limitations**
  - Runtime capability depends on build environment having WebRTC dependency resolved.
- **Study notes**
  - Packaging/debug starts here: if WebRTC AEC is missing at runtime, first verify `webrtc_dep` resolution during Meson configure.

