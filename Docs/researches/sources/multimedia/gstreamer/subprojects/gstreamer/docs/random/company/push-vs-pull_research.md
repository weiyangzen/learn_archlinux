# Research: sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/company/push-vs-pull

Source group: `group-025220-1273bc68fff7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/company/clocks`

- **Purpose**: Early design note defining “stream time” semantics, clock behavior across `NULL/READY/PAUSED/PLAYING`, and separation between clock time vs element-local time (especially across seek/loop).
- **Important symbols/configuration**:
  - APIs discussed: `gst_clock_get_time`, `gst_clock_wait`, `gst_element_get_time`, `gst_element_get_clock`, proposed `gst_element_(clock_)seek`.
  - Flag: `GST_ELEMENT_NEEDS_CLOCK`.
  - Concepts: clock providers, providerless/system clock, optional sync points.
- **Dependencies**: Core GStreamer state machine, element state transitions, clock provider elements, scheduler behavior, buffer timestamps.
- **Integration role**: Connects pipeline-level state changes with timing for sinks/sync; describes how elements align buffer timestamps to element time while clock remains monotonic since start.
- **Risks / gaps**:
  - Many unresolved `FIXME`s (provider removal, providerless clocks, EOS handling while others run, sync-point model).
  - Mentions hypothetical APIs and naming debates (`GstTime` vs `GstClockTime`), so not reliable as implementation truth.
  - Ambiguity about whether paused elements’ local time should continue.
- **Study notes**: Treat as historical architecture rationale; verify against current `GstClock`/`GstElement` API and modern clock selection/takeover behavior.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/company/gstdata`

- **Purpose**: Planned object model for `GstData` hierarchy (buffers + events) with manual inheritance, refcounting, mutability rules, and event taxonomy.
- **Important symbols/configuration**:
  - Base structs: `_GstData`, `_GstDataClass`; function pointers `copy`/`free`.
  - Refcount path with optional atomics + `GMutex`.
  - Flag: `GST_DATA_READONLY`.
  - Stream offsets: `offset[GST_OFFSET_TYPES]` including `GST_OFFSET_BYTES/TIME/FRAMES`, `GST_OFFSET_INVALID`.
  - Event classes listed (`NewMedia`, `Discontinuous`, `EOS`, `Length`, plus upstream lock/seek/flush variants).
- **Dependencies**: GLib type/refcount patterns, GStreamer buffer/event transport, plugin event-awareness, memory allocators (`g_new`, `g_free`, old memchunk idea).
- **Integration role**: Defines data contract for in-stream payloads and control events; explains copy-on-write discipline when refcount > 1.
- **Risks / gaps**:
  - Header explicitly says plan, not current implementation.
  - Contradictions/obsolescence markers (`STATUS: not implemented as class`, multiple `FIXME`s, event plugin typing limitations).
  - Thread-safety limited to creation/refcount, not general mutation.
- **Study notes**: Useful for historical evolution of `GstBuffer`/event semantics and COW thinking; cross-check modern `GstMiniObject` lineage.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/company/gstparse`

- **Purpose**: User-facing grammar/design note for `GstParse` pipeline-string syntax used by `gst-launch` and app configuration.
- **Important symbols/configuration**:
  - Core syntax: element names, `name=value` props, links via `!`, pad refs via `.pad`, element refs via `name.pad`.
  - Bin/thread grouping syntax: `(...)`, `type.(...)`, `{...}` for thread bin.
  - Request-pad style pattern mention (`src%d`).
  - Debug tip: `--gst-mask=0x10000`.
- **Dependencies**: Element factory names, pad availability (including dynamic pads), linking/negotiation behavior, scheduler/thread boundaries with `queue`.
- **Integration role**: Bridges declarative pipeline strings to runtime element graph creation, property setting, and deferred links.
- **Risks / gaps**:
  - Contains old elements/tools (`mad`, `osssink`, `spider`, GConf paths) and legacy shell escaping guidance.
  - Some examples are marked non-working or rely on dynamic pad timing assumptions.
  - Potential confusion from historical syntax details vs current parser behavior.
- **Study notes**: Strong for conceptual parse model and link-reference rules; validate exact grammar/features with current `gst_parse_launch` docs and `gst-launch-1.0`.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/company/gvadec.txt`

- **Purpose**: Introductory internals paper framing GStreamer architecture (plugins, registry, elements, states, caps negotiation) via an MP3 playback sample.
- **Important symbols/configuration**:
  - Sample flow: `gst_init` → `gst_parse_launch(...)` → `gst_element_set_state(...PLAYING)` → iterate bin.
  - State model: `NULL`, `READY`, `PAUSED`, `PLAYING`; transition responsibilities.
  - Debugging: categories/levels and `GST_DEBUG`.
  - Caps model: set operations, intersection, fixation, serialization.
- **Dependencies**: Registry/cache (`gst-register`, `gst-inspect`), plugin factories, GObject properties/interfaces, schedulers/clocking subsystem.
- **Integration role**: High-level conceptual map of how pipeline construction, negotiation, and state transitions cooperate in core runtime.
- **Risks / gaps**:
  - Dated references, typos, and placeholder `FIXME`s indicate draft/aging content.
  - Some API names and program structure likely pre-1.0.
  - External links/references may be stale.
- **Study notes**: Good mental model document; use alongside current core design docs for accurate API and state-transition details.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/company/push-vs-pull`

- **Purpose**: Design discussion on execution models (`loopbased`, `chainbased`/push, `getbased`/pull) and scheduler/cothread tradeoffs.
- **Important symbols/configuration**:
  - Element classes:
    - `chainbased`: one sink pad, push callback.
    - `getbased`: source-pad get callbacks, pull on demand.
    - `loopbased`: mixed behavior, heavier scheduling.
  - Pipeline ordering examples for cothread switch cost.
- **Dependencies**: Scheduler implementation, pad activation mode, external libraries with strict push/pull assumptions.
- **Integration role**: Explains why mixed push/pull topologies can incur scheduling overhead and why dual-mode elements/superclasses could help.
- **Risks / gaps**:
  - Marked as idea draft; not normative.
  - Performance claims are qualitative, no measured data.
  - Terminology and architecture likely evolved.
- **Study notes**: Useful for intuition about activation-mode compatibility and wrapping cost; verify modern push/pull activation APIs and task model.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/company/tagging`

- **Purpose**: Practical write-up of tag handling with `GstTagList`, merge modes, and producer/consumer responsibilities across apps and plugins.
- **Important symbols/configuration**:
  - Tag registration: `gst_tag_register` with name/nick/description/GType/merge func.
  - Multi-value semantics per tag and optional merge function behavior.
  - Merge modes:
    - `REPLACE_ALL`, `REPLACE`, `PREPEND`, `APPEND`, `KEEP`, `KEEP_ALL`.
  - Plugin path hint for mappings: `gst-plugins/gst/tags/*`.
  - `GstTagSetter` interface workflow for writing tags.
- **Dependencies**: GValue/GType system, plugin tag parsers/mappings, event signaling (`found-tag`, tag events), pipeline tag propagation.
- **Integration role**: Defines how metadata enters pipeline (extractors/apps), propagates, merges, and gets written back by tag-capable elements.
- **Risks / gaps**:
  - Informal tone and historical context; not a formal spec.
  - Relies on convention consistency across plugins for format mappings.
  - Event/signal names and interfaces should be verified against current headers.
- **Study notes**: Strong conceptual source for merge semantics and ownership boundaries; confirm with current `gsttag.h` and `GstTagSetter` docs.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/company/time`

- **Purpose**: Clarifies three distinct timing concerns: clock time, element time, and cross-element synchronization.
- **Important symbols/configuration**:
  - Clock providers beyond system clock (sound card/webcam-derived pacing).
  - Element time derived from `PLAYING` start clock timestamp, pause-aware, discontinuity-adjustable.
  - “Clock events” concept for near-simultaneous state-change alignment.
- **Dependencies**: Clock provider behavior, buffer timestamps, state transitions, discontinuity/seek handling.
- **Integration role**: Conceptual split intended to reduce design confusion in clocking subsystem and explain starvation-resistant pacing choices.
- **Risks / gaps**:
  - Explicitly says synchronization is unsolved and handled implicitly at that time.
  - Historical design note; mechanisms may differ now.
  - No concrete API mapping in this file.
- **Study notes**: Good taxonomy for reasoning about timing bugs; pair with modern docs on pipeline base-time, running-time, and clock slaving/sync.

