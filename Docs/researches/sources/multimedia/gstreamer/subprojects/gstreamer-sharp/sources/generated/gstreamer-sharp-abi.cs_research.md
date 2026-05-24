# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-abi.cs

Source group: `group-025175-432bf9943f11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-abi.cs`

**Purpose**
- Auto-generated ABI probe program for gstreamer-sharp.
- `Main()` prints `sizeof(...)` and field offsets for many GStreamer/GstSharp wrapper structs/classes, likely for ABI validation against native layouts.

**Important symbols/configuration**
- Namespace/class: `AbiTester.___Gst`.
- Entry point: `public static void Main(string[] args)`.
- Core mechanisms:
  - `Type.class_abi.Size` for class struct size.
  - `Type.abi_info.Size` for instance struct size.
  - `.GetFieldOffset("field")` for per-field ABI offsets.
- Broad coverage across namespaces: `Gst`, `Gst.Video`, `Gst.Sdp`, `Gst.Tags`, `Gst.Rtsp`, `Gst.PbUtils`, `Gst.Net`, `Gst.FFT`, `Gst.Controller`, `Gst.Base`, `Gst.Audio`, `Gst.App`, plus `Gst.WebRTC` and `Gst.RtspServer` types.

**Dependencies**
- Depends on generated GstSharp binding types exposing `abi_info`/`class_abi`.
- Depends on .NET runtime (`System.Console`) and referenced GStreamer Sharp assemblies/modules.

**Integration role**
- Acts as a generated verification artifact in binding-generation workflow.
- Useful for CI/manual checks to detect ABI drift between managed bindings and native GStreamer C ABI.

**Risks**
- File is generated; manual edits are explicitly non-persistent.
- Very large static print list: fragile if symbol names change in upstream generator/templates.
- Runtime failure risk if any referenced type/module is absent in build/runtime environment.

**Study notes**
- Treat as output artifact, not hand-maintained source.
- Best read as “ABI expectations snapshot” of generated bindings at generation time.
- For behavior changes, inspect generator inputs/templates rather than this file.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/meson.build`

**Purpose**
- Build-generation manifest and regeneration target for gstreamer-sharp generated C# sources.
- Declares the full `generated_sources` list and wiring to run code generation.

**Important symbols/configuration**
- `generated_sources = [...]`: authoritative file list for generated wrappers/callback delegates/enums across Gst modules.
- `run_target('update_gstreamer_code', command: [...])`:
  - Invokes `generate_api` with raw API, fixups, metadata, codegen tool, includes, ABI settings, output dir, and explicit file list.
  - Key ABI-related flags:
    - `--abi-includes`, `--abi-cs-usings`.
- `gst_generate_files = files(generated_sources)`: converts source names to Meson file objects.
- ABI source declarations:
  - `c_abi = files('gstreamer-sharp-abi.c')`
  - `cs_abi = files('gstreamer-sharp-abi.cs')`
- API include wiring:
  - `gst_api_includes = join_paths(..., 'gstreamer-sharp-api.xml')`
  - `gapis = [gst_api_includes]`, `gapis_deps = []`.

**Dependencies**
- Relies on Meson and external variables/tools defined elsewhere in parent build context:
  - `generate_api`, `raw_api_fname`, `gapi_fixup`, `metadata`, `gapi_codegen`,
  - `glib_api_includes`, `gio_api_includes`, `abi_includes`.
- Depends on generator scripts that consume XML API + metadata.

**Integration role**
- Central coordination point between API metadata and emitted `.cs` bindings.
- Ensures ABI probe files and generated wrapper set stay in sync with codegen inputs.

**Risks**
- Manifest drift risk: missing/new files require manual list maintenance unless generator emits list automatically.
- High coupling to upstream variable names/toolchain setup in outer Meson files.
- Regeneration can overwrite local edits in generated tree.

**Study notes**
- For binding additions/removals, this file is the first place to verify source inclusion.
- `run_target` is likely the canonical developer command to refresh generated C# bindings.
- Investigate parent `meson.build` for definitions of generator tool paths/options when debugging regeneration failures.

