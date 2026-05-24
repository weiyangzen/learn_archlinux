# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/assets/test-auto-transition.xges

Source group: `group-023994-df83beb02298`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/assets/png.png`
- **Purpose**: Binary fixture image for GES/GStreamer tests; used as deterministic media input rather than code.
- **Important symbols/config**: Starts with valid PNG signature; IHDR bytes indicate approximately **320x240**, **8-bit RGBA** (`color type 6`) and standard zlib-compressed IDAT chunks.
- **Dependencies**: Consumed by PNG-capable loaders in the GStreamer stack (e.g., URI/image decoding paths used by tests).
- **Integration role**: Acts as a stable asset to verify parsing/decoding/asset-handling behavior in test pipelines.
- **Risks**: Binary blob is non-reviewable in diffs; accidental corruption is hard to detect manually. Best guarded by hash/round-trip decode checks.
- **Study notes**: Treat as immutable fixture; if updating, document why and keep dimensions/format expectations synchronized with tests.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/assets/test-auto-transition.xges`
- **Purpose**: Serialized GES project fixture focused on **auto-transition disabled** behavior.
- **Important symbols/config**:
  - `<timeline properties='... auto-transition=(boolean)false'>`
  - Both layers also set `auto-transition=false`.
  - Two tracks: audio (`track-type="2"`) and video (`track-type="4"`).
  - Uses dummy URI asset `file:///test/not/exisiting` (`GESUriClip`), so tests exercise project structure without real media.
  - Clip `id=0` includes `GESEffect` `agingtv` with child property `scratch-lines=12`.
- **Dependencies**: GES XGES parser/serializer, GObject property parsing, GESEffect/UriClip type registry.
- **Integration role**: Baseline for asserting timeline/layer auto-transition flags are preserved and not auto-enabled by load/save logic.
- **Risks**: Typo in fake URI (`exisiting`) is intentional fixture behavior but can be confusing; effect plugin availability may influence some runtime paths.
- **Study notes**: Compare directly with `test-project.xges`; primary delta is transition flags (and one stream profile attribute difference).

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/assets/test-project.xges`
- **Purpose**: General project fixture with **auto-transition enabled** and multi-layer timeline content.
- **Important symbols/config**:
  - Layer properties use `auto-transition=(boolean)true`.
  - First stream-profile (`id='0'`) includes `enabled='0'` (not present in all sibling fixtures).
  - Same dummy URI asset and two-track layout as other fixtures.
  - Includes same `agingtv` effect on clip `id=0`.
- **Dependencies**: Same GES XML/property/asset machinery as above, plus stream-profile enabled-state parsing.
- **Integration role**: Reference fixture for project serialization/deserialization, especially layer auto-transition + encoding-profile fields.
- **Risks**: Divergence from other fixtures (e.g., `enabled='0'`) can cause subtle expectation mismatches if tests assume uniform profile fields.
- **Study notes**: Use as “enabled transitions” counterpart to `test-auto-transition.xges` for differential assertions.

### `sources/multimedia/gstreamer/subprojects/gst-editing-services/tests/check/assets/test-properties.xges`
- **Purpose**: Minimal property-focused project fixture (single layer/clip) to test property persistence with reduced scene complexity.
- **Important symbols/config**:
  - One layer with `auto-transition=true`, metadata `a=(guint)3`.
  - One clip (`GESUriClip`, `track-types="6"`) and one `agingtv` effect (`scratch-lines=12`).
  - Standard two-track timeline (audio/video) retained.
- **Dependencies**: GES property/meta parsing and effect child-property restoration.
- **Integration role**: Smaller target for property round-trip tests; isolates metadata/properties from multi-layer interactions.
- **Risks**: Because it is simplified, it may not catch inter-layer/property interaction bugs covered by fuller fixtures.
- **Study notes**: Best used for focused assertions on `properties`/`metadatas` parsing rather than transition-creation behavior.

