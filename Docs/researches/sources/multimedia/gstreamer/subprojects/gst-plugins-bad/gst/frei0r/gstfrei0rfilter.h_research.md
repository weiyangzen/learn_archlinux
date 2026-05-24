# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/frei0r/gstfrei0rfilter.h

Source group: `group-024455-dfe64e9db3a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/frei0r/frei0r.h`
- **Purpose:** Defines the Frei0r 1.2 C ABI contract that effect plugins must export and hosts must consume.
- **Important symbols/config:** `FREI0R_MAJOR_VERSION/MINOR_VERSION`, plugin types (`F0R_PLUGIN_TYPE_*`), color models (`F0R_COLOR_MODEL_*`), param types (`F0R_PARAM_*`), structs `f0r_plugin_info_t` and `f0r_param_info_t`, lifecycle/render entrypoints (`f0r_init`, `f0r_construct`, `f0r_update`, `f0r_update2`, etc.).
- **Dependencies:** Uses GLib fixed types (`guint32`); otherwise pure C ABI.
- **Integration role:** Upstream spec for all wrappers in this directory; GStreamer wrapper validates plugin metadata against these enums/types.
- **Risks:** Strict runtime constraints (frame alignment, size multiples of 8, allowed ranges [0..1], thread rules) are easy for third-party plugins to violate; host must defensively reject unsupported values.
- **Study notes:** Header comments document plugin discovery order and `FREI0R_PATH` override, plus concurrency guarantees that wrapper locking should respect.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/frei0r/gstfrei0r.c`
- **Purpose:** Core bridge utilities plus dynamic discovery/registration of external Frei0r shared libraries.
- **Important symbols/config:** `gst_frei0r_caps_from_color_model`, `gst_frei0r_klass_install_properties`, property cache helpers, `register_plugin`, recursive `register_plugins`, `plugin_init` with default search paths and `FREI0R_PATH`.
- **Dependencies:** GLib/GObject/GModule, GStreamer core/video caps helpers, Frei0r ABI header.
- **Integration role:** Central entrypoint (`GST_PLUGIN_DEFINE`) that scans disk, loads each effect module, validates ABI fields, and dispatches registration to filter/src/mixer wrappers.
- **Risks:**  
  - `invalid_frei0r_plugin:` unconditionally calls `ftable.deinit()` even when symbol lookup for `f0r_deinit` may have failed.  
  - `gst_frei0r_instance_construct()` sets params without checking `construct()` return first.  
  - Minor property naming inconsistency (`-Y` uppercase for position Y).
- **Study notes:** Registration dedupes by `vendor + filename` and honors precedence by scan order (user/home before system paths).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/frei0r/gstfrei0r.h`
- **Purpose:** Shared internal interface between loader and concrete wrapper element types.
- **Important symbols/config:** `GstFrei0rFuncTable`, `GstFrei0rProperty`, `GstFrei0rPropertyValue`, register return enum, helper APIs for property install/get/set, caps mapping, instance construction.
- **Dependencies:** GStreamer core + Frei0r ABI.
- **Integration role:** Normalizes dynamic function pointers and parameter marshalling so src/filter/mixer implementations reuse one property/caps path.
- **Risks:** String ownership is manual (`char*` in union), so cache init/free symmetry must be preserved everywhere.
- **Study notes:** `prop_id` vs `prop_idx` split is key: one Frei0r param can map to multiple GObject properties (color/position components).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/frei0r/gstfrei0rfilter.c`
- **Purpose:** Wraps Frei0r filter plugins as `GstVideoFilter` elements.
- **Important symbols/config:** `gst_frei0r_filter_transform`, `set_caps`, `before_transform`, dynamic class registration in `gst_frei0r_filter_register`.
- **Dependencies:** GStreamer video base-transform API and shared Frei0r bridge helpers.
- **Integration role:** Single-input/single-output execution path; lazily constructs Frei0r instance on first frame and forwards frames to `update`/`update2`.
- **Risks:** Buffer map return values are not checked in transform path; timestamp-to-time conversion assumes valid timestamp semantics.
- **Study notes:** Uses `gst_object_sync_values()` per frame so Frei0r params can be animated via GStreamer control bindings.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/frei0r/gstfrei0rfilter.h`
- **Purpose:** Type/struct declarations for Frei0r filter wrapper class/instance.
- **Important symbols/config:** `GstFrei0rFilter` stores negotiated `width/height`, `f0r_instance`, property cache; class stores plugin info/function table and property metadata.
- **Dependencies:** `gstvideofilter`, video types, shared Frei0r bridge headers.
- **Integration role:** Data model used by `gstfrei0rfilter.c` lifecycle/property/transform callbacks.
- **Risks:** Macro-based type casts bypass runtime checks (intentional old-style GStreamer pattern).
- **Study notes:** Class keeps pointers to copied plugin metadata/function table prepared during dynamic registration.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/frei0r/gstfrei0rmixer.c`
- **Purpose:** Wraps Frei0r mixer2/mixer3 plugins as multi-sink GStreamer elements using `GstCollectPads`.
- **Important symbols/config:** `gst_frei0r_mixer_collected`, custom src/sink query+event handlers, caps negotiation helpers, state change handling, dynamic registration requiring `update2`.
- **Dependencies:** GStreamer core/video plus `gstcollectpads`; shared Frei0r bridge.
- **Integration role:** Synchronizes two/three sink streams, negotiates common caps, invokes Frei0r `update2`, outputs mixed frames.
- **Risks:**  
  - In collected path, input buffers are unreffed before `gst_buffer_unmap()`, which is unsafe ordering.  
  - Buffer map calls are not checked for failure.  
  - `collect_event` field is assigned but not used in this file (possible dead code/incomplete event forwarding logic).
- **Study notes:** Duration query returns minimum across sinks; latency query aggregates live latency across sink peers.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/frei0r/gstfrei0rmixer.h`
- **Purpose:** Type/struct declarations for Frei0r mixer wrapper.
- **Important symbols/config:** `GstFrei0rMixer` holds `GstCollectPads`, src/sink pads, negotiated caps/info, segment event storage, Frei0r instance/cache; class stores metadata/function table/properties.
- **Dependencies:** GStreamer core/video/base collectpads + shared Frei0r headers.
- **Integration role:** Structural contract for mixer lifecycle, negotiation, and collection logic in `gstfrei0rmixer.c`.
- **Risks:** Multiple mutable state fields (`caps`, `segment_event`, `f0r_instance`) require strict reset/finalize discipline.
- **Study notes:** Supports optional third sink via `sink2` for `F0R_PLUGIN_TYPE_MIXER3`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/frei0r/gstfrei0rsrc.c`
- **Purpose:** Wraps Frei0r source plugins as `GstPushSrc`.
- **Important symbols/config:** `gst_frei0r_src_fill`, seek/convert query handlers, caps fixate defaults (320x240@30), start/stop and set_caps.
- **Dependencies:** GStreamer base source/push source, video info helpers, shared Frei0r bridge.
- **Integration role:** Generates synthetic video frames by calling Frei0r source update functions with null inputs, timestamps by frame count/framerate.
- **Risks:** Frame-time math depends on valid negotiated framerate; if invalid/zero framerate slips through, conversions degrade.
- **Study notes:** Supports controlled parameter automation via stream-time sync before each generated frame.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/frei0r/gstfrei0rsrc.h`
- **Purpose:** Type/struct declarations for Frei0r source wrapper.
- **Important symbols/config:** Instance keeps `f0r_instance`, property cache, `GstVideoInfo`, frame counter `n_frames`; class mirrors info/function/property metadata pattern.
- **Dependencies:** `gstpushsrc`, video types, shared Frei0r bridge.
- **Integration role:** Backing data structures for source implementation callbacks.
- **Risks:** Persistent `n_frames`-based timing needs correct reset on seeks/state transitions (implemented in `.c`).
- **Study notes:** Uses `GST_FORMAT_TIME` as source format to align with timestamp-driven control updates.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/frei0r/meson.build`
- **Purpose:** Build definition for the Frei0r wrapper plugin module in `gst-plugins-bad`.
- **Important symbols/config:** `frei0r_sources`, `frei0r_headers`, docs source aggregation, feature gate `get_option('frei0r').disabled()`, shared library target `gstfrei0r`.
- **Dependencies:** `gstbase_dep`, `gstvideo_dep`, `gmodule_dep`, plugin install dir from parent build.
- **Integration role:** Produces installable GStreamer plugin library that performs runtime discovery of external Frei0r effect modules.
- **Risks:** Runtime usefulness depends on system-installed Frei0r effect `.so/.dll` files; this module is only a host bridge.
- **Study notes:** `plugin_sources += { 'frei0r': ... }` wires these files into plugin docs/introspection bookkeeping.

