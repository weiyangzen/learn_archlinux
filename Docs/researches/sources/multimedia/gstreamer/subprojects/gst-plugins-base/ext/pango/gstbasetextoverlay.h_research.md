# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/pango/gstbasetextoverlay.h

Source group: `group-024730-453ff595bd6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/pango/gstbasetextoverlay.c`

- **Purpose**: Core `GstElement` implementation for text-on-video overlay behavior shared by `textoverlay`, `timeoverlay`, and `clockoverlay`; handles text/video sync, rendering, negotiation, and compositing.
- **Important symbols/config**: Large property surface (`text`, alignment, `xpos/ypos`, `x-absolute/y-absolute`, `font-desc`, `color`, `outline-color`, `draw-shadow`, `draw-outline`, `wait-text`, `auto-resize`, `scale-mode`, `response-time-compensation`); enum type registrars; pad templates for `video_sink`/`src`; `need_render`, `attach_compo_to_buffer`, `text_buffer_running_time(_end)`.
- **Dependencies**: GStreamer core/video APIs (caps/query/segment, `GstVideoOverlayComposition` + meta), Pango+Cairo for glyph layout/rasterization, GLib threading (`GMutex`/`GCond`), math/string.
- **Integration role**: Negotiates whether to attach composition metadata or blend into pixels; synchronizes text buffers against video running-time; can render internal default text if text pad is unlinked; exposes subclass hook `klass->get_text`.
- **Risks**: Complex lock/wait logic in `video_chain`/`text_chain` is deadlock/starvation-prone if future edits violate broadcast/pop ordering; format-specific shading paths are incomplete (`FIXME` for some formats/stride correctness); invalid UTF-8 handling mutates copied buffer text; alternate render uses static `alt_idx` (shared across instances).
- **Study notes**: Key flow is `setcaps -> negotiate -> render_text -> set_composition -> push_frame`; inspect `wait_text` behavior and segment clipping edge cases first when debugging subtitle timing issues.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/pango/gstbasetextoverlay.h`

- **Purpose**: Public/semipublic base type contract for text overlay family.
- **Important symbols/config**: Enum definitions for vertical/horizontal align, wrap, line alignment, scale mode; `GstBaseTextOverlay` struct fields for pads, segments, render/cache state, properties, synchronization primitives; class vfunc `get_text`.
- **Dependencies**: `gst/gst.h`, `gst/video/video.h`, `gst/video/video-overlay-composition.h`, `pango/pangocairo.h`.
- **Integration role**: Shared ABI/layout enabling subclasses to override text generation while reusing rendering/compositing pipeline.
- **Risks**: Struct is not private and contains many mutable fields; subclass misuse can break thread-safety or negotiation assumptions.
- **Study notes**: Cross-check this header with `.c` property IDs and lock expectations before extending subclasses.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/pango/gstclockoverlay.c`

- **Purpose**: Subclass of `GstBaseTextOverlay` that overlays wall-clock time strings.
- **Important symbols/config**: `time-format` property (`strftime` pattern), `gst_clock_overlay_render_time`, subclass `get_text` combining `default_text` + current time; default top-left placement and monospace font in init.
- **Dependencies**: libc time (`time`, `localtime_r`/`localtime`, `strftime`/`wcsftime`), Pango context configuration, base overlay API.
- **Integration role**: Registers `clockoverlay` element and provides dynamic per-frame text generation without needing text sink input.
- **Risks**: Formatting buffer fixed at 256 chars; empty output when format expansion fails; time-zone updates rely on `tzset()` path; render invalidation depends on comparing new text with cached previous text.
- **Study notes**: For behavior changes, focus on `get_text` and `time-format` setter; rendering/compositing remains in base class.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/pango/gstclockoverlay.h`

- **Purpose**: Type and instance structure declaration for clock overlay element.
- **Important symbols/config**: `GstClockOverlay` embeds `GstBaseTextOverlay`; stores `format`, Windows `wformat`, and cached `text`.
- **Dependencies**: Base overlay header; GCC-only `strftime` macro workaround.
- **Integration role**: Exposes type macros and compatible layout for class implementation.
- **Risks**: Header-level `#define strftime my_strftime` hack can surprise includes/order if reused broadly.
- **Study notes**: Keep include boundaries tight to avoid format-macro side effects.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/pango/gstpangoelement.c`

- **Purpose**: One-time initialization helper for shared debug category in pango elements.
- **Important symbols/config**: `GST_DEBUG_CATEGORY (pango_debug)`; `pango_element_init()` guarded by `g_once_init_enter/leave`.
- **Dependencies**: GStreamer debug subsystem, GLib one-time init.
- **Integration role**: Called during each element registration macro (`*_REGISTER_DEFINE_WITH_CODE`) to ensure consistent debug category setup.
- **Risks**: Minimal; mostly bootstrap logic.
- **Study notes**: Useful anchor for enabling targeted `GST_DEBUG=pango:*`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/pango/gstpangoelements.h`

- **Purpose**: Shared declarations for pango plugin internals and element registration.
- **Important symbols/config**: `pango_element_init()` internal declaration; `GST_ELEMENT_REGISTER_DECLARE(...)` for `textoverlay`, `timeoverlay`, `clockoverlay`, `textrender`.
- **Dependencies**: GStreamer core headers/macros.
- **Integration role**: Common include used by plugin and element source files to wire registration.
- **Risks**: None significant; mostly linkage glue.
- **Study notes**: Registration declarations must match element define macros in implementation files.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/pango/gstpangoplugin.c`

- **Purpose**: Plugin entry point and element registration list for `gstpango`.
- **Important symbols/config**: `plugin_init` uses `GST_ELEMENT_REGISTER(...)` for all four elements; `GST_PLUGIN_DEFINE` metadata (`pango`, description, version/license/package).
- **Dependencies**: `gstpangoelements.h`, GStreamer plugin API.
- **Integration role**: Single dynamic plugin unit exposing all pango-based text elements.
- **Risks**: Registration uses `ret |= ...` (bitwise OR with gboolean), which is idiomatic here but can hide per-element failure source unless debug logs are checked.
- **Study notes**: Start here when diagnosing “element not found” issues.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/pango/gsttextoverlay.c`

- **Purpose**: Concrete text overlay element that accepts optional text stream input.
- **Important symbols/config**: Declares always-present `text_sink` pad with caps `text/x-raw, format={pango-markup, utf8}`; otherwise relies on base class behavior.
- **Dependencies**: `GstBaseTextOverlay`, plugin registration helper.
- **Integration role**: Minimal subclass adding text input pad template and metadata; registration name `textoverlay`.
- **Risks**: Most behavior is inherited, so regressions usually originate in base class, not this thin wrapper.
- **Study notes**: Useful for confirming sink pad caps and docs; logic lives in `gstbasetextoverlay.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/pango/gsttextoverlay.h`

- **Purpose**: Type declaration for `GstTextOverlay`.
- **Important symbols/config**: Struct is only `GstBaseTextOverlay parent`; no extra fields/vfuncs.
- **Dependencies**: Base overlay header.
- **Integration role**: ABI/type macros for plugin consumers.
- **Risks**: None beyond inherited base complexity.
- **Study notes**: Confirms this subtype is behavior-light.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/pango/gsttextrender.c`

- **Purpose**: Standalone text-to-video renderer element (`text/x-raw` in, AYUV/ARGB video out) for later compositing.
- **Important symbols/config**: Properties for alignment/padding/font/line-alignment; sink caps `text/x-raw {pango-markup, utf8}`; src caps `video/x-raw {AYUV, ARGB}`; renegotiation/fixation logic; Cairo premultiplied-alpha unpremultiply conversion macros/functions.
- **Dependencies**: GStreamer element/pad/caps APIs, Pango/Cairo, video format helpers.
- **Integration role**: Produces text bitmap frames directly, unlike overlay elements that blend onto input video; complementary pipeline component.
- **Risks**: Rendering path reallocates and redraws per buffer; no explicit UTF-8 validation before `pango_layout_set_text`; format negotiation heuristics rely on peer caps ordering for ARGB-vs-AYUV preference.
- **Study notes**: Debug sequence: input text event/caps -> layout render -> renegotiate/fixate -> compose to output buffer; inspect `gst_text_render_check_argb()` for downstream format mismatches.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/pango/gsttextrender.h`

- **Purpose**: Public type and state struct for `GstTextRender`.
- **Important symbols/config**: Enum types for alignments; render state fields (`text_image`, `image_width/height`, `use_ARGB`, `segment_event`, `have_pango_markup`).
- **Dependencies**: GStreamer core and Pango headers.
- **Integration role**: Declares mutable runtime state shared by chain/event/property handlers in `.c`.
- **Risks**: Exposed struct internals increase coupling and make refactors harder.
- **Study notes**: Map each field to lifecycle points (init, chain, finalize) when auditing leaks or race potential.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/pango/gsttimeoverlay.c`

- **Purpose**: `GstBaseTextOverlay` subclass that overlays timestamps/counters/timecode/date-derived text from video timing/meta.
- **Important symbols/config**: `time-mode` enum with modes (`buffer-time`, `stream-time`, `running-time`, `time-code`, `elapsed-running-time`, `reference-timestamp`, `buffer-count`, `buffer-offset`); `show-times-as-dates`, `datetime-epoch`, `datetime-format`, `reference-timestamp-caps`; custom video event hook resets elapsed baseline on `FLUSH_STOP`.
- **Dependencies**: GStreamer video timecode meta, reference timestamp meta, segment conversions, GLib `GDateTime`.
- **Integration role**: Dynamic per-frame text provider via overridden `get_text`; registered as `timeoverlay`.
- **Risks**: Some fields updated without explicit locking (`buffer_count`, `show_times_as_dates`); reference timestamp mode shows `0` when meta/caps absent (could confuse users); buffer-offset depends on valid FPS.
- **Study notes**: For correctness issues, inspect timeline mode conversion branches and flush/state reset paths.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/pango/gsttimeoverlay.h`

- **Purpose**: Type/enum declaration for time overlay subtype.
- **Important symbols/config**: `GstTimeOverlayTimeLine` enum and private-ish fields for date formatting, reference caps, buffer counting, and original video event function pointer.
- **Dependencies**: Base overlay header.
- **Integration role**: Holds mode-specific state consumed by `gsttimeoverlay.c`.
- **Risks**: Direct field access pattern (non-private struct) can allow unsafe external mutation.
- **Study notes**: `orig_video_event` is key to safe event interception chaining.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/pango/meson.build`

- **Purpose**: Build definition for `gstpango` plugin library and docs source aggregation.
- **Important symbols/config**: Source/header lists; `plugin_sources` registration for docs tooling; dependency `pangocairo >= 1.22.0` with fallback and `cairo=enabled`; library target `gstpango` linked with `video_dep`, `gst_dep`, `gst_base_dep`, `libm`.
- **Dependencies**: Meson options (`get_option('pango')`), plugin install dir variables from parent build.
- **Integration role**: Conditionally builds/installs plugin only when pangocairo dependency is found/enabled.
- **Risks**: Feature silently unavailable if dependency resolution fails; behavior differs across environments with/without fallback provider.
- **Study notes**: First file to check when elements are missing at runtime due to build configuration.

