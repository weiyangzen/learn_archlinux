# Research: sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/element-types/base-classes.md

Source group: `group-023946-35329f311873`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/element-types/base-classes.md`

**Purpose**
- Explains when to use GStreamer pre-made base classes instead of implementing low-level element behavior from scratch.
- Focuses on sources, sinks, and 1:1 transform/filter elements.

**Important symbols / configuration**
- Sink side: `GstBaseSink`, `GstAudioBaseSink`, `GstAudioSink`, `GstVideoSink`.
- Source side: `GstBaseSrc`, `GstPushSrc`, `GstAudioBaseSrc`, `GstAudioSrc`.
- Transform side: `GstBaseTransform`.
- Typical subclassing pattern via `G_DEFINE_TYPE(..., GST_TYPE_BASE_SINK)` and vfunc wiring like `set_caps`, `render`, `create()`, `open()/close()/write()`, `open()/close()/read()`.
- Key behavioral constraints:
  - `GstBaseSink`: one sink pad only.
  - `GstBaseSrc`/`GstPushSrc`: one source pad only.
  - `GstBaseTransform`: one sink pad + one source pad only (1-to-1 model).

**Dependencies**
- Core GStreamer object model (`GObject`, virtual methods, pad activation).
- Audio/video-specific base libraries implied by class usage.
- Links to advanced scheduling/random access docs for deeper behavior rules.

**Integration role**
- Acts as the practical bridge from “generic element internals” to “real plugin implementation choices.”
- Establishes when to choose:
  - generic base classes for control/flexibility,
  - higher-level audio classes for speed of implementation and shared sync/clock behavior.

**Risks / caveats**
- Choosing too high-level a base class can block advanced/nonstandard behavior.
- Multi-pad requirements cannot be solved directly with these base classes; requires manager/bin composition.
- `GstVideoSink` section notes limited added behavior in this doc context (“currently does nothing yet but add another compile dependency”).

**Study notes**
- Core decision axis: implementation effort vs control over scheduling/sync.
- Preroll handling is a major reason to use sink base classes.
- `GstBaseTransform` is ideal for simple filters, not demux/decoder-style topology or parsing-heavy multi-output logic.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/element-types/index.md`

**Purpose**
- Intro page for “special element types” in plugin development docs.
- Frames the shift from low-level internals to higher-level construction patterns.

**Important symbols / configuration**
- No APIs defined directly; it scopes upcoming categories: sources, sinks, transforms, N-to-1, managers.

**Dependencies**
- Conceptually depends on earlier low-level chapters and upcoming specialized pages.

**Integration role**
- Navigation/organization node for the element-types chapter.

**Risks / caveats**
- High-level only; no implementation detail here.

**Study notes**
- Use this as the conceptual index before diving into per-type guidance.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/element-types/manager.md`

**Purpose**
- Describes “manager” elements as wrappers/composers around other elements, typically via `GstBin` + ghost pads.

**Important symbols / configuration**
- `GstBin`, ghost pads, `_init()`, optional custom handling via signals or embedded helper elements.
- Typical use cases:
  - custom events,
  - custom pad query/convert behavior,
  - pre/post data handling around another element,
  - exposing multi-element internals as one external element.

**Dependencies**
- GStreamer bin/ghost-pad composition model.
- Downstream/upstream behavior customization through event/query/data hooks.

**Integration role**
- Recommended pattern when base classes’ single-pad/topology constraints are insufficient.
- Key for presenting complex internal graphs as a simple element API.

**Risks / caveats**
- Added wrapping layer can obscure data/control flow if not structured clearly.
- Custom interception logic can introduce subtle behavior divergence from wrapped element defaults.

**Study notes**
- Manager pattern is the documented escape hatch for multi-pad or orchestration-heavy designs.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/element-types/n-to-one.md`

**Purpose**
- Explains synchronization model for N-to-1 elements/muxers and references helper support.

**Important symbols / configuration**
- `GstCollectPads` helper class.
- Core behavior: each input pad is push-threaded; element selects by earliest expected timestamp and advances iteratively until EOS.

**Dependencies**
- Prior concepts: request/sometimes pads and scheduling modes.
- Timestamp correctness on input streams is assumed for proper synchronization.

**Integration role**
- Provides baseline implementation strategy for mux-like aggregators in GStreamer.

**Risks / caveats**
- `GstCollectPads` only handles basic “collect and choose earliest timestamp” workflow.
- More advanced gating/scheduling policies must be implemented manually.

**Study notes**
- Treat `GstCollectPads` as a primitive, not a complete mux framework.
- Custom policy requirements should be identified early to avoid repainting architecture later.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/element-types/one-to-n.md`

**Purpose**
- Guidance for 1-to-N demuxers/parsers, emphasizing scheduling choices and caps behavior.

**Important symbols / configuration**
- Demuxers should use fixed caps.
- Parser definition here: demuxer-like splitter with one src pad and no data mutation beyond framing.
- Scheduling options:
  - self-driven task (good for random-access formats like AVI),
  - upstream push-driven mode (good for streaming/network sources like Ogg),
  - possibly multiple modes for compatibility/performance.

**Dependencies**
- Caps negotiation and scheduling-mode docs.
- Random-access capability of upstream/storage source.

**Integration role**
- Connects format semantics (container/stream properties) to runtime scheduling architecture.
- Highlights why demux/parser implementation affects broad app compatibility (e.g., editing workflows).

**Risks / caveats**
- Single scheduling-mode support may work for simple playback but fail in broader application scenarios.
- Incorrect caps or timestamping strategy can break downstream decoding/sync.

**Study notes**
- Main design decision is scheduling model coverage, not just parsing correctness.
- Multi-mode support is framed as a practical interoperability/performance lever, not optional polish.

