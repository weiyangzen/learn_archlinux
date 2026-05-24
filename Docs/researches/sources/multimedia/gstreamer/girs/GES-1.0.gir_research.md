# Research: sources/multimedia/gstreamer/girs/GES-1.0.gir

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/girs/GES-1.0.gir`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GES-1.0.gir/chunk-e5e04d70f019-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GES-1.0.gir/chunk-e5e04d70f019-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GES-1.0.gir/chunk-e5e04d70f019-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GES-1.0.gir/chunk-e5e04d70f019-00004-of-00005_research.md` |
| 5 | 1048576-1096879 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GES-1.0.gir/chunk-e5e04d70f019-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e5e04d70f019-00001-of-00005`

## `sources/multimedia/gstreamer/girs/GES-1.0.gir` (chunk `00001/00005`)

### Purpose
- Auto-generated GIR metadata for **GStreamer Editing Services (GES) 1.0** (`libges-1.0.so.0`) used by introspection bindings and API docs.
- Defines type system surface (classes, interfaces, enums, callbacks, properties, signals), not implementation logic.
- This chunk covers core timeline/editing abstractions and a large part of the public API contract.

### Key symbols and configuration in this chunk
- Namespace/deps: includes `GObject-2.0`, `Gio-2.0`, `Gst-1.0`, `GstPbutils-1.0`, `GstVideo-1.0`; package `gst-editing-services-1.0`.
- Asset model:
- `GES.Asset` with cache-based lookup (`request`, `request_async`, `request_finish`), extraction (`extract`), reload marker (`needs_reload`), and proxy chain APIs.
- `AssetLoadingReturn` enum: `ERROR`, `ASYNC`, `OK`.
- Editing/timeline model:
- `GES.Container` (child ownership, grouping/ungrouping, signals `child-added`/`child-removed`, `height`).
- `GES.Clip` (core track elements, supported formats, top effects, split/move/layer operations, time conversion APIs).
- Effect/time model:
- `GES.BaseEffect` time-effect registration (`register_time_property`, `set_time_translation_funcs`) and `BaseEffectTimeTranslationFunc`.
- `GES.Effect`/`GES.EffectClip` and effect asset types.
- Extraction contract:
- `GES.Extractable` interface with `get_id`, `set_asset(_full)`, `get_asset(_full)`, and ID/type normalization hooks in `ExtractableInterface`.
- Track/media specializations shown:
- `AudioSource`, `AudioTestSource`, `AudioTrack`, `AudioUriSource`, `AudioTransition`, `ClipAsset`, `DiscovererManager`, `CommandLineFormatter`.
- Enums/error surface:
- `Edge`, `EditMode`, `Error` (`GES_ERROR_*` domain), plus container child-control enum.

### Dependency and integration role
- Sits at the boundary between C GES internals and language bindings (Python/JS/etc.) via GObject Introspection.
- Couples GES timeline semantics to GStreamer runtime behavior (elements, caps, discoverer, clock times, pads/effects).
- Encodes ownership/transfer semantics (`transfer-ownership`, `nullable`, async callback contracts) critical for safe binding generation.

### Risks and sharp edges
- Thread-safety migration: many APIs/macros deprecated in favor of `_full` or getter methods for MT-safety (`get_error_full`, `get_proxy_full`, `get_children`, etc.).
- Memory/ownership mistakes likely if callers ignore transfer annotations (`full` vs `none`).
- Async request behavior depends on `GMainContext` used at `ges_init`; callback threading assumptions can break apps.
- Time effects are constrained and can invalidate edits/splits if mapping is not monotonic/reversible or causes duration-limit conflicts.
- Clip/track operations can fail due to timeline overlap/config rules (`GES_ERROR_INVALID_OVERLAP_IN_TRACK`, negative time/layer, insufficient internal content).

### Study notes for next chunks
- Continue mapping class hierarchy from this base: `TimelineElement -> Container -> Clip` and `TrackElement -> Source/Operation/Effect`.
- Track all deprecations vs replacements to build a “safe API subset” for modern usage.
- Build a quick reference of edit/time-conversion APIs (`get_internal_time_from_timeline_time`, reverse mapping, frame conversion) and their failure conditions.
- This chunk ends mid-token at `GES_FRAME_NUMBER_IS_VALID`; remaining constants/macros/types are in later chunks.

### Chunk 2: `chunk-e5e04d70f019-00002-of-00005`

## `sources/multimedia/gstreamer/girs/GES-1.0.gir` (chunk `262144-524288`)

**Purpose**
This chunk defines a large middle section of the GES introspection API: timeline serialization (`Formatter`), grouping/layering (`Group`, `Layer`), metadata system (`MetaContainer` + marker APIs), playback/render orchestration (`Pipeline`), project/asset lifecycle (`Project`), and source/operation class hierarchies. It is interface-contract data for bindings, not implementation code.

**Important symbols / configuration surfaced**
- Core constants/macros: `GES_FRAME_NUMBER_NONE`, `GES_MULTI_FILE_URI_PREFIX`, timeline macros (`GES_TIMELINE_ELEMENT_*`), metadata keys (`GES_META_*`), padding constants.
- Serialization stack: `GESFormatter`, `GESFormatterClass.register_metas`, URI capability checks, deprecated `load/save` vfuncs replaced by timeline-level APIs.
- Composition/grouping: `GESGroup` temporal/layer-relative behavior; `GESLayer` clip container, auto-transition toggles, active-for-track controls, and signals (`clip-added`, `clip-removed`, `active-changed`).
- Metadata subsystem: `GESMetaContainer` typed set/get/register API, `MetaFlag` (`READABLE/WRITABLE`), `notify-meta` signal.
- Markers: `GESMarker`, `GESMarkerList`, `MarkerFlags` (`SNAPPABLE`), add/move/remove/list signalized lifecycle.
- Pipeline modes: `PipelineFlags` (`PREVIEW_*`, `RENDER`, `SMART_RENDER`), thumbnail APIs, preview sinks/filters, render settings precondition.
- Project management: `GESProject` as `GESAsset` for timeline extraction; asset registry/load/save signals and recovery hooks (`missing-uri`, `error-loading-asset`).
- Class hierarchy anchors: `Source`, `SourceClip`, `Operation`, `OperationClip`, `OverlayClip`; deprecated `ImageSource`/`MultiFileSource`/`PitiviFormatter`.

**Dependencies and external contracts**
- Heavy GLib/GObject introspection semantics (`transfer-ownership`, signals, vfuncs, `GType`).
- GStreamer core/video/pbutils types: `GstElement`, `GstCaps`, `GstSample`, `GstMeta`, `GstClockTime`, `GstEncodingProfile`, `GstRank`.
- Gio init interfaces on assets/projects (`AsyncInitable`, `Initable`).
- Strong reliance on timeline/asset abstractions defined elsewhere in GES (`Timeline`, `Clip`, `TrackElement`, `Asset`, `Extractable`, `MetaContainer`).

**Integration role in the repo**
This GIR chunk is the authoritative ABI/API description used by language bindings and tooling. It ties together editor-time concepts (clips/layers/groups), metadata extensibility, runtime pipeline behavior, and project persistence/recovery workflows. Deprecation/version tags here drive downstream compatibility decisions.

**Risks / sharp edges**
- MT-safety migrations: many APIs are deprecated in favor of `*_full` copies; mixing old/new can cause thread-safety and lifetime bugs.
- Ownership pitfalls: returned lists/objects vary between borrowed and full refs; incorrect unref/free handling is easy.
- Pipeline state/order constraints: sink setters require `GST_STATE_NULL`; render modes require prior `set_render_settings`; timeline is effectively set-once.
- Deprecated paths still visible (`ImageSource`, `MultiFileSource`, `PitiviFormatter`, formatter load/save vmethods), increasing accidental legacy usage risk.
- Layer priority APIs are deprecated; direct priority edits may conflict with automatic timeline management.
- Smart render limitation noted: incompatible with tracks where mixing is enabled.
- Metadata type registration can silently reject later writes if flags/type constraints are mismatched.

**Study notes**
- Prefer non-deprecated APIs: `ges_timeline_load/save_*`, `*_full` getters, timeline-managed layer movement.
- Treat GIR `transfer-ownership` and deprecation/version metadata as binding-critical, not documentation-only.
- For project loading flows, model around signals (`loading`, `loaded`, `error-loading`, `missing-uri`) for robust recovery.
- For metadata, distinguish dynamic `set_meta` from static registered keys; enforce key/type discipline early.
- This chunk ends mid timeline macro docs; remaining timeline-element details likely continue in next chunk.

### Chunk 3: `chunk-e5e04d70f019-00003-of-00005`

## CHUNK Notes — `sources/multimedia/gstreamer/girs/GES-1.0.gir` (`chunk-e5e04d70f019-00003-of-00005`)

### Purpose
This chunk is GIR introspection metadata for core GStreamer Editing Services (GES) timeline APIs. It describes callable ABI, object model, properties, signals, deprecations, and ownership/transfer rules used by language bindings (Python, JS, etc.), not runtime implementation logic.

### Important symbols and configuration
- `GESTimelineElement` macros/constants and MT-safety migration:
  - Deprecated direct-access macros (`*_NAME`, `*_PARENT`, `*_TIMELINE`) in favor of getter APIs with safer ownership semantics.
  - `GES_TIMELINE_ELEMENT_NO_LAYER_PRIORITY` sentinel (`4294967295`).
  - Notes that some macros now call getters and are no longer lvalues.
- `GESTestClip`:
  - Test source clip asset with configurable ID string (`framerate`, `width`, `height`, `max-duration`).
  - Audio/video knobs: `freq`, `mute`, `volume`, `vpattern`.
- Text overlay stack:
  - Enums `GESTextHAlign`, `GESTextVAlign`.
  - `GESTextOverlay` (operation-level) and `GESTextOverlayClip` (clip-level) with text/font/color/alignment/position getters/setters.
- `GESTimeline` (major chunk content):
  - Constructors: `new`, `new_audio_video`, `new_from_uri`.
  - Lifecycle/edit flow: `commit`, `commit_sync`, `freeze_commit`, `thaw_commit`.
  - Structural APIs: add/remove/move layer/track, paste element, load/save URI.
  - Properties: `auto-transition`, `duration`, `snapping-distance`.
  - Signals for model changes and editing behavior: `commited`, `layer/track/group added/removed`, `select-tracks-for-object`, snapping signals.
- `GESTimelineElement` (abstract base):
  - Time model properties: `start`, `duration`, `in-point`, `max-duration`, `timeline`, `parent`, `name`.
  - Editing APIs: `edit(_full)`, `ripple`, `roll`, `trim`, direct setters with validation.
  - Child-property bridge APIs (`add_child_property`, `lookup_child`, get/set child property variants) for exposing wrapped child `GObject` props.

### Dependencies
- Heavy GLib/GObject dependency: type system, signals, `GParamSpec`, `GValue`, `GList`, `GPtrArray`.
- GStreamer dependency: `GstBin`, `GstPad`, `GstClockTime`.
- GES internal type graph: `Layer`, `Track`, `Clip`, `TrackElement`, `Group`, `Asset`, `Operation`, `OverlayClip`, `SourceClip`.
- Introspection annotations (`transfer-ownership`, `nullable`, `deprecated-version`, `version`) are critical for generated bindings.

### Integration role
This metadata defines how editors/pipelines interact with timeline composition:
- Timeline is the orchestrator connecting layers/clips to tracks/pads.
- Commit-based editing batches timeline changes before backend application.
- Track selection signals provide extension points for custom stream/track routing.
- `TimelineElement` is the cross-cutting base for timing/edit semantics across clips/effects/sources.

### Risks and sharp edges
- Thread-safety/API migration risk: several old accessors/macros are deprecated due to MT-unsafety.
- Ownership risk in bindings: old APIs return borrowed pointers; newer `_full` APIs return owned refs/lists.
- Behavioral risk: many mutating calls may return success while some child track-element placements still fail (documented for add layer/track scenarios).
- Consistency risk: disabling edit APIs (`disable_edit_apis`) shifts overlap/validity enforcement responsibility to caller.
- One-shot paste contract: deep copies used for paste are consumable and not reusable.
- Signal typo compatibility: signal name is `commited` (single “t”), likely ABI-stable despite spelling.

### Study notes
- Prioritize understanding three coordinate spaces described under `TimelineElement`: timeline, internal source, internal sink.
- For binding work, track deprecation replacements especially `_full` variants and transfer annotations.
- For editor logic, focus on overlap rules + auto-transition behavior + commit/snap lifecycle.
- Chunk ends mid-`TimelineElementClass` vmethod table; full subclassing contract continues in later chunks.

### Chunk 4: `chunk-e5e04d70f019-00004-of-00005`

## `sources/multimedia/gstreamer/girs/GES-1.0.gir` (chunk `00004/00005`)

- **Purpose:** This chunk maps the mid/upper GES editing model into GIR metadata: timeline edit vfuncs, title/text sources, track/track-element core APIs, URI-backed clip/assets, and large transition/type enums for language bindings.

- **Important symbols/configuration:**
  - `TimelineElementClass` vfuncs for edit behaviors (`ripple`, `roll_*`, `trim`, `set_priority`), child-property plumbing (`list_children_properties`, `lookup_child`, `set_child_property_full`), and track/framerate queries.
  - `TitleClip` is heavily deprecated (since `1.6`) in favor of child-property access on timeline/track elements and `TitleSource`.
  - `TitleSource` is the active title-rendering source (`text`, alignment, colors, positions, font).
  - `Track` (`GESTrack`) defines caps/restriction-caps, mixing mode, add/remove/commit lifecycle, and emits `commited`, `track-element-added`, `track-element-removed`.
  - `TrackElement` is the abstract per-track timeline unit with control-binding APIs, child-property registration, `active`, `has-internal-source`, and many deprecated wrappers replaced by timeline-element APIs.
  - MT-safety migration pattern appears repeatedly: old getters deprecated in `1.30`, replaced by `_full` methods returning owned refs.
  - `TrackType` bitfield (`UNKNOWN/AUDIO/VIDEO/TEXT/CUSTOM`) and `VideoStandardTransitionType` enum (very large list; chunk ends mid-enum).
  - `UriClip`/`UriClipAsset`/`UriSourceAsset` cover media discovery and stream-specific asset extraction; async creation APIs are emphasized.

- **Dependencies visible in this slice:**
  - Strong coupling to `GObject`/`GLib` types and ownership conventions.
  - GStreamer core types: `GstElement`, `GstCaps`, `GstControlBinding`, `GstControlSource`, `GstClockTime`.
  - Discovery stack: `GstPbutilsDiscoverer*`.
  - GIO async init and async result patterns (`AsyncInitable`, `Initable`, `GAsyncResult`).
  - NLE backend integration (`nlecomposition`/`NLEObject`) via docs and track-element semantics.

- **Integration role in the larger system:**
  - Defines how clips/sources/effects become track elements, then get scheduled/committed into track backend composition.
  - Provides the introspection contract bindings rely on (method signatures, transfer ownership, deprecated status, version gates).
  - Encodes editing semantics (ripple/roll/trim) and automation semantics (control sources on child properties) used by higher-level editors.

- **Risks and sharp edges:**
  - Deprecated APIs are abundant; using old methods can break forward compatibility and thread-safety expectations.
  - Ownership differences (`transfer none` vs `full`) are easy to misuse in bindings/manual C code.
  - `ges_uri_clip_new` may synchronously discover media (blocking IO/CPU) if used directly.
  - `restriction-caps` are explicitly ignored in smart-render mode.
  - `has-internal-source` affects validity of `in-point`/`max-duration`; wrong setting can invalidate timing behavior.
  - Many callbacks are `introspectable="0"`; some behaviors are effectively C-only override surfaces.

- **Study notes:**
  - Treat this as a migration-heavy API zone: prefer `_full` methods and timeline-element child-property APIs.
  - When reviewing runtime bugs, check `Track.commit` + `commited` signal flow and control-binding auto-clamp behavior first.
  - For title/text features, center analysis on `TitleSource` rather than deprecated `TitleClip` setters/getters.
  - Continue into next chunk for completion of `VideoStandardTransitionType` and subsequent classes/constants.

### Chunk 5: `chunk-e5e04d70f019-00005-of-00005`

## CHUNK Notes — `sources/multimedia/gstreamer/girs/GES-1.0.gir` (chunk `...00005-of-00005`)

### Purpose
This tail chunk captures high-level GES introspection metadata for:
- video-centric types (`VideoTestSource`, `VideoTrack`, `VideoTransition`, `VideoUriSource`)
- test-pattern and transition enums
- library/global utility APIs (init/deinit, formatter lookup, asset listing, versioning, metadata helpers)

It defines what language bindings see (methods, properties, ownership, deprecations, version gates).

### Important symbols and configuration
- `VideoTestPattern` enum: maps many synthetic patterns (`smpte`, `snow`, `solid_color`, etc.) used by `VideoTestSource`.
- `VideoTestSource`:
  - `get_pattern` / `set_pattern`
  - implements `Extractable`, `MetaContainer`
- `VideoTrack`:
  - constructor `ges_video_track_new`
  - defaults documented for restriction caps: `video/x-raw`, width `1280`, height `720`, framerate `30/1`
  - guidance to use `ges_track_update_restriction_caps()`
- `VideoTransition`:
  - key property `transition-type` (`VideoStandardTransitionType`)
  - legacy `border`/`invert` accessors exist, with deprecation notes (>=1.20)
  - `set_transition_type` returns `gboolean` (change may fail)
- `VideoUriSource`:
  - construct-only `uri` property
- Init/lifecycle APIs:
  - `ges_init`, `ges_init_check`, `ges_deinit`, `ges_is_initialized`, `ges_init_get_option_group`
  - explicit thread-affinity caveat in docs (use APIs from init thread)
- Versioned/changed APIs:
  - `find_formatter_for_uri` deprecated in 1.30; prefer `find_formatter_for_uri_full`
  - `buffer_add_frame_composition_meta` added in 1.24
  - `error_quark` marked version 1.28 with `doc.skip`

### Dependencies and cross-links
- Strong GLib/GObject/GStreamer dependency surface:
  - types: `GType`, `GQuark`, `GList`, `GOptionGroup`, `GstBuffer`, `GstCaps`, `GstSample`, `GstElement`
- GES class hierarchy integration:
  - `VideoTestSource`/`VideoUriSource` <- `VideoSource`
  - `VideoTrack` <- `Track`
  - `VideoTransition` <- `Transition`
  - `XmlFormatter` <- `BaseXmlFormatter`
- Introspection annotations (`transfer-ownership`, `nullable`, `deprecated-version`, `version`) are critical for binding behavior.

### Integration role
This chunk acts as the ABI/API contract layer for runtime bindings and tooling:
- editors/timelines use track/source/transition types
- formatter and asset APIs support project load/save and URI workflows
- init/deinit/version APIs anchor process lifecycle and capability checks
- metadata helper APIs (`frame composition meta`) extend per-frame composition behavior

### Risks / gotchas
- Deprecated APIs still exposed; easy to misuse in new code (`invert`, old formatter lookup, screenshot helper).
- Ownership differences (`transfer full` vs `none`) can cause leaks or invalid frees in bindings.
- `ges_init` threading rules are strict; cross-thread calls can create subtle instability.
- Transition property semantics are type-dependent (e.g., border may be meaningless and cached).
- Construct-only `uri` on `VideoUriSource` limits mutation patterns post-construction.

### Study notes
- Treat this as generated GIR metadata, not implementation logic.
- For behavior verification, follow referenced source docs (`ges-video-transition.c`, `ges.c`, `ges-formatter.c`, etc.).
- If auditing compatibility, prioritize:
  1. deprecation/version tags
  2. ownership annotations
  3. default caps and property defaults
  4. moved-to mappings (`Edge.name`, `TrackType.name`)
