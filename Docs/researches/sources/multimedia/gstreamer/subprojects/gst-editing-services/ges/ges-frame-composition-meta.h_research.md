# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-frame-composition-meta.h

Source group: `group-023978-ee85045c7fa0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-discoverer-manager.c`
- **Purpose:** Implements `GESDiscovererManager`, a singleton `GObject` that multiplexes async `GstDiscoverer` usage per thread, forwards discoverer signals, and auto-cleans idle discoverers.
- **Important symbols/config:** `PROP_TIMEOUT` (default `60 * GST_SECOND`), `PROP_USE_CACHE` (default `FALSE`), signals `load-serialized-info`, `source-setup`, `discovered`; per-thread map `discoverers` keyed by `GThread*`; `GESDiscovererData` reference-counted via `g_atomic_rc_box`.
- **Dependencies/integration:** Uses GLib threading/locking (`GRecMutex`, `GWeakRef`, global singleton lock), `GstDiscoverer` async API, and internal `ges_timeout_add()` for deferred cleanup.
- **Risks:** Potential mismatch in URI accounting (`n_uri++` regardless of `gst_discoverer_discover_uri_async` return), cleanup relies on current/default main context lookup, and singleton lifecycle (`self`) coupled to explicit `ges_discoverer_manager_cleanup()`.
- **Study notes:** Focus on lock boundaries around hash-table steal/insert and the signal proxy callbacks, which define cross-thread behavior and discoverer lifetime.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-discoverer-manager.h`
- **Purpose:** Public type/API surface for `GESDiscovererManager`.
- **Important symbols/config:** `GES_DECLARE_TYPE(DiscovererManager, ...)`; timeout and cache getters/setters; `ges_discoverer_manager_get_default()`.
- **Dependencies/integration:** Depends on `ges-types`, `gst/pbutils` discoverer types, and GLib object system.
- **Risks:** Header exposes only basic knobs; lifecycle/cleanup and start-discovery remain internal, so callers must rely on higher-level APIs.
- **Study notes:** Treat this as the stable control plane (timeout/cache), not the operational API.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-effect-asset.c`
- **Purpose:** `GESEffectAsset` implementation plus utility constructors/parsers for effect bin descriptions and track-type inference.
- **Important symbols/config:** `_fill_track_type`, `ges_effect_from_description`, `ges_effect_asset_id_get_type_and_bindesc`; converter insertion (`videoconvert`, `audioconvert ! audioresample ! audioconvert`) and optional capsfilter for video.
- **Dependencies/integration:** Integrates `GESAsset` extraction path with GStreamer parse-launch APIs, pad inspection/template request pads, and `GESError` domain for invalid bin descriptions.
- **Risks:** Complex pad discovery/ghosting can fail on unusual bins (multiple src pads, ambiguous request pads); defaulting unknown effect type to video may mask misconfiguration.
- **Study notes:** This file is the core “effect bin normalization” logic used by both `GESEffect` and `GESEffectClip`.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-effect-asset.h`
- **Purpose:** Type declarations for `GESEffectAsset`.
- **Important symbols/config:** `GES_TYPE_EFFECT_ASSET`, class/instance structs with `_ges_reserved` ABI padding.
- **Dependencies/integration:** Subclasses `GESTrackElementAsset`.
- **Risks:** No public methods here; behavior is largely internal/virtualized through asset infrastructure.
- **Study notes:** Use in tandem with `ges-effect-asset.c` helpers declared internally in `ges-internal.h`.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-effect-clip.c`
- **Purpose:** Implements `GESEffectClip`, a clip-level container for optional audio/video effect descriptions.
- **Important symbols/config:** Construct-only properties `video-bin-description` and `audio-bin-description`; extractable ID format using `"audio ... || video ..."`; `_create_track_element` creates `GESEffect` per track.
- **Dependencies/integration:** Uses `GESExtractable` interface hooks (`check_id`, `get_parameters_from_id`, `get_id`) and delegates parsing/type detection to `ges_effect_asset_id_get_type_and_bindesc`.
- **Risks:** Parameter assignment appears index-sensitive (`params[i].name` vs `params[*n_params-1]`) and can be fragile when only one side (audio/video) is present; IDs with >2 segments only log error.
- **Study notes:** Key bridge between serialized clip ID and per-track effect instantiation.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-effect-clip.h`
- **Purpose:** Public declaration of `GESEffectClip` and constructor.
- **Important symbols/config:** `ges_effect_clip_new(video_bin_description, audio_bin_description)`.
- **Dependencies/integration:** Subclasses `GESBaseEffectClip`.
- **Risks:** API allows nullable descriptions; runtime behavior depends on track type requests.
- **Study notes:** Constructor internally routes through asset request/extract path, not direct object wiring.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-effect.c`
- **Purpose:** Implements `GESEffect` track element from parse-launch descriptions, including automatic rate-property handling for time translation.
- **Important symbols/config:** `bin-description` property; `ges_effect_create_element`; rate mapping helpers `_rate_source_to_sink` / `_rate_sink_to_source`; class registry `ges_effect_class_register_rate_property`.
- **Dependencies/integration:** Uses `ges_effect_from_description` from effect-asset logic, child-property export via `ges_track_element_add_children_props`, and `GESBaseEffect` time-property APIs.
- **Risks:** Rate factor multiplies all registered props and errors on zero; dynamic property registration depends on plugin availability and property type (float/double only).
- **Study notes:** Central runtime effect builder; differentiates special factories (`gesaudiomixer`, `gescompositor`) from generic parsed bins.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-effect.h`
- **Purpose:** Public type/API for `GESEffect`.
- **Important symbols/config:** `ges_effect_new()`, `ges_effect_class_register_rate_property()`, class field `rate_properties`.
- **Dependencies/integration:** Extends `GESBaseEffect`.
- **Risks:** External registration of rate properties impacts global class behavior.
- **Study notes:** Publicly exposes only creation and rate-property registration, with most behavior in implementation.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-enums.c`
- **Purpose:** Registers GType enums/flags and helper naming for core GES concepts.
- **Important symbols/config:** `ges_track_type_get_type`, `ges_pipeline_flags_get_type`, `ges_edit_mode_get_type`, `ges_edge_get_type`, transition enum registry, text align enums, test pattern enum, metadata/marker flags.
- **Dependencies/integration:** Used across property systems, serialization, and metadata registration (`_init_standard_transition_assets` seeds transition assets with descriptions).
- **Risks:** Large static transition table is maintenance-heavy; nick/value mismatches would break ID-based lookups.
- **Study notes:** This is the canonical runtime type registration hub for many public enums.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-enums.h`
- **Purpose:** Public enum/flags definitions and associated `GType` API declarations.
- **Important symbols/config:** `GESTrackType`, `GESVideoStandardTransitionType`, `GESEditMode`, `GESEdge`, `GESPipelineFlags`, text align enums, marker/meta flags, helper name functions.
- **Dependencies/integration:** Shared ABI contract for user-facing properties and editing operations.
- **Risks:** Any enum value change is ABI/API sensitive; transition numeric values are externally meaningful.
- **Study notes:** Reference source for semantic meaning of edit modes and transition IDs.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-extractable.c`
- **Purpose:** Core implementation of `GESExtractable` interface defaults and helper APIs for asset/extractable coupling.
- **Important symbols/config:** `ges_asset_key` qdata key, default `check_id/get_id/get_real_extractable_type`, `ges_extractable_set_asset`, `ges_extractable_get_asset_full` (MT-safe duplicate).
- **Dependencies/integration:** Bridges `GESAsset` cache/extraction with object instances; used by many concrete types (`GESEffect`, `GESFormatter`, etc.).
- **Risks:** Deprecated `ges_extractable_get_asset` is non-MT-safe; `can_update_asset` gating can reject reassignment unless class explicitly supports it.
- **Study notes:** Essential to understand how IDs become constructor parameters and how assets stay associated with instances.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-extractable.h`
- **Purpose:** Public interface definition for extractable objects.
- **Important symbols/config:** `GESExtractableInterface` vfunc contract (`check_id`, `set_asset(_full)`, `get_parameters_from_id`, `get_id`, `get_real_extractable_type`, `register_metas`), `can_update_asset`.
- **Dependencies/integration:** Depends on `GESAsset` and GLib interface machinery.
- **Risks:** Interface methods influence cache key canonicalization and object mutability; misimplementation can create duplicate or incompatible assets.
- **Study notes:** Read this first when implementing new extractable classes.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-formatter.c`
- **Purpose:** Abstract formatter framework for timeline load/save, formatter discovery/selection, and metadata registration.
- **Important symbols/config:** vmethods `can_load_uri`, `load_from_uri`, `save_to_uri`; formatter ranking/extension metadata; asset initialization `_init_formatter_assets`.
- **Dependencies/integration:** Uses `GESExtractable`, `GESAsset` listing/request, `GFile` writeability checks, plugin loading (`python`) and class hierarchy traversal to auto-register formatter assets.
- **Risks:** URI extension heuristics can be lossy; save support currently constrained to `file://`; metadata strings intentionally leaked across re-init cycles.
- **Study notes:** Selection path combines rank and extension matching; fallback is “default highest rank formatter.”

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-formatter.h`
- **Purpose:** Public base class contract for formatters.
- **Important symbols/config:** class vmethods, `ges_formatter_class_register_metas`, can-load/can-save helpers, deprecated direct load/save and non-full ownership APIs.
- **Dependencies/integration:** Works with `GESTimeline` and project/load APIs.
- **Risks:** Deprecated APIs remain and may coexist with newer timeline APIs; implementers must supply core vmethods.
- **Study notes:** Key extension point for custom timeline formats.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-frame-composition-meta.c`
- **Purpose:** Registers and implements `GESFrameCompositionMeta`, a `GstMeta` carrying per-frame composition/layout info.
- **Important symbols/config:** `ges_frame_composition_meta_api_get_type`, internal `ges_frame_composition_meta_get_info`, init defaults (`alpha=0`, dimensions/pos=0, operator default from compositor helper), copy transform handler.
- **Dependencies/integration:** Hooks into GStreamer meta API; uses `gstframepositioner` utility to derive default compositor operator.
- **Risks:** Meta copy only on transform-copy path; defaults may be semantically “invisible/zeroed” unless caller sets fields.
- **Study notes:** Thin metadata carrier; real use is downstream in compositing elements.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-frame-composition-meta.h`
- **Purpose:** Public struct/API for frame composition metadata.
- **Important symbols/config:** `GESFrameCompositionMeta` fields (`alpha`, `posx/y`, `width/height`, `zorder`, `operator`), `ges_buffer_add_frame_composition_meta`.
- **Dependencies/integration:** Exposes ABI layout directly to users/plugins.
- **Risks:** C++ compatibility workaround (`operator` renamed internally as `_operator`) is ABI-sensitive.
- **Study notes:** Caller must populate fields explicitly after attachment.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-gerror.c`
- **Purpose:** Implements `ges_error_quark()` for GES error domain.
- **Important symbols/config:** Static quark from `"GES_ERROR"`.
- **Dependencies/integration:** Backing domain for `GESError` enum and `g_set_error` calls across GES.
- **Risks:** Minimal; thread-safe-enough static init pattern, though not using `g_once`.
- **Study notes:** Central glue for typed error reporting.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-gerror.h`
- **Purpose:** Declares GES error domain and `GESError` codes.
- **Important symbols/config:** `GES_ERROR` macro, `GESError` enum including `GES_ERROR_INVALID_EFFECT_BIN_DESCRIPTION`.
- **Dependencies/integration:** Used throughout parsers/edit operations for categorized `GError`.
- **Risks:** Expanding enum is ABI/API-visible for consumers expecting stable numeric codes.
- **Study notes:** Useful map when auditing failure paths in effect parsing and timeline edits.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-group.c`
- **Purpose:** Implements `GESGroup` container semantics: synchronized child timing/layer relationships, grouping/ungrouping, and derived group properties.
- **Important symbols/config:** Overrides timeline-element setters (`start`, `duration`, `priority`, etc.); child signal tracking via `ChildSignalIds`; internal flags `updating_priority`, `setting_value`; non-serialized property overrides.
- **Dependencies/integration:** Deeply tied to `GESTimeline`, `GESContainer`, `GESClip`, and timeline tree move/edit internals (`timeline_tree_move`, `timeline_add_group/remove_group`).
- **Risks:** Complex re-entrancy and notify suppression paths can create subtle ordering bugs; group duration/start updates mutate multiple children and rely on copied child lists.
- **Study notes:** This is core to multi-clip editing behavior; inspect control-mode transitions (`GES_CHILDREN_IGNORE_NOTIFIES/UPDATE`) when debugging cascaded edits.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-group.h`
- **Purpose:** Public declaration for `GESGroup`.
- **Important symbols/config:** `ges_group_new()` constructor and type structs.
- **Dependencies/integration:** Subclasses `GESContainer`.
- **Risks:** Public API is intentionally small; behavior largely emergent from parent/container edit logic.
- **Study notes:** Prefer higher-level `ges_container_group()` for grouping strategy, as noted in docs.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-image-source.c`
- **Purpose:** Legacy `GESImageSource` implementation that decodes media and freezes a frame for still-image output.
- **Important symbols/config:** `uri` construct-only property; source bin assembly `uridecodebin -> videoscale -> videoconvert -> imagefreeze`; ghosted `src` pad.
- **Dependencies/integration:** `GESVideoSource` subclass and `GESSource::create_source`; uses `ges_video_uri_source_get_natural_size` hook.
- **Risks:** Deprecated since 1.18; `ges_image_source_new` duplicates URI after extraction (potential ownership/duplication quirks); dynamic-pad linking assumes single compatible decoded video stream.
- **Study notes:** Kept for compatibility; modern flow uses `GESUriSource` with internal image-freeze behavior.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-image-source.h`
- **Purpose:** Public type declaration for deprecated `GESImageSource`.
- **Important symbols/config:** Exposes `uri` field in instance struct.
- **Dependencies/integration:** Subclasses `GESVideoSource`.
- **Risks:** Public field exposure is fragile and legacy-oriented.
- **Study notes:** Mostly historical API surface.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/ges/ges-internal.h`
- **Purpose:** Internal umbrella header for private macros, internal APIs, cross-module hooks, and utility declarations across GES.
- **Important symbols/config:** Direct field-access macros (`_START`, `_DURATION`, etc.), flags/macros for editing state, many `G_GNUC_INTERNAL` APIs (timeline/tree/asset/cache/formatter/effect/discoverer utilities), defaults (`DEFAULT_WIDTH/HEIGHT/FRAMERATE`), serialization mask `GES_PARAM_NO_SERIALIZATION`.
- **Dependencies/integration:** Central coupling point among timeline, assets, formatter, effects, tracks, clips, XML formatter internals, and nle helpers.
- **Risks:** High coupling and broad surface increase maintenance cost; direct-field macros bypass accessor MT-safety guarantees; private API drift can break internal callers silently.
- **Study notes:** Treat as the “private contract map” of GES; useful for architecture tracing, but changes here are high-impact.

