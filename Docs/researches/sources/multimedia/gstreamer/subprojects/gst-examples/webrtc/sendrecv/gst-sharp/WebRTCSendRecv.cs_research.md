# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-sharp/WebRTCSendRecv.cs

Source group: `group-024088-f44bbb2096ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-sharp/WebRTCSendRecv.cs`

**Purpose**
- C# GStreamer WebRTC send/receive demo client: connects to a signaling server over WebSocket, negotiates SDP/ICE, sends local test A/V, and plays incoming remote streams.

**Important symbols / configuration**
- `WebRtcClient`: core lifecycle (`Connect()`, `Run()`, `Dispose()`).
- `PIPELINE_DESC`: `webrtcbin name=sendrecv` plus `videotestsrc` (VP8 payload 97) and `audiotestsrc` (Opus payload 96).
- Signaling protocol handling in `OnMessage`: expects `"HELLO"`, `"SESSION_OK"`, `"ERROR..."`, otherwise JSON SDP/ICE.
- WebRTC signal handlers:
  - `on-negotiation-needed` -> `create-offer` -> `set-local-description` -> send SDP offer JSON.
  - `on-ice-candidate` -> send ICE JSON.
  - incoming media via `pad-added` -> `decodebin` -> auto sinks.
- Entry point `WebRtcSendRcv.Main`: requires `peerId`, optional server URL, random local ID.

**Dependencies**
- `Gst`, `Gst.WebRTC`, `Gst.Sdp`, `GLib`.
- `WebSocketSharp` for signaling transport.
- `Newtonsoft.Json` for SDP/ICE JSON encode/decode.

**Integration role**
- Serves as the gst-sharp equivalent of the WebRTC sendrecv example, integrating GStreamer media graph + signaling to interoperate with the demo signaling server.

**Risks**
- TLS validation bypass: `validatCert(...) => true` (MITM/security risk).
- Uses `dynamic` JSON parsing; schema errors become runtime failures.
- Minimal protocol validation (`sdp.type` must be `"answer"` only); unexpected server behavior can throw.
- Potential pipeline linking fragility (`webrtc.Link(decodebin)` and dynamic pad handling assumptions).

**Study notes**
- Good reference for GLib signal wiring in C# (`Connect`, `Emit`, `Promise` usage).
- Demonstrates full local-offer / remote-answer flow and incremental ICE exchange in gst-sharp.

---

### `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-sharp/meson.build`

**Purpose**
- Meson build script for compiling `WebRTCSendRecv.cs` and resolving C# dependencies via a helper script.

**Important symbols / configuration**
- Project: `project('gstreamer-sharp', ['cs'])`, `gstreamer_version = '1.14.0'`.
- External NuGet packages loop:
  - `Newtonsoft.Json:11.0.2`
  - `WebSocketSharp:1.0.3-rc11`
- Runs `nuget.py get ...` and converts returned `-r:` link args into Meson `declare_dependency`.
- Adds `dependency('gstreamer-sharp-1.0', fallback: ['gstreamer-sharp', 'gst_sharp_dep'])`.
- Builds executable: `executable('WebRTCSendRecv', 'WebRTCSendRecv.cs', cs_args: ['-unsafe'], ...)`.
- Emits run hint with `MONO_PATH`.

**Dependencies**
- `nuget.py` script, `nuget` CLI availability (indirectly).
- Meson C# support + `gstreamer-sharp-1.0`.

**Integration role**
- Bridge between Meson and .NET package resolution for gst-sharp example binaries.

**Risks**
- Commented issue: duplicated `--builddir` argument (`FIXME`) may be confusing/fragile.
- Hard-pinned old package versions and `net45` target can limit compatibility.
- `MONO_PATH` assembly resolution is environment-sensitive.

**Study notes**
- Shows a pragmatic pattern for consuming NuGet assets in Meson without native NuGet integration.

---

### `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-sharp/nuget.py`

**Purpose**
- Utility script with two modes:
  - **Pack mode** (`Nugetifier`): generate `.nuspec`/`.targets` and call `nuget pack`.
  - **Get mode** (`NugetDownloader` via `get` arg): download/extract NuGet package and print compiler reference flags.

**Important symbols / configuration**
- `NUSPEC_TEMPLATE`, `TARGETS_TEMPLATE`: XML templates for package metadata and MSBuild config-copy target.
- `Nugetifier.cleanup_args()`: initializes directory layout (`lib/net45`, `build/net45`) and defaults.
- `NugetDownloader.run()`:
  - Fetches from `https://www.nuget.org/api/v2/package/{name}/{version}`.
  - Caches link flags in `.../linkline`.
  - Extracts `lib/<csharp_version>` or fallback `lib`, plus `build/<csharp_version>`.
  - Emits `-r:<relative_dll_path>` list for Meson consumption.
  - Moves `.dll.config` files next to DLLs.

**Dependencies**
- Python stdlib: `argparse`, `urllib.request`, `zipfile`, `subprocess`, etc.
- External `nuget` CLI for pack mode.
- Network access for get mode.

**Integration role**
- Critical glue used by `meson.build` to vendor C# binary dependencies and surface compile-time link args.

**Risks**
- No checksum/signature verification of downloaded artifacts.
- Uses legacy NuGet v2 API endpoint and old framework conventions (`net45`).
- Archive scanning picks first matching lib path; package layout variance may cause missing refs.
- File operations (`os.rename`) can fail across filesystems or on conflicts.

**Study notes**
- Useful example of “Meson-compatible NuGet resolver” pattern: cache link line, keep build reproducible-ish within a build root.

