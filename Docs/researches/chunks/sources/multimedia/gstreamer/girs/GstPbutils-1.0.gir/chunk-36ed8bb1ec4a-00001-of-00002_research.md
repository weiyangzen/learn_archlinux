## CHUNK: `sources/multimedia/gstreamer/girs/GstPbutils-1.0.gir` (bytes 0–262144)

### Purpose
This is an auto-generated GObject Introspection Repository (`.gir`) for `GstPbutils` (GStreamer pbutils). It exposes C API metadata (types, methods, signals, enums, ownership, versions) so language bindings can call pbutils features such as:
- media discovery (`GstDiscoverer*`)
- encoding profile/target management (`GstEncoding*`)
- plugin installation helpers
- codec utility helpers (AAC/H264/H265/H266/AV1/Opus parsing and caps conversion)
- audio visualization base class (`GstAudioVisualizer`)

### Important symbols and configuration
- Namespace/package wiring:
  - `namespace GstPbutils`, shared lib `libgstpbutils-1.0.so.0`
  - package `gstreamer-pbutils-1.0`
  - imports `Gst`, `GstAudio`, `GstBase`, `GstVideo`
- Version constants in this chunk:
  - `PLUGINS_BASE_VERSION_{MAJOR,MINOR,MICRO,NANO} = 1,29,1,1`
  - `NANO=1` indicates a non-final/dev-style build marker.
- Core class families in this chunk:
  - `AudioVisualizer` (abstract `Gst.Element`) with virtuals `setup/render/decide_allocation`, shader enum `AudioVisualizerShader`.
  - `Discoverer`, `DiscovererInfo`, and stream info subclasses (`Audio/Video/Subtitle/Container`) with sync + async APIs and signals (`discovered`, `finished`, `source-setup`, etc.).
  - `EncodingProfile` base + `EncodingAudioProfile`, `EncodingVideoProfile`, `EncodingContainerProfile`; plus `EncodingTarget` load/save/find flows.
  - `InstallPluginsContext` and `InstallPluginsReturn` for external plugin installer interaction.
- Codec utility API coverage here includes many caps/bitstream translators and level/profile helpers for AAC, H.264/H.265/H.266, AV1, MPEG-4 video, Opus.
- Deprecated API is explicitly marked (e.g., legacy `get_misc`, `get_tags` paths), with replacement guidance embedded.

### Dependencies
- Strong GLib/GObject dependency (types, signals, main loop, `GError`, `GVariant`, `GList`, ownership rules).
- Strong GStreamer core dependency (`GstCaps`, `GstBuffer`, `GstTagList`, `GstToc`, `GstElement`).
- Depends on plugin-base C headers under `gst-libs/gst/pbutils/*`.
- Async discoverer requires `GMainContext/GMainLoop`; some signals are emitted from streaming threads.

### Integration role
This GIR is the binding contract between pbutils C ABI and higher-level consumers (Python/JS/Rust via GI). It defines:
- callable surface area and ABI-stable names
- memory transfer semantics (`transfer-ownership`)
- feature gating by version tags (`version="1.xx"`)
- object hierarchy and signal signatures used by runtime bindings and generated docs.

### Risks and caveats
- **Do not edit**: file is generated; source of truth is C headers/annotations.
- Ownership semantics are mixed (`full` vs `none`); misuse in bindings can leak/free-invalid objects.
- Async discoverer/plugin-install callbacks are thread/context-sensitive; wrong main-context assumptions can cause race/hang behavior.
- External installer flow (`install-plugins`) depends on helper availability and platform/window-system details (e.g., XID).
- Deprecated methods remain present; consumers may accidentally bind to legacy behavior.
- Codec helpers parse untrusted bitstream/caps metadata; callers must validate inputs and handle `NULL`/failure returns.

### Study notes
- This chunk is partial (ends mid-signature at `codec_utils_opus_parse_caps`), so full codec-utils surface and trailing namespace items are in chunk 2.
- Follow-up review should verify:
  - remaining functions/enums in second chunk
  - any additional deprecations/version gates
  - whether generated bindings in this repo rely on deprecated symbols.
