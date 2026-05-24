# Research: sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/ds/negotiation

Source group: `group-025221-d0b605102b46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/ds/0.9-planning2`

- **Purpose**
  - Early architecture plan for GStreamer 0.9-era core behavior: threading model, scheduling, buffer model, state model, and caps handling direction.
- **Important symbols / configuration**
  - `GstPipeline` bound to a main loop context; API calls for owned objects expected in that context.
  - Element execution via non-blocking `iterate()` with trigger-based scheduling.
  - Scheduler modes: single-threaded queue drain vs helper-thread execution owned by pipeline.
  - Proposed split of `GstBuffer` into `GstMemBuffer` (memory ownership, refcounted `GObject`) and `GstPipeBuffer` (lightweight transport struct with ts/duration/flags).
  - State split concept: `AppState` (desired) vs `ElementState` (actual).
  - Pad-side caps direction: replace `getcaps()` with pad `element_allowed_caps` field updates.
- **Dependencies**
  - Assumes GLib main-loop semantics (`GMainLoop`) and signal marshaling.
  - Depends on pad/caps negotiation machinery and core scheduler redesign.
- **Integration role**
  - Serves as a top-level design contract connecting core threading, element APIs, and negotiation behavior; many later API-change items in companion docs derive from this.
- **Risks**
  - Main-loop affinity constraints can break existing code that assumes free-thread API access.
  - `iterate()` non-blocking requirement forces significant plugin refactors (especially I/O-heavy elements).
  - Buffer type split increases API migration cost and potential confusion.
  - Dual-state model can introduce app/element divergence if transitions/signals are poorly defined.
- **Study notes**
  - Track which proposals became 0.10 reality vs abandoned ideas (`GstMemBuffer`/`GstPipeBuffer` naming likely evolved).
  - Verify how “threads not in API” was operationalized (context marshaling, scheduler internals).

---

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/ds/0.9-suggested-changes`

- **Purpose**
  - Backlog of concrete API and subsystem changes for the 0.9→0.10 transition, plus negotiation/caps/autoplugger pain points.
- **Important symbols / configuration**
  - API cleanup items: macro-to-function accessors, header split (app/plugin/registry/internal), mandatory pad templates, `gst_init()` reentrancy, `gst_pad_get_template_caps()`.
  - Link/negotiation semantics discussions: internalizing `GstPadLinkReturn`, returning `gboolean` to apps, linking vs negotiating separation.
  - Caps improvements: optional fields, multichannel audio caps requirements, MIME/caps registration + validation/fixation hooks (marked as “0.10 material” in discussion).
  - Object/property conventions: bitrate units, device/location naming, plugin category keywords.
- **Dependencies**
  - Tied to bug tracker inputs (e.g., bug #114442, #114216) and active IRC design debates.
  - Depends on registry/factory infrastructure for caps metadata registration ideas.
- **Integration role**
  - Acts as migration checklist and cross-team coordination artifact linking core, plugin ABI/API, autopluggers, and tooling/editor behavior.
- **Risks**
  - Large surface-area API churn risks plugin breakage and prolonged migration.
  - Ambiguous boundaries between app/plugin/internal APIs can cause unstable downstream usage.
  - Negotiation/autoplugger hooks are underspecified; risk of ad-hoc behavior persisting.
- **Study notes**
  - Separate “must ship in 0.10” from aspirational notes embedded in chat transcript.
  - Map each bullet to eventual implementation status and replacement APIs.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/ds/caps`

- **Purpose**
  - Problem statement document for caps UX and semantics: app format choice, autoplugger introspection, metadata carriage, constrained conversion, optional/non-critical fields, nominal vs actual values.
- **Important symbols / configuration**
  - Example pipelines illustrate negotiation visibility issues (`videotestsrc ! identity ! xvimagesink`, etc.).
  - Proposed metadata paths:
    - Stream-init event carried downstream.
    - Embedding a buffer in caps.
  - Proposed converter-limiting mechanism via a “special bin” wrapper participating in negotiation.
- **Dependencies**
  - Depends heavily on pad templates, negotiation pipeline state, and autoplugger decision logic.
  - Interacts with event model and potential caps schema extensions.
- **Integration role**
  - Frames requirements that negotiation/core APIs must satisfy; especially for application-facing format control and intelligent autoplugging.
- **Risks**
  - Overloading caps with transport metadata can blur config vs data boundaries.
  - “Caps based on other caps” can complicate determinism and debugging.
  - Lack of explicit capability semantics for transform elements harms autoplugger quality.
- **Study notes**
  - Use this as a requirements matrix when reviewing later negotiation redesign docs.
  - Pay attention to which problems were solved via events/tags vs caps fields.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/ds/negotiation`

- **Purpose**
  - Draft negotiation model centered on explicit pad properties and element/core responsibilities; includes design discussion transcript about threading, linking, and API partitioning.
- **Important symbols / configuration**
  - Pad properties:
    - `template_caps` (class-level superset)
    - `internal_caps` (element-computed allowable caps)
    - `external_caps` (core-computed peer/filter constrained caps)
    - `negotiated_caps` (final fixed format)
    - `filter_caps` (app-imposed constraints)
    - `negotiable` (element readiness flag)
  - Element flow: set templates/caps, update on state/peer changes, set `negotiable`, on negotiate copy fixed caps to negotiated.
  - Transcript themes: remove thread-safety burden from apps/plugins, context ownership, non-blocking main-loop processing, autoplugger negotiation hooks, separate “linkable” vs “negotiable”.
- **Dependencies**
  - Requires coherent core scheduler/context model and pad/caps data model.
  - Coupled to bin behavior and autoplugger APIs.
- **Integration role**
  - Connects architectural thread/context decisions with a concrete negotiation property graph and lifecycle.
- **Risks**
  - Property naming/semantics overlap (`internal` vs `external` vs `allowed`) can cause implementation ambiguity.
  - Partial negotiation in mixed-negotiable pipelines may cause repeated renegotiation and unstable outcomes.
  - Undefined “core perspective” steps indicate incomplete protocol.
- **Study notes**
  - Treat as a transitional draft; reconcile terminology with final 0.10 APIs before drawing conclusions.
  - The IRC section is high-value rationale but not normative spec; extract decisions separately from open questions.

