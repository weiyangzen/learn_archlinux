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
