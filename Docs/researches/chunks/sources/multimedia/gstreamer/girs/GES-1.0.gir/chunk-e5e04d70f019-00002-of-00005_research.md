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
