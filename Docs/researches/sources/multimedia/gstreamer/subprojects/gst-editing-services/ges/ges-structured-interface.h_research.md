# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-structured-interface.h

Source group: `group-023980-655951230e99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-project.c`
- **Purpose:** Core `GESProject` implementation (`GESAsset` subclass) that loads/saves timelines, tracks project assets, handles formatter lifecycle, and recovers from missing/moved asset URIs.
- **Important symbols/config:** `_GESProjectPrivate` hash tables (`assets`, `loading_assets`, `loaded_with_error`), mutex macros `GES_PROJECT_LOCK/UNLOCK`, signals (`loading`, `loaded`, `error-loading`, `error-loading-asset`, `missing-uri`, asset add/remove/loading), `PROP_URI`, global relocation state `new_paths`/`tried_uris`.
- **Dependencies:** GES asset/extractable APIs, `GESFormatter`, GStreamer URI/caps/error APIs, GLib containers/locking, internal helpers like `_find_formatter_asset_for_id`, `timeline_fill_gaps`.
- **Integration role:** Central bridge between serialized project URI and runtime `GESTimeline`; orchestrates async/sync asset creation and error signaling used by higher-level timeline construction and structured import flows.
- **Risks:** Mixed global/static relocation state (not per-project), lock-sensitive control flow around formatter load/save, URI immutability semantics (first valid URI sticks), async callback ordering (`loaded` via idle in empty project path).
- **Study notes:** Follow `_load_project`, `ges_project_create_asset_sync`, and `ges_project_try_updating_id` for recovery behavior; signal order is key to understanding app-side error handling.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-project.h`
- **Purpose:** Public API/contracts for `GESProject`.
- **Important symbols/config:** Class signal vfunc slots (`asset_added`, `missing_uri`, `loaded`, `loading_error`, etc.), asset CRUD APIs, load/save, encoding-profile APIs, formatter registration, relocation helper.
- **Dependencies:** `ges-asset.h`, `ges-types.h`, `gio`, `gst/pbutils/encoding-profile.h`.
- **Integration role:** Defines extension points subclasses/apps hook into for project asset management and recovery.
- **Risks:** Deprecated `ges_project_list_encoding_profiles` is non-MT-safe; newer `_full` variant should be preferred.
- **Study notes:** Map each declared method to implementation in `ges-project.c` to understand thread-safety guarantees.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-screenshot.c`
- **Purpose:** Thin helper to fetch converted last frame sample from playsink.
- **Important symbols/config:** `ges_play_sink_convert_frame` emits `convert-sample` action signal.
- **Dependencies:** GStreamer core/video; relies on playsink signal behavior.
- **Integration role:** Legacy convenience utility for screenshot extraction.
- **Risks:** Deprecated since 1.18; behavior depends entirely on downstream `playsink` implementation.
- **Study notes:** Replacement is direct `"convert-sample"` signal usage.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-screenshot.h`
- **Purpose:** Header exposing deprecated screenshot helper API.
- **Important symbols/config:** `GES_DEPRECATED` annotation on `ges_play_sink_convert_frame`.
- **Dependencies:** `gst/gst.h`, `ges-prelude.h`.
- **Integration role:** Backward-compat API surface.
- **Risks:** New code should avoid this entrypoint.
- **Study notes:** Minimal wrapper header.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-smart-adder.c`
- **Purpose:** `GstBin` wrapper around `audiomixer` with per-input conversion/resampling bins and request pads.
- **Important symbols/config:** Request pad handlers `_request_new_pad/_release_pad`, `PadInfos`, default raw audio caps (`S32LE/S32BE`), `restriction_caps_cb` updates `capsfilter` from track restrictions.
- **Dependencies:** `audiomixer`, `audioconvert`, `audioresample`, `capsfilter`; GES track notifications.
- **Integration role:** Audio mixing backend for track pipelines where each input is normalized before mixing.
- **Risks:** Dynamic pad and bin cleanup correctness is critical; linking failures mostly log/error then unwind; lock scope around `pads_infos` must stay consistent.
- **Study notes:** Track how ghost pads map to `PadInfos` and how `g_hash_table_new_full(... destroy_pad)` drives teardown.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-smart-adder.h`
- **Purpose:** Type and struct definition for `GESSmartAdder`.
- **Important symbols/config:** Public fields include `pads_infos`, `adder`, `capsfilter`, `track`, mutex.
- **Dependencies:** `ges-track.h`, GStreamer/GLib object system.
- **Integration role:** Exposes constructor `ges_smart_adder_new`.
- **Risks:** Struct has many internal fields visible in header; ABI padding helps but direct field access outside module would be fragile.
- **Study notes:** API is small; behavior lives in `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-smart-video-mixer.c`
- **Purpose:** Smart video mixer bin built around compositor, with custom ghost sink pad type carrying per-pad alpha/segment and frame-composition-meta-driven property sync.
- **Important symbols/config:** `GESSmartMixerPad` (`alpha`, cached pspecs), `PadInfos` refcounting, sample-selected callback applying `GESFrameCompositionMeta` (`alpha`, zorder, xpos/ypos, width/height, operator), transition alpha multiplication, identity hack (`drop-allocation=true`) for known issue.
- **Dependencies:** compositor factory (`ges_get_compositor_factory`), `gst_aggregator_peek_next_sample`, frame composition meta, GstBase/GstAggregator APIs.
- **Integration role:** Core video composition node that interprets composition metadata at aggregation time.
- **Risks:** Pad-info lifetime/refcount bookkeeping is subtle; runtime property typing branches (`int/float/double`) depend on compositor pad property types; compatibility workaround may affect allocation/perf.
- **Study notes:** Follow `_request_new_pad`, `ges_smart_mixer_samples_selected_cb`, and `set_pad_properties_from_composition_meta`.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-smart-video-mixer.h`
- **Purpose:** Internal type/API declarations for `GESSmartMixer`.
- **Important symbols/config:** Internal visibility (`G_GNUC_INTERNAL`), fields for `mixer` vs `real_mixer`, `is_transition`, ABI union with `has_operator`.
- **Dependencies:** `ges-track.h`, GStreamer base types.
- **Integration role:** Internal plumbing for mixer usage by track/composition code.
- **Risks:** Not public API; consumers must stay in-tree.
- **Study notes:** Distinguish `mixer` (possibly wrapping bin) from `real_mixer` (actual compositor pad properties/signals).

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-source-clip-asset.c`
- **Purpose:** Base `GESSourceClipAsset` class implementation.
- **Important symbols/config:** Default `get_natural_framerate` returns `DEFAULT_FRAMERATE_N/D`.
- **Dependencies:** `GESClipAsset` virtual method override.
- **Integration role:** Shared asset behavior for source-clip-derived clip asset types.
- **Risks:** Minimal; default framerate may be too generic if subclasses forget to override.
- **Study notes:** Intentionally skeletal base class.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-source-clip-asset.h`
- **Purpose:** Declares derivable `GESSourceClipAsset`.
- **Important symbols/config:** `G_DECLARE_DERIVABLE_TYPE`, note about missing padding until 2.0.
- **Dependencies:** `ges-clip-asset.h`.
- **Integration role:** Base type for extractable source clips.
- **Risks:** Explicit ABI note indicates constrained class extension pre-2.0.
- **Study notes:** Useful for understanding asset hierarchy above source clips.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-source-clip.c`
- **Purpose:** Base clip type for source-based clips; hooks extractable behavior and enables effects.
- **Important symbols/config:** `extractable_check_id` rejects plain `GES_TYPE_SOURCE_CLIP` IDs except redirected cases; `extractable_get_real_extractable_type` maps `"time-overlay"` structure IDs to `GES_TYPE_TEST_CLIP`; class enables `GES_CLIP_CLASS_CAN_ADD_EFFECTS`.
- **Dependencies:** `GESExtractable` interface, `gst_structure_new_from_string`, clip/source internals.
- **Integration role:** Shared behavior for URI/test/overlay-like source clips and special ID routing.
- **Risks:** ID parsing/rewriting semantics are non-obvious and can surprise callers expecting strict type identity.
- **Study notes:** Key file for understanding why `"time-overlay"` yields a test-clip path.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-source-clip.h`
- **Purpose:** Public declaration of `GESSourceClip`.
- **Important symbols/config:** Type macros, private pointer, padding.
- **Dependencies:** `ges-clip.h`, type/enums headers.
- **Integration role:** Base-class API anchor for source clip subclasses.
- **Risks:** No additional API, mostly structural.
- **Study notes:** Pair with `.c` for extractable logic.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-source.c`
- **Purpose:** `GESTrackElement` subclass for single-media sources, with helper to build topbin and manage source pad exposure/conversion.
- **Important symbols/config:** `GESSourcePrivate` (`topbin`, converters, ghostpad, probe list), `ges_source_create_topbin`, pad-added/no-more-pads callbacks with blocking probes, smart-rendering toggle (`ges_source_set_rendering_smartly`), NLE object creation registers `reverse` child prop.
- **Dependencies:** GStreamer bin/pad/link/probe APIs, GES track/timeline-element helpers.
- **Integration role:** Base implementation many concrete sources rely on to connect decode/source elements into track pipelines.
- **Risks:** Probe lifecycle and async pad handling are easy leak/deadlock candidates; `g_error` hard-fails on element link failure in `link_elements`.
- **Study notes:** Understand converter bypass logic when smart rendering and non-mixing tracks are active.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-source.h`
- **Purpose:** Public `GESSource` class declaration.
- **Important symbols/config:** Vfuncs `select_pad` and `create_source`, plus inherited track element behavior.
- **Dependencies:** `ges-track-element.h`.
- **Integration role:** Defines subclass hooks for pad selection and underlying source element creation.
- **Risks:** Subclass implementations must honor expected pad/link semantics from `ges-source.c`.
- **Study notes:** `select_pad` (since 1.20) is important for multi-pad source elements.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-structure-parser.c`
- **Purpose:** Parses a textual shorthand into a list of `GstStructure` actions, collecting parse failures.
- **Important symbols/config:** Incremental parse state (`current_string`, `add_comma`), symbol handlers (`clip`, `test-clip`, `effect`, `transition`, `title`, `track`, `keyframes`), setter parser (`set-property,...`), `ges_structure_parser_get_error`.
- **Dependencies:** GObject lifecycle, GstStructure creation/parsing APIs.
- **Integration role:** Front-end parser feeding structured interface action execution.
- **Risks:** Grammar is permissive/string-based; parse errors are deferred and aggregated; malformed symbol/setter input can silently build wrong intermediate strings until finalize.
- **Study notes:** `_finish_structure` is the commit point from text fragments to typed structures.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-structure-parser.h`
- **Purpose:** Internal parser type/API declaration.
- **Important symbols/config:** Struct fields expose parser state and output lists.
- **Dependencies:** GLib/GStreamer headers.
- **Integration role:** Used by structured command ingestion pipeline.
- **Risks:** Internal API; external callers depending on struct layout would be brittle.
- **Study notes:** Function set mirrors parser token categories.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-structured-interface.c`
- **Purpose:** Executes timeline-edit actions described as `GstStructure` records (add clip/track, add child, set child property, set control source, add/remove keyframes, optional project save).
- **Important symbols/config:** Validation/report macros (`REPORT_UNLESS`, `GET_AND_CHECK`, `TRY_GET*`), unknown-field checker, timeline qdata for implicit targeting (`LAST_CONTAINER_QDATA`, `LAST_CHILD_QDATA`), helpers `_ges_get_asset_from_timeline`, `_ges_get_layer_by_priority`, `_ges_save_timeline_if_needed`.
- **Dependencies:** Broad GES timeline/clip/layer/asset/control-binding APIs, Gst value deserialize/transform, control source APIs.
- **Integration role:** Main interpreter for structured editing language (likely used by CLI/script import paths).
- **Risks:** Heavy runtime type conversion; implicit “last container/child” state can produce context-sensitive behavior; many failure branches rely on precise structure fields and error propagation.
- **Study notes:** Start with `_ges_add_clip_from_struct` and `_ges_set_child_property_from_struct`; they show most of the field validation and coercion patterns.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-structured-interface.h`
- **Purpose:** Internal declarations for structure-to-action handlers.
- **Important symbols/config:** `ActionFromStructureFunc` typedef and exported internal helpers.
- **Dependencies:** `ges/ges.h`.
- **Integration role:** Dispatch table interface for structured command processors.
- **Risks:** Internal-only; API stability not guaranteed.
- **Study notes:** Good index of supported action primitives.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-test-clip.c`
- **Purpose:** Implements `GESTestClip` and nested `GESTestClipAsset`; provides synthetic audio/video test content with configurable pattern/freq/volume/mute and asset-ID-based natural format metadata.
- **Important symbols/config:** Asset ID validator `ges_test_source_asset_check_id` supports structure fields (`width`, `height`, `framerate`, `max-duration`, `disable-timecodestamper`); asset constructed parses natural size/framerate/max-duration; clip properties (`vpattern`, `freq`, `volume`, `mute`); track element factory creates `GESVideoTestSource`/`GESAudioTestSource`.
- **Dependencies:** Source clip hierarchy, test source elements, structure/time parsing helpers.
- **Integration role:** Built-in synthetic clip for testing/titles/time-overlay-like workflows; also reused by `GESSourceClip` ID remapping for `"time-overlay"`.
- **Risks:** ID format strictness; duration defaults to 0 in init until set by timeline ops; setter propagation assumes child track elements already exist when iterating.
- **Study notes:** Distinguish asset-level metadata (natural framerate/size/max-duration) from clip-level runtime controls (pattern/mute/etc.).

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-test-clip.h`
- **Purpose:** Public API for `GESTestClip`.
- **Important symbols/config:** Property setter/getter function declarations, constructors `ges_test_clip_new` and `_new_for_nick`.
- **Dependencies:** `ges-source-clip.h`, track/enums/types headers.
- **Integration role:** App-facing control surface for synthetic media clips.
- **Risks:** Nick-based constructor depends on enum nick validity.
- **Study notes:** API reflects property model directly.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-text-overlay-clip.c`
- **Purpose:** `GESOverlayClip` subclass that stores text-overlay parameters and creates video track `GESTextOverlay` elements with mirrored properties.
- **Important symbols/config:** Private state (`text`, `font_desc`, alignments, color, xpos/ypos), GObject properties, setters that lock timeline element and propagate to video children, `create_track_element` for video only.
- **Dependencies:** `GESOverlayClip`, `GESTextOverlay`, track element APIs, timeline lock helpers.
- **Integration role:** Clip-level UX abstraction for text overlays in timeline/layer editing.
- **Risks:** Memory lifecycle for strings handled in `dispose`; no non-video path (audio track returns `NULL`); repeated propagation loops depend on child list consistency.
- **Study notes:** Compare setters/getters to `ges-text-overlay.c` for clip-vs-track-element separation.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-text-overlay-clip.h`
- **Purpose:** Public API/type definition for `GESTextOverlayClip`.
- **Important symbols/config:** Full setter/getter surface and constructor.
- **Dependencies:** `ges-overlay-clip.h`, track/types.
- **Integration role:** Entry point for applications adding clip-level text overlays.
- **Risks:** Getter return types include `const` scalar signatures (style oddity but harmless).
- **Study notes:** Mirrors clip private fields one-to-one.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-text-overlay.c`
- **Purpose:** Track element (`GESOperation`) that wraps a `textoverlay` processing bin and exposes text styling/position controls.
- **Important symbols/config:** `ges_text_overlay_create_element` builds `videoconvert ! textoverlay ! videoconvert` with ghost pads (`video_sink`, `src`); registers child props (`xpos`, `ypos`, etc.); private cached `text_el` for live updates.
- **Dependencies:** GES operation/track element framework, GStreamer element factory (`textoverlay`, `videoconvert`).
- **Integration role:** Low-level render operator used by `GESTextOverlayClip`.
- **Risks:** Dependent on plugin availability and property names on `textoverlay`; manual unrefs in dispose must remain aligned with element ownership.
- **Study notes:** This is the rendering primitive; clip file is orchestration layer.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-text-overlay.h`
- **Purpose:** Public API/type declaration for `GESTextOverlay` track element.
- **Important symbols/config:** Setters/getters for text/font/alignment/color/position; deprecated `ges_text_overlay_new`.
- **Dependencies:** `ges-operation.h`, title/enum types.
- **Integration role:** Direct track-element control (mostly internal/advanced usage).
- **Risks:** Constructor deprecated for apps; clip abstraction preferred.
- **Study notes:** API parity with clip helps property forwarding.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-time-overlay-clip.c`
- **Purpose:** Convenience constructor for a source clip configured as time overlay.
- **Important symbols/config:** `ges_source_clip_new_time_overlay` requests `GES_TYPE_SOURCE_CLIP` asset with ID `"time-overlay"`.
- **Dependencies:** `ges_asset_request`/`ges_asset_extract`; relies on source-clip extractable ID remapping logic.
- **Integration role:** Simple API shim exposing a specialized preset without new concrete class.
- **Risks:** Behavior hinges on `ges-source-clip.c` ID parsing; if mapping changes, this constructor semantics change.
- **Study notes:** Tiny file but important as public shorthand.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-time-overlay-clip.h`
- **Purpose:** Declaration for `ges_source_clip_new_time_overlay`.
- **Important symbols/config:** Single exported constructor.
- **Dependencies:** `ges-source-clip.h`.
- **Integration role:** Public API entrypoint for time-overlay preset clip creation.
- **Risks:** None beyond underlying ID-routing behavior.
- **Study notes:** Pairs directly with `ges-time-overlay-clip.c`.

