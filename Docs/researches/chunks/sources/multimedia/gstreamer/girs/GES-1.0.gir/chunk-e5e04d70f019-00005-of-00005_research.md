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
