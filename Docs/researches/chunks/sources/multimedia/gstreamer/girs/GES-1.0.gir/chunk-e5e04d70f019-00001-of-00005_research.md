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
