# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/ZCamLiveStream.h

Source group: `group-024522-2760ea448631`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/VideoStitch.h`

- **Purpose**: Declares the public AMF Video Stitch component contract (`AMFVideoStitch`) via property keys, enum values, and target DLL name macros; no implementation logic.
- **Important symbols/configuration**:
  - Component ID: `AMFVideoStitch`.
  - Core static properties: `OutputFormat`, `MemoryType`, `OutputSize`, `InputCount`.
  - Per-camera geometry: pitch/yaw/roll, XYZ offsets, HFOV, scale.
  - Lens/correction controls: `LensK1/K2/K3`, `LensOffX/Y`, `Crop`, `LensMode`.
  - Output/view controls: `OutputMode` (preview/equirectangular/cubemap), `CombinedSource`, `Wire`, `AngleX/Y/Z`, `ColorBalance`.
  - Compute backend selection: `ComputeDevice` (`DX11`, `COMPUTE_FOR_DX11`, `OPENCL` values implied by comment).
  - Enums: `AMF_VIDEO_STITCH_LENS_ENUM`, `AMF_VIDEO_STITCH_OUTPUT_MODE_ENUM`, `AMF_VIDEO_STITCH_AUDIO_MODE_ENUM`.
  - Platform DLL selection: `STITCH_DLL_NAME` is `amf-stitch-64.dll` on `_M_AMD64`, else `amf-stitch-32.dll`.
- **Dependencies**:
  - Includes `public/include/components/Component.h`.
  - Relies on AMF core types and constants referenced in comments (`AMFSize`, `AMFRect`, `AMF_MEMORY_*`, `AMF_SURFACE_*`, integer typedefs).
- **Integration role**:
  - Acts as ABI/API boundary for host code (e.g., AMF/GStreamer integration) to set/get stitch properties by string key.
  - Enables runtime parameterization of multi-camera 360 stitching and output projection mode.
- **Risks/footguns**:
  - Strongly string-keyed API: typos or wrong value type fail at runtime.
  - Units are mixed and easy to misuse (angles in radians, offsets/crop in pixels).
  - Comments state only `DX11` memory support “for now,” while compute property lists more backends; capability mismatch may occur by platform/build.
  - View rotation properties are delta-style and auto-reset in `SetProperty()` (per comment), which can surprise callers expecting persistent absolute values.
- **Study notes**:
  - Treat this file as configuration schema documentation, not behavior.
  - Cross-check actual supported properties/backend combinations in the corresponding component implementation or AMF runtime docs before relying on comments alone.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/components/ZCamLiveStream.h`

- **Purpose**: Declares property keys, mode enums, and factory entry point for a ZCam live-stream AMF component.
- **Important symbols/configuration**:
  - Stream/capture knobs: `StreamCount`, `FrameSize`, `FrameRate`, `BitRate`, `ActiveCamera`, `FrameCount`.
  - Codec/mode controls: `CodecID`, `VideoMode`, `AudioMode`, `LowLatency`.
  - Default multi-camera IP keys: `ZCamIP_00..03` with documented defaults `10.98.32.1..4`.
  - Enums:
    - `CAMLIVE_MODE_ENUM`: fixed presets (1080p/2K7/3392x2544 + Ricoh ThetaS/ThetaV + invalid).
    - `CAM_AUDIO_MODE_ENUM`: none/silent/camera (camera capture marked unsupported).
  - Factory export: `AMFCreateComponentZCamLiveStream(amf::AMFContext*, amf::AMFComponentEx**)`.
- **Dependencies**:
  - Implicit AMF SDK dependency for `AMF_RESULT`, calling convention macros, namespace `amf`, and component interfaces.
  - No local include here; expects prior AMF headers in translation unit/include chain.
- **Integration role**:
  - Defines control plane for ingesting multiple camera network streams into AMF pipeline components.
  - Provides C-linkage factory symbol for dynamic component creation/loading.
- **Risks/footguns**:
  - Header assumes AMF type declarations are already visible; include-order fragility is possible.
  - Several enum comments appear inconsistent (multiple entries labeled `24FPS`), so comments may be stale.
  - Fixed IP-key pattern suggests tightly scoped default topology (4 cameras); scaling beyond that likely requires extra handling.
  - `AudioMode` includes an unsupported path (“capture from camera”), so feature probing is needed at runtime.
- **Study notes**:
  - Validate real mode-to-resolution/FPS mapping from implementation or device docs before hard-coding UI/options.
  - Confirm how this component is loaded (static link vs dynamic factory lookup) in the surrounding AMF/GStreamer bridge.

