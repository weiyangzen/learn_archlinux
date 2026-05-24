## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml` (CHUNK `00006/00008`)

### Purpose
This chunk is generated API metadata for gstreamer-sharp bindings, mapping native GStreamer C APIs to .NET-facing types/signatures. It mainly covers `Gst.Rtsp`, `Gst.Sdp`, `Gst.Tags`, and early `Gst.Video`.

### Important symbols/configuration in this chunk
- RTSP protocol surface:
  - Enums: `RTSPHeaderField`, `RTSPStatusCode`, `RTSPMethod` (flags), `RTSPLowerTrans` (flags), `RTSPResult`, etc.
  - Core types: `RTSPConnection`, `RTSPMessage`, `RTSPTransport`, `RTSPUrl`, `RTSPWatch`, `RTSPExtension`.
  - Utility/global wrappers (`GstRtspGlobal`) duplicate many static/constructor-like native calls.
- SDP/MIKEY surface:
  - MIKEY enums and payload/message structs (`MIKEYMessage`, `MIKEYPayload*`).
  - SDP builders/parsers (`SDPMedia`, `SDPMessage`, `SDPAttribute`, `SDPConnection`, etc.).
  - Constants namespace (`MIKEY_VERSION`, SDP bandwidth type literals).
- Tags surface:
  - `TagDemux`, `TagMux`, `TagXmpWriter`, tag constants and license/image enums.
- Video surface (partial):
  - Very large enum/flag coverage (`VideoFormat`, color/transfer/interlace/multiview/navigation enums).
  - Interfaces: `Navigation`, `VideoOverlay`, `VideoOrientation`, `ColorBalance`.
  - `VideoAggregator` starts here; chunk ends mid-definition (`VideoAggregatorConvertPadClass` truncated).

Metadata patterns relevant to binding behavior:
- `version`, `deprecated`, `deprecated-version`
- ownership/marshalling annotations: `owned="true"`, `pass_as="out"`, array metadata
- hidden/shared methods and constructors
- many `<warning>missing glib:type-name</warning>` markers

### Dependencies
- Heavy dependency on GLib/GObject/GIO (`GType`, `GError`, `GSocket`, `GTls*`, `GCancellable`, `GMainContext`).
- GStreamer core/media types (`GstBuffer`, `GstCaps`, `GstStructure`, `GstEvent`, `GstMessage`, `GstQuery`, `GstMiniObject`).
- RTSP/SDP/Tag/Video subsystem C APIs exported from corresponding `*.dll` namespaces.

### Integration role
This file is authoritative input for generated C# interop signatures. It defines:
- what becomes enums/flags/interfaces/classes/boxed types,
- method availability by GStreamer version,
- deprecation migration path (notably RTSP `GTimeVal*` -> `*_usec` APIs),
- memory ownership contracts used by managed wrappers.

### Risks and sharp edges
- Frequent `missing glib:type-name` warnings indicate weaker introspection fidelity; likely marshalling/manual wrapper edge cases.
- Naming normalization artifacts (`RTSPVersion` members like `_110`, `_111`, `_220`) can reduce API clarity.
- Duplicate entry points (type methods plus `Global` wrappers) may cause confusion in higher-level API design.
- Ownership-sensitive APIs (`Take*`, `Steal*`, out double/triple pointers, arrays) are leak/double-free prone if wrapper logic is wrong.
- Aliased/overlapping flag values (`TopField`/`BottomField` patterns) require careful semantic handling.
- Chunk is partial; some class/interface definitions are incomplete at boundary.

### Study notes
- Prioritize reviewing generator handling for:
  - `owned/pass_as` rules,
  - hidden methods,
  - deprecated replacements,
  - array length/index metadata.
- For RTSP and SDP, map which methods are safe/high-level vs low-level ownership-heavy.
- For `Gst.Video`, use this as enum/flags reference but confirm final class completeness in next chunk due to truncation.
