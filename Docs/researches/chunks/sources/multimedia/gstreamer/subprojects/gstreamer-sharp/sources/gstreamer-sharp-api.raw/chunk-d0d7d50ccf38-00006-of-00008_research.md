### CHUNK: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw` (`chunk-d0d7d50ccf38-00006-of-00008`)

**Purpose**
- Raw API metadata (GObject-introspection-like XML) used to generate/shape `gstreamer-sharp` bindings.
- This chunk is protocol/media heavy: RTSP control plane (`GstRtsp`), SDP/MIKEY signaling (`GstSdp`), tag metadata (`GstTag`), and early `GstVideo` enums/interfaces.

**Important symbols/configuration**
- `GstRtsp`: `RTSPConnection`, `RTSPMessage`, `RTSPUrl`, `RTSPTransport`, `RTSPWatch`, `RTSPExtension`.
- RTSP lifecycle and I/O show legacy vs modern timeout APIs (`*` vs `*Usec`, many methods deprecated since 1.18).
- TLS/auth hooks: `RTSPConnectionAcceptCertificateFunc`, `SetAcceptCertificateFunc`, digest auth helpers.
- `GstSdp`: `SDPMessage`, `SDPMedia`, `SDPAttribute/Bandwidth/Connection`, plus MIKEY (`MIKEYMessage`, `MIKEYPayload*`) for SRTP key management.
- `GstTag`: `TagDemux`, `TagMux`, `TagXmpWriter`, large tag conversion utility surface (ID3, Vorbis, EXIF, XMP).
- `GstVideo`: extensive enum surface (formats/colorimetry/navigation/input), plus interfaces like `ColorBalance`, `Navigation`, `VideoOrientation`, `VideoOverlay`, and `VideoAggregator`.
- Version gating is embedded (`version="1.2"`, `1.18`, `1.22`, `1.28`, `1.30`), which drives conditional API availability in bindings.

**Dependencies**
- Core GLib/GObject types (`GType`, `GObject`, `GError`, `GArray`, `GList`, `GMainContext`).
- GIO/network/TLS (`GSocket`, `GCancellable`, `GTlsConnection`, `GTlsDatabase`, `GTlsInteraction`).
- GStreamer core/media types (`GstBuffer`, `GstCaps`, `GstStructure`, `GstEvent`, `GstMessage`, `GstQuery`, `GstTaskPool`, `GstAggregator`).
- Satellite libs: `gstrtsp-1.0`, `gstsdp-1.0`, `gsttag-1.0`, `gstvideo-1.0`.

**Integration role**
- Defines the managed ABI contract for C# wrappers: method signatures, ownership (`owned="true"`), out params (`pass_as="out"`), callbacks, virtuals, signals, constants, and deprecations.
- Bridges multiple plugin domains so .NET apps can do RTSP signaling, SDP negotiation, metadata parsing/writing, and video pipeline control through one binding layer.

**Risks**
- Frequent `<warning>missing glib:type-name</warning>` suggests weaker type metadata; can cause generator ambiguity or manual binding patches.
- Ownership-heavy APIs (`owned="true"` on pointers/arrays/strings) increase memory-management error risk in managed wrappers.
- API churn risk from deprecations (`GTimeVal` path vs `Usec` replacements) if wrappers expose both without guidance.
- Duplicate enum members/aliases appear (e.g., repeated `MetaMask`, `Onefield` aliases), which can create naming collisions or confusing generated enums.
- Callback/signal naming conflicts are already present (`SendEvent` renamed warnings), indicating potential event/method surface friction.

**Study notes**
- Prioritize tracing generator handling for: `owned` semantics, `array_length_param_index`, and opaque vs boxed vs struct mapping.
- Verify how version attributes are enforced in generated C# API surface.
- Audit generated RTSP and SDP bindings first; they combine async I/O, pointers, and auth/TLS complexity.
- Check enum alias normalization strategy in generated code to avoid duplicate member exposure.
