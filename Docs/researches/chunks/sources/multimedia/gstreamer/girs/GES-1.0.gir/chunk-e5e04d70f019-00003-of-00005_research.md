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
