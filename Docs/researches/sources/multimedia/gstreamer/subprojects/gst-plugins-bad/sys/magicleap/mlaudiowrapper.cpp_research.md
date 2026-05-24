# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/magicleap/mlaudiowrapper.cpp

Source group: `group-024572-92286a3816de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/magicleap/meson.build`
- **Purpose:** Build wiring for the `magicleap` GStreamer plugin (`gstmagicleap`) and documentation source registration.
- **Important symbols/configuration:**  
  - `magicleap_sources`, `magicleap_headers` define compilation units.  
  - `plugin_sources += { 'magicleap': ... }` feeds plugin-doc generation metadata.  
  - Optional dependency gating via `get_option('magicleap')` and `cc.find_library(...)`.  
  - C++ flags explicitly disable exceptions/RTTI (`-fno-exceptions`, `-fno-rtti`).
- **Dependencies:** `ml_audio`, `lumin_rt_core_1_7`, `lumin_rt_app_1_7`, plus GStreamer core/base/audio deps.
- **Integration role:** Adds `gstmagicleap` shared library to `plugins` only when `libmlaudio_dep` is found.
- **Risks:** Version-pinned Lumin libs (`*_1_7`) can break on SDK updates; build may partially succeed/fail depending on optional feature flag and library presence.
- **Study notes:** Confirms this backend is platform-specific and intentionally optional in gst-plugins-bad builds.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/magicleap/mlaudiosink.c`
- **Purpose:** Implements `GstAudioSink` subclass `mlaudiosink` for Magic Leap/LuminOS audio output, including optional spatial audio path.
- **Important symbols/configuration:**  
  - `GstMLAudioSink` state: `audio_node`, `app`, `wrapper`, buffer bookkeeping, mutex/cond, pause/stop flags.  
  - Pad caps restricted to `audio/x-raw`, `S16LE`, channels `1..2`, rate `16000..48000`, interleaved.  
  - GObject pointer properties: `audio-node` and `app` for app-managed C++ interop.  
  - Bus element messages: `"gst.mlaudiosink.need-app"` then `"gst.mlaudiosink.need-audio-node"`.
- **Dependencies:** GStreamer audio/base classes, GLib threading primitives, and `GstMLAudioWrapper` for ML/Lumin API calls.
- **Integration role:** Runtime bridge between GStreamer pull/write model and Magic Leap output stream callbacks/buffers; registers element with rank `GST_RANK_PRIMARY + 10`.
- **Risks:**  
  - Complex cross-thread lifecycle (`active_sinks` hack) to avoid callback-after-destroy crashes.  
  - Raw `gpointer` ownership for C++ objects (`app`, `audio_node`) is external and unsafe if caller mismanages lifetimes.  
  - Pause/stop behavior depends on buffering timing and platform callback ordering.
- **Study notes:** Key logic lives in `prepare`/`write`/`unprepare`; `invoke_sync` + message protocol enforces platform requirement that node/sound creation occur on app main thread, same loop iteration.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/magicleap/mlaudiosink.h`
- **Purpose:** Public element type declaration for `GstMLAudioSink`.
- **Important symbols/configuration:** `GST_TYPE_ML_AUDIO_SINK`, `G_DECLARE_FINAL_TYPE`, `GST_ELEMENT_REGISTER_DECLARE(mlaudiosink)`.
- **Dependencies:** `gst/gst.h`, `gst/audio/gstaudiosink.h`.
- **Integration role:** Enables type registration/use across plugin translation units and plugin init.
- **Risks:** Minimal; mostly ABI/type declaration surface.
- **Study notes:** No property/method API exposed here beyond base GObject type declaration.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/magicleap/mlaudiowrapper.cpp`
- **Purpose:** C++ bridge wrapping Magic Leap C audio API and Lumin C++ scene/app APIs behind C-callable functions.
- **Important symbols/configuration:**  
  - `_GstMLAudioWrapper` holds `BaseApp*`, `AudioNode*`, `MLHandle`.  
  - `convert_buffer_format()` maps `MLAudioBufferFormat` to `lumin::AudioBufferFormat`.  
  - `gst_ml_audio_wrapper_create_sound()` chooses node-based (`createSoundWithOutputStream`) vs direct `MLAudioCreateSoundWithOutputStream`.  
  - `gst_ml_audio_wrapper_invoke_sync()` dispatches callbacks on app main thread when `app` exists.
- **Dependencies:** `ml_audio.h`, `lumin/BaseApp.h`, `lumin/Prism.h`, `lumin/node/AudioNode.h`, GLib alloc/assert helpers.
- **Integration role:** Isolates platform-specific C++/threading constraints from C sink implementation.
- **Risks:**  
  - Mixed mode invariants (`node` vs `handle`) rely on caller discipline; some methods require valid handle.  
  - Destructor path differs by mode; node destruction is caller-owned, increasing misuse risk.  
  - Main-thread sync captures local `ret` by reference; safe here but sensitive to API behavior assumptions.
- **Study notes:** Wrapper is intentionally thin; most policy (when to call what) is in `mlaudiosink.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/magicleap/mlaudiowrapper.h`
- **Purpose:** C header exposing opaque `GstMLAudioWrapper` API used by the C sink.
- **Important symbols/configuration:** Constructor/destructor, sound lifecycle (`create/pause/resume/stop`), latency/buffer APIs, `set_handle`, `set_node`, and `invoke_sync` callback typedef.
- **Dependencies:** GStreamer headers and `ml_audio.h` types (`MLResult`, `MLHandle`, `MLAudioBufferFormat`, etc.).
- **Integration role:** Stable boundary between C sink and C++ implementation file.
- **Risks:** API does not encode ownership/lifetime contracts for external `app`/`audio_node` pointers; correctness depends on caller behavior.
- **Study notes:** Opaque struct keeps C side decoupled from C++ types and headers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/magicleap/plugin.c`
- **Purpose:** Plugin entrypoint and registration for Magic Leap elements.
- **Important symbols/configuration:**  
  - Global debug category `mgl_debug`.  
  - `plugin_init()` registers `mlaudiosink`.  
  - `GST_PLUGIN_DEFINE(...)` declares plugin metadata (`name=magicleap`, LGPL, package/origin fields).
- **Dependencies:** GStreamer plugin loader/runtime and `mlaudiosink` declaration.
- **Integration role:** Connects compiled shared object to GStreamer’s dynamic plugin system.
- **Risks:** Low; failures mostly limited to element registration returning false.
- **Study notes:** Single-element plugin currently; expansion point is additional `GST_ELEMENT_REGISTER(...)` calls in `plugin_init`.

