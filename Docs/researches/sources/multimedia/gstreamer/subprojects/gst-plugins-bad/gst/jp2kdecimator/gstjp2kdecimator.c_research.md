# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/jp2kdecimator/gstjp2kdecimator.c

Source group: `group-024465-ffe6a49a1d53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/jp2kdecimator/gstjp2kdecimator.c`

- **Purpose**: Implements `jp2kdecimator` GStreamer element (`image/x-jpc` in/out) that drops JPEG2000 codestream detail (layers/resolution levels) without full re-encode.
- **Key symbols/config**:
  - Properties: `max-layers` (`0` = keep all), `max-decomposition-levels` (`-1` = keep all).
  - Core path: `gst_jp2k_decimator_sink_chain()` → `gst_jp2k_decimator_decimate_jpc()` → `parse_main_header()` / `decimate_main_header()` / `write_main_header()`.
  - Fast passthrough when both limits are “keep all”.
- **Dependencies**: GStreamer core (`GstElement`, pads, buffer metadata copy), `gstbytereader`/`gstbytewriter`, internal codestream logic in `jp2kcodestream.*`.
- **Integration role**: Glue layer between pipeline buffers and codestream parser/rewriter; owns plugin registration and pad behavior (`GST_PAD_SET_PROXY_CAPS`, allocation proxy on sink).
- **Risks**:
  - Safety depends on parser correctness; malformed codestreams can trigger parse errors and hard flow failure.
  - Buffer writer initialized at input size; assumes decimated output won’t exceed available writer growth behavior.
- **Study notes**: Good entry point for runtime behavior and property semantics; actual JPEG2000 marker/packet handling is delegated entirely to `jp2kcodestream.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/jp2kdecimator/gstjp2kdecimator.h`

- **Purpose**: Public/private type declarations for the element instance/class and register/get-type API.
- **Key symbols/config**:
  - `GstJP2kDecimator` fields: `sinkpad`, `srcpad`, `max_layers`, `max_decomposition_levels`.
  - Type macros for casting/type checks and `GST_ELEMENT_REGISTER_DECLARE(jp2kdecimator)`.
- **Dependencies**: `gst/gst.h` and GObject type system macros.
- **Integration role**: Contract between plugin entry file and codestream helper module (`jp2kcodestream.h` includes this type).
- **Risks**:
  - Macro bug: `GST_IS_JP2K_DECIMATOR_CLASS(obj)` references `klass` instead of `obj`; type-check macro is wrong and can break/compile-warn if used.
- **Study notes**: Minimal state container; all heavy data structures are in codestream header.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/jp2kdecimator/jp2kcodestream.c`

- **Purpose**: Parses JPEG2000 codestream markers/tiles/packets, mutates packet payload presence for decimation, and writes a reconstructed codestream.
- **Important symbols/configuration**:
  - Marker constants (`SOC/SOT/SOD/EOC`, `SIZ/COD/...`).
  - `PacketIterator` progression implementations: LRCP/RLCP/RPCL/PCRL/CPRL.
  - Parse/write/reset triplets for major structures: `SIZ`, `COD`, `PLT`, tiles, main header.
  - `decimate_main_header()` is policy application: packets beyond configured layers/resolutions become placeholder packets (`data=NULL`, `length=1`), and PLT/SOT sizes are recomputed.
- **Dependencies**: GLib containers (`GList`, `GArray`), GStreamer byte reader/writer primitives, element fields from `GstJP2kDecimator`.
- **Integration role**: Core algorithmic engine used per buffer by the element; determines compatibility and failure modes.
- **Risks**:
  - **Critical memory bug** in `parse_cod()`: allocates `cod->PPx` but writes `cod->PPy[i]` without allocating `PPy`.
  - `parse_packets()` SOD check appears logically wrong (`if (!get_uint16_be(...) && marker != MARKER_SOD)`), likely should reject when marker is not SOD even if read succeeds.
  - Many JPEG2000 features explicitly unsupported (`COC/POC/RGN/PPT/TLM/PLM/PPM`, multiple PLT/tile parts): valid files using these fail hard.
  - Packet boundary inference without PLT relies on SOP scanning; streams lacking both PLT and SOP are rejected.
  - Decimation is syntactic packet truncation, not semantic re-encode; output validity depends on decoder tolerance to zeroed packet bodies.
- **Study notes**:
  - This file is the main maintenance hotspot.
  - Verify with corpus tests covering all progression orders and malformed marker lengths.
  - Prioritize fixing `PPy` allocation and SOD condition before trusting in hostile input scenarios.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/jp2kdecimator/jp2kcodestream.h`

- **Purpose**: Data model for parsed JPEG2000 codestream and exported helper APIs.
- **Key symbols/config**:
  - Structural types: `Packet`, `Buffer`, `ImageSize`, `CodingStyleDefault`, `StartOfTile`, `PacketLengthTilePart`, `Tile`, `MainHeader`.
  - Progression enum `ProgressionOrder`.
  - `PacketIterator` state/cache fields used by progression traversal.
  - Exported functions: parse/size/reset/write/decimate main header.
- **Dependencies**: GStreamer base byte/bit readers, byte writer, GLib/GStreamer types, element type header.
- **Integration role**: Shared schema between parser/writer logic and plugin wrapper.
- **Risks**:
  - Raw pointer-heavy ownership model (`const guint8 *` slices plus separately heap-allocated container nodes) is error-prone if reset paths diverge.
  - API exposes mutable deep structure; callers must follow strict parse→decimate→write→reset lifecycle.
- **Study notes**: Read this first to understand object graph and memory ownership expectations in `jp2kcodestream.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/jp2kdecimator/meson.build`

- **Purpose**: Build integration for the `jp2kdecimator` plugin module.
- **Key symbols/config**:
  - Sources: `gstjp2kdecimator.c`, `jp2kcodestream.c`.
  - Option gate: `get_option('jp2kdecimator').disabled()` short-circuits subdir.
  - Plugin registration in `plugin_sources` for docs/metadata and `plugins += [gstjp2kdecimator]`.
- **Dependencies**: `gstbase_dep`, shared plugin args/include dirs (`gst_plugins_bad_args`, `configinc`), install to `plugins_install_dir`.
- **Integration role**: Wires this code into gst-plugins-bad build/install pipeline as `library('gstjp2kdecimator', ...)`.
- **Risks**:
  - No file-specific test/build guards here; correctness relies on broader project CI and runtime plugin tests.
- **Study notes**: Straightforward Meson stanza; feature exposure is controlled entirely by the `jp2kdecimator` option.

