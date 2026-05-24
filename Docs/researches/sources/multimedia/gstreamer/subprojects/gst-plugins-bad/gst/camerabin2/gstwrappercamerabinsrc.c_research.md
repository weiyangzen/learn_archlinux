# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/camerabin2/gstwrappercamerabinsrc.c

Source group: `group-024439-afb367562bef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/camerabin2/PORTING`
- **Purpose:** API migration notes from `camerabin` to `camerabin2`.
- **Important symbols/config:** `location` replaces `filename`; `%d` placeholder enables auto-increment file naming; signals renamed to `start-capture`/`stop-capture`; `stop-capture` is async and requires checking `idle`.
- **Dependencies:** Assumes GStreamer bus-message handling and encoding profile usage (`GstEncodingProfile`).
- **Integration role:** Acts as porting contract for application code and event flow changes (signal-to-bus transitions like `image-done`).
- **Risks:** Legacy apps may break on renamed properties/signals and sync assumptions; switching from explicit encoder elements to profiles changes customization points.
- **Study notes:** Treat this as behavioral spec, especially for capture lifecycle and preview-only flows (`location=NULL` + `post-previews`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/camerabin2/camerabin2-src.txt`
- **Purpose:** Draft requirements for camera source elements compatible with `camerabin2`.
- **Important symbols/config:** Mandatory static pads `vfsrc`, `imgsrc`, `vidsrc`; `mode` property; `start-capture`/`stop-capture` signals; `post-previews` and `preview-caps`; `preview-image` bus message with `buffer`.
- **Dependencies:** Recommends inheriting `basecamerasrc`; relies on standard downstream caps negotiation via per-pad peer caps.
- **Integration role:** Defines the source-side ABI/behavior consumed by `gstcamerabin2`.
- **Risks:** Explicit TODOs on video segment/timestamp semantics and A/V sync indicate underspecified behavior.
- **Study notes:** Use this as a checklist when validating custom camera sources and preview message correctness.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/camerabin2/camerabingeneral.c`
- **Purpose:** Shared helper utilities for assembling/managing camerabin sub-pipelines.
- **Important symbols/config:** `gst_camerabin_add_element[_full|try]`, `gst_camerabin_create_and_add_element`, `gst_camerabin_setup_default_element`, `gst_camerabin_remove_elements_from_bin`.
- **Dependencies:** Core GStreamer bin/pad linking APIs; plugin factory availability.
- **Integration role:** Reused by wrapper/viewfinder components to do consistent add/link/fallback/error handling.
- **Risks:** `gst_camerabin_try_add_element` finds “any unlinked src pad” if no pad name is given, which can be fragile in larger bins; cleanup paths rely on refcount discipline.
- **Study notes:** Useful for understanding how this module prefers “try auto element, then configured default, then fail with missing-plugin error.”

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/camerabin2/camerabingeneral.h`
- **Purpose:** Public helper function declarations for camerabin internal modules.
- **Important symbols/config:** Declares element add/link/create/fallback/remove APIs used across the subproject.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Internal shared contract across `gstviewfinderbin` and `gstwrappercamerabinsrc`.
- **Risks:** API shape encourages implicit linking by “unlinked src pad” unless explicit pad names are supplied.
- **Study notes:** Header is minimal; behavior details live entirely in `camerabingeneral.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/camerabin2/gstcamerabin2.c`
- **Purpose:** Main `camerabin` element implementation (high-level capture pipeline orchestration).
- **Important symbols/config:**  
  - Properties: `mode`, `location`, `camera-source`, `audio-source`, `post-previews`, `preview-caps`, `image/video-profile`, `image/video/viewfinder/audio-filter`, `zoom`, `max-zoom`, `flags`, `idle`.  
  - Signals: action `start-capture`, `stop-capture`.  
  - Processing counter macros drive `idle` state.  
  - Message handling for `image-done`, `video-done`, `preview-image`, warning/EOS capture completion paths.
- **Dependencies:** `gstbasecamerasrc`, `encodebin`, `filesink`, `multifilesink`, `capsfilter`, `volume`, `viewfinderbin`, `wrappercamerabinsrc`, pbutils encoding profiles, tagsetter interface.
- **Integration role:** Central coordinator wiring source/viewfinder/image/video/audio branches; translates app properties/signals into branch state changes, caps/profile setup, and bus messages.
- **Risks:** High concurrency complexity (multiple mutexes, condition variable, async EOS reset thread); dynamic relinking/filter replacement under state constraints; partial cleanup on create failure marked `FIXME`.
- **Study notes:** Focus on `gst_camera_bin_create_elements`, `gst_camera_bin_handle_message`, probe handlers, and state-transition hooks for understanding lifecycle correctness.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/camerabin2/gstcamerabin2.h`
- **Purpose:** Type definitions and instance/class layout for `GstCameraBin2`.
- **Important symbols/config:** `GstCamFlags`, `GstCameraBinVideoState`, full struct fields for elements, lists, mutexes, capture state, profiles, zoom, flags.
- **Dependencies:** `gst/gst.h`, `gst/pbutils/encoding-profile.h`.
- **Integration role:** Declares data model used by `gstcamerabin2.c`; includes plugin registration declaration.
- **Risks:** Large mutable struct with many ownership-sensitive pointers increases maintenance/error surface.
- **Study notes:** Good map for which branches and synchronization primitives exist before reading implementation details.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/camerabin2/gstdigitalzoom.c`
- **Purpose:** `digitalzoom` bin implementing software zoom via crop+scale while preserving output resolution.
- **Important symbols/config:** Internal chain `videocrop ! videoscale ! capsfilter`; `zoom` property; custom query/event handling to proxy caps behavior and update crop from CAPS events.
- **Dependencies:** GStreamer bin/ghost-pad mechanics; `videocrop`, `videoscale`, `capsfilter` plugins.
- **Integration role:** Used by wrapper camera source as fallback zoom when hardware source lacks native `zoom`.
- **Risks:** Crop math assumes width/height fields present; failures to create/link internal elements fail state transition; subtle caps/event rollback logic on failed CAPS handling.
- **Study notes:** Key design point is bypassing internal transform elements for caps queries so element appears dimension-preserving.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/camerabin2/gstdigitalzoom.h`
- **Purpose:** Type and struct definition for `GstDigitalZoom`.
- **Important symbols/config:** Holds ghost pads, internal elements, `elements_created`, `capsfilter_sinkpad`, `zoom`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Header backing `digitalzoom` element creation/registration and wrapper-source composition.
- **Risks:** State fields are simple but rely on correct lazy-creation lifecycle.
- **Study notes:** Confirms element is a `GstBin`, not a transform base class.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/camerabin2/gstplugin.c`
- **Purpose:** Plugin entry point registering camerabin-related elements.
- **Important symbols/config:** Registers `viewfinderbin`, `wrappercamerabinsrc`, `camerabin`; `GST_PLUGIN_DEFINE` metadata.
- **Dependencies:** Corresponding element modules and GStreamer plugin infrastructure.
- **Integration role:** Makes the subcomponents discoverable as one plugin (`camerabin`).
- **Risks:** `ret |= ...` accumulation can mask partial registration semantics (non-boolean strictness), though common in older code.
- **Study notes:** Fast check location for what element names should be available at runtime.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/camerabin2/gstviewfinderbin.c`
- **Purpose:** `viewfinderbin` sink-side bin for displaying viewfinder stream with optional conversion/scaling.
- **Important symbols/config:** Properties `video-sink`, `disable-converters`; optional internal `videoconvert` + `videoscale`; sink ghost pad retargeting.
- **Dependencies:** `autovideosink` default; `videoconvert`, `videoscale`; shared helper `camerabingeneral`.
- **Integration role:** Used by `gstcamerabin2` as the viewfinder branch terminus; can host app-provided sink.
- **Risks:** Dynamic converter removal/addition and sink replacement can fail linking/ghost-target updates; property intended for NULL-state changes.
- **Study notes:** Understand element-creation conditions (`disable_converters`) and when ghost pad target points directly to sink vs converter chain.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/camerabin2/gstviewfinderbin.h`
- **Purpose:** Type/struct declaration for `GstViewfinderBin`.
- **Important symbols/config:** Tracks ghost pad, active sink vs user sink, `elements_created`, `disable_converters`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Defines minimal state for the viewfinder helper element.
- **Risks:** Ownership and replacement of `video_sink`/`user_video_sink` must stay consistent with runtime relinking.
- **Study notes:** Small header; behavior is mostly in `gstviewfinderbin.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/camerabin2/gstwrappercamerabinsrc.c`
- **Purpose:** Adapts single-pad video sources into camerabin2’s 3-pad camera-source model (`vfsrc/imgsrc/vidsrc`).
- **Important symbols/config:**  
  - Properties: `video-source`, `video-source-filter` (NULL-state set).  
  - Overrides `GstBaseCameraSrcClass`: `construct_pipeline`, `set_zoom`, `set_mode`, `start_capture`, `stop_capture`.  
  - Uses probes for image/video capture control, reconfigure handling, and preview posting.  
  - Internal flow includes `videocrop`, `videoconvert`, optional app filter, `capsfilter`, `digitalzoom`, `tee`.
- **Dependencies:** `gstbasecamerasrc`, `gstphotography` interface, `gstdigitalzoom`, helper utilities, core video elements.
- **Integration role:** Default `camera-source` implementation used by `gstcamerabin2` when no custom 3-pad source is provided.
- **Risks:** Heavy probe-driven control flow and direct status fields (`video_rec_status`, counters) are timing-sensitive; dynamic caps resets/renegotiation can be brittle across source implementations.
- **Study notes:** Core reading targets are `construct_pipeline`, `start_image_capture`, `start_video_capture`, and renegotiation/caps adaptation paths.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/camerabin2/gstwrappercamerabinsrc.h`
- **Purpose:** Type/struct and status enum for wrapper camera source.
- **Important symbols/config:** `GstVideoRecordingStatus`; pads (`vfsrc/imgsrc/vidsrc`), source/filter/crop/digitalzoom elements, tee pads, probe IDs, renegotiation flags, capture caps.
- **Dependencies:** `gstbasecamerasrc`, camerabin preview/base headers.
- **Integration role:** Data backbone for wrapper source implementation and capture-state bookkeeping.
- **Risks:** Many mutable fields tied to probes and state transitions require strict reset/teardown discipline.
- **Study notes:** Use as a field map when tracing lifecycle and ownership in the `.c` file.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/camerabin2/meson.build`
- **Purpose:** Build definition for the camerabin plugin library.
- **Important symbols/config:** `camerabin_sources`, `camerabin_headers`, `plugin_sources['camerabin']` for docs, option gate `get_option('camerabin2').disabled()`, library target `gstcamerabin`, compile flag `-DGST_USE_UNSTABLE_API`.
- **Dependencies:** Links against `gstbasecamerabin` plus deps `gstphotography`, `gsttag`, `gstapp`, `gstpbutils`, `gstbase`.
- **Integration role:** Integrates camerabin2 components into gst-plugins-bad build and plugin install set.
- **Risks:** Feature entirely skipped when Meson option disabled; unstable API define signals higher upgrade churn risk.
- **Study notes:** This is the authoritative list of compilation units for this subsystem.

