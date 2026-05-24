# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoMasteringDisplayInfoCoordinates.cs

Source group: `group-025199-1301f06ec60a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `VideoCropMeta.cs`
- **Purpose:** C# struct binding for `GstVideoCropMeta` (crop rectangle metadata attached to buffers).
- **Important symbols/config:** `Meta`, `X/Y/Width/Height`, `Zero`, `New(IntPtr)`, static `Info` via `gst_video_crop_meta_get_info()`.
- **Dependencies:** `Gst.Meta`, `Gst.MetaInfo`, `Marshal.PtrToStructure`, `gstvideo-1.0-0.dll`.
- **Integration role:** Lets managed code read crop metadata from native `Gst.Buffer` meta chains.
- **Risks/study notes:** Value-type `Equals` is straightforward here; still generated code means regen can overwrite manual fixes.

## `VideoDecoder.cs`
- **Purpose:** Full managed wrapper for `GstVideoDecoder` base class (subclassing, vfunc overrides, decoder utility APIs).
- **Important symbols/config:**  
  - Properties: `AutomaticRequestSyncPointFlags`, `AutomaticRequestSyncPoints`, `DiscardCorruptedFrames`, `MaxErrors`, `MinForceKeyUnitInterval`, `Qos`, `NeedsFormat`, `NeedsSyncPoint`, `Packetized`, `SubframeMode`, etc.  
  - Vfunc bridge pattern: `OnOpen/OnClose/OnStart/.../OnHandleFrame/...` plus `Override*` and `Internal*`.  
  - ABI descriptors: `class_abi` and `abi_info` with explicit field offset mapping.
- **Dependencies:** `Gst.Element`, `Gst.Video.VideoCodecFrame/State`, `Gst.Query`, `Gst.Event`, `Gst.Caps`, `Gst.BufferPool`, `GLib.AbiStruct`, extensive P/Invoke into `gstvideo-1.0-0.dll`.
- **Integration role:** Core extension point for writing C# decoders on top of native GStreamer decoder lifecycle and frame handling.
- **Risks/study notes:**  
  - Heavy unsafe offset-based ABI coupling; native ABI drift can break silently.  
  - Frequent marshal alloc/free per call can be hot-path overhead.  
  - Exception path escalates to `RaiseUnhandledException`, so callback failures are process-critical.

## `VideoDecoderRequestSyncPointFlags.cs`
- **Purpose:** Flags enum for decoder sync-point requests.
- **Important symbols/config:** `DiscardInput`, `CorruptOutput`; GType registration via `VideoDecoderRequestSyncPointFlagsGType`.
- **Dependencies:** `gst_video_decoder_request_sync_point_flags_get_type`.
- **Integration role:** Used by decoder property/API (`RequestSyncPoint`, auto-sync settings).
- **Risks/study notes:** Enum values are native-contract-sensitive.

## `VideoDirectionAdapter.cs`
- **Purpose:** GInterface adapter for `IVideoDirection`.
- **Important symbols/config:** `VideoDirection` property bound to `"video-direction"` (`VideoOrientationMethod`), `GetObject` adaptation helpers.
- **Dependencies:** `GLib.GInterfaceAdapter`, `GType` from `gst_video_direction_get_type`.
- **Integration role:** Allows objects implementing/consuming video-direction interface from managed side.
- **Risks/study notes:** Runtime type checks throw if handle doesn’t implement interface.

## `VideoDither.cs`
- **Purpose:** Opaque wrapper for native video dithering object.
- **Important symbols/config:** `Line(...)`/`gst_video_dither_line`, disposal via `gst_video_dither_free`.
- **Dependencies:** `GLib.Opaque`, `gstvideo-1.0-0.dll`.
- **Integration role:** Low-level per-line dithering operation from managed code.
- **Risks/study notes:** Caller manages valid pixel memory pointers (`IntPtr line`).

## `VideoDitherFlags.cs`
- **Purpose:** Dithering flags enum.
- **Important symbols/config:** `None`, `Interlaced`, `Quantize`.
- **Dependencies:** native GType getter.
- **Integration role:** Configuration bits for dither operations/constructors elsewhere.
- **Risks/study notes:** Keep aligned with native flag semantics.

## `VideoDitherMethod.cs`
- **Purpose:** Dither algorithm selection enum.
- **Important symbols/config:** `None`, `Verterr`, `FloydSteinberg`, `SierraLite`, `Bayer`.
- **Dependencies:** native GType getter.
- **Integration role:** Method selection in video conversion/dither paths.
- **Risks/study notes:** Version skew can add methods not reflected here.

## `VideoDmabufPool.cs`
- **Purpose:** Wrapper for DMA-BUF-backed `VideoBufferPool`.
- **Important symbols/config:** ctor `gst_video_dmabuf_pool_new`, `GType`, inherited ABI from `VideoBufferPool`.
- **Dependencies:** `Gst.Video.VideoBufferPool`, `ObjectManager.Initialize`.
- **Integration role:** Enables zero-copy-friendly buffer allocation in Linux/DRM pipelines.
- **Risks/study notes:** Platform-dependent behavior; availability tied to native build/features.

## `VideoEncoder.cs`
- **Purpose:** Full managed wrapper for `GstVideoEncoder` base class plus `Gst.IPreset`.
- **Important symbols/config:**  
  - Properties/APIs: `MinForceKeyUnitInterval`, `Qos`, `QosEnabled`, `SetOutputState`, `AllocateOutputFrame`, `FinishFrame`, `MergeTags`, latency APIs.  
  - Vfunc overrides: `OnOpen/Close/Start/Stop/SetFormat/HandleFrame/Reset/Finish/PrePush/...`.  
  - Preset APIs via `gstreamer-1.0-0.dll`: load/save/rename preset, metadata.
  - ABI descriptors: `class_abi`, `abi_info`.
- **Dependencies:** `Gst.Element`, `Gst.Video.VideoCodecFrame/State`, `Gst.Query/Event/Caps`, `GLib.AbiStruct`, `gstvideo` + `gstreamer` native libs.
- **Integration role:** Primary managed subclass point for implementing encoders and preset-aware codecs.
- **Risks/study notes:** Same ABI-offset/marshalling fragility as decoder; callbacks run in native pipeline threads.

## `VideoFieldOrder.cs`
- **Purpose:** Field-order enum for interlaced video metadata.
- **Important symbols/config:** `Unknown`, `TopFieldFirst`, `BottomFieldFirst`.
- **Dependencies:** native GType getter.
- **Integration role:** Used in `VideoInfo` union ABI field.
- **Risks/study notes:** Interlacing semantics must match upstream caps/metadata.

## `VideoFilter.cs`
- **Purpose:** Managed wrapper for `GstVideoFilter` (`BaseTransform` specialization).
- **Important symbols/config:** Read-only state fields (`Negotiated`, `InInfo`, `OutInfo`), vfuncs `OnSetInfo`, `OnTransformFrame`, `OnTransformFrameIp`, ABI maps.
- **Dependencies:** `Gst.Base.BaseTransform`, `VideoFrame`, `VideoInfo`, `Gst.Caps`.
- **Integration role:** Base class for format-aware frame filters in managed plugins.
- **Risks/study notes:** Unsafe field access by offset; in-place vs out-of-place transform correctness is subclass responsibility.

## `VideoFlags.cs`
- **Purpose:** Video-info/caps flags enum.
- **Important symbols/config:** `VariableFps`, `PremultipliedAlpha`.
- **Dependencies:** native GType getter.
- **Integration role:** Used by `VideoInfo.Flags`.
- **Risks/study notes:** Small set may expand with newer GStreamer.

## `VideoFormat.cs`
- **Purpose:** Pixel format enum mirror of native `GstVideoFormat`.
- **Important symbols/config:** Large exhaustive list from legacy YUV/RGB through tiled, HDR-capable, DMA/DRM formats.
- **Dependencies:** native GType getter.
- **Integration role:** Central format identifier across `VideoInfo`, encoder/decoder state, metas.
- **Risks/study notes:** High version-skew risk; missing new native formats can block negotiation in managed code.

## `VideoFormatFlags.cs`
- **Purpose:** Format capability/classification flags.
- **Important symbols/config:** `Yuv`, `Rgb`, `Gray`, `Alpha`, `Le`, `Palette`, `Complex`, `Unpack`, `Tiled`, `Subtiles`.
- **Dependencies:** native GType getter.
- **Integration role:** Exposed via `VideoFormatInfo.Flags`.
- **Risks/study notes:** Bit meaning is native-defined; do not reinterpret.

## `VideoFormatInfo.cs`
- **Purpose:** Struct mirror of detailed format description (`GstVideoFormatInfo`).
- **Important symbols/config:** component/plane geometry arrays, pack/unpack delegates, tile info, helpers `Component`, `ExtrapolateStride`.
- **Dependencies:** `VideoFormatUnpackNative`/`PackNative` wrappers, `gst_video_format_info_*`.
- **Integration role:** Drives low-level pixel addressing and conversion logic in managed consumers.
- **Risks/study notes:**  
  - `Equals` uses array `Equals` (reference equality), so logical equality is weak.  
  - Contains function pointers/delegates; misuse can break interop safety.

## `VideoFormatPack.cs`
- **Purpose:** Delegate type for pack callback signature.
- **Important symbols/config:** `VideoFormatPack(...)` args include `VideoFormatInfo`, flags, pointers, chroma site, row/width.
- **Dependencies:** `VideoPackFlags`, `VideoChromaSite`.
- **Integration role:** Managed representation of native pack function pointers.
- **Risks/study notes:** Unsafe pointer contract; must match native ABI exactly.

## `VideoFormatUnpack.cs`
- **Purpose:** Delegate type for unpack callback signature.
- **Important symbols/config:** `VideoFormatUnpack(...)` with destination/data pointers and coordinates.
- **Dependencies:** `VideoPackFlags`.
- **Integration role:** Complements `VideoFormatPack` in format conversion paths.
- **Risks/study notes:** Same pointer/ABI safety constraints.

## `VideoFrame.cs`
- **Purpose:** Struct binding for mapped video frame (`GstVideoFrame`).
- **Important symbols/config:** `Info`, `Flags`, `Buffer`, plane `Data[4]`, `MapInfo[4]`, static `Map`/`MapId`, `Unmap`, copy helpers.
- **Dependencies:** `Gst.Buffer`, `Gst.MapInfo`, `Gst.MapFlags`, `VideoInfo`.
- **Integration role:** Primary container for per-frame mapped plane access in filter/overlay/composition code.
- **Risks/study notes:**  
  - Mapping lifecycle must be explicit (`Map`/`Unmap`).  
  - `Equals` on arrays is reference-based; not deep compare.

## `VideoFrameFlags.cs`
- **Purpose:** Per-frame flags enum.
- **Important symbols/config:** interlace/field/view flags (`Interlaced`, `Tff`, `Rff`, `MultipleView`, etc.).
- **Dependencies:** native GType getter.
- **Integration role:** Used in `VideoFrame` and `VideoMeta`.
- **Risks/study notes:** Contains aliasing (`Onefield` and `BottomField` same bit); consumers must handle carefully.

## `VideoFrameMapFlags.cs`
- **Purpose:** Extra map flags for `GstVideoFrame` mapping.
- **Important symbols/config:** `NoRef`, `Last`.
- **Dependencies:** native GType getter.
- **Integration role:** Advanced map behavior control in frame access APIs.
- **Risks/study notes:** Non-obvious large bit values; combine with `Gst.MapFlags` correctly.

## `VideoGLTextureOrientation.cs`
- **Purpose:** Enum for GL texture coordinate orientation combinations.
- **Important symbols/config:** `NormalYNormal`, `NormalYFlip`, `FlipYNormal`, `FlipYFlip`.
- **Dependencies:** native GType getter.
- **Integration role:** Used by GL upload metadata.
- **Risks/study notes:** Coordinate interpretation must match downstream GL consumer.

## `VideoGLTextureType.cs`
- **Purpose:** Enum of GL texture formats for video upload.
- **Important symbols/config:** `Luminance`, `Rgb`, `Rgba`, `R`, `Rg`, etc.
- **Dependencies:** native GType getter.
- **Integration role:** Used in `VideoGLTextureUploadMeta.TextureType`.
- **Risks/study notes:** GL format support is platform/driver dependent.

## `VideoGLTextureUpload.cs`
- **Purpose:** Delegate for texture upload callback.
- **Important symbols/config:** `bool VideoGLTextureUpload(VideoGLTextureUploadMeta meta, uint texture_id)`.
- **Dependencies:** `VideoGLTextureUploadMeta`.
- **Integration role:** Managed hook for GPU texture upload from buffer meta.
- **Risks/study notes:** Must obey current GL context/thread constraints externally.

## `VideoGLTextureUploadMeta.cs`
- **Purpose:** Struct binding for GL texture upload metadata on buffers.
- **Important symbols/config:** orientation, number/type of textures, upload callback storage, `Upload(uint)`, static `Info`.
- **Dependencies:** `Gst.Meta`, texture enums, native upload meta APIs.
- **Integration role:** Connects buffer metadata to actual GL texture upload invocation.
- **Risks/study notes:** Internal pointer fields (`_upload`, `_user_data`, `_buffer`) are opaque; only use supported APIs.

## `VideoGammaMode.cs`
- **Purpose:** Gamma processing mode enum.
- **Important symbols/config:** `None`, `Remap`.
- **Dependencies:** native GType getter.
- **Integration role:** Used by components that expose gamma behavior.
- **Risks/study notes:** Minimal wrapper; behavior defined by native elements.

## `VideoHDR10Plus.cs`
- **Purpose:** Struct mirror for HDR10+ dynamic metadata payload.
- **Important symbols/config:** application/version fields, window transforms, targeted/mastering peak luminance matrices.
- **Dependencies:** `VideoColorVolumeTransformation` (elsewhere), marshaled fixed arrays.
- **Integration role:** Data carrier for HDR10+ metadata interpretation/transport.
- **Risks/study notes:** Large fixed-size arrays and struct copies are expensive; equality is shallow for arrays.

## `VideoHDRFormat.cs`
- **Purpose:** HDR format discriminator enum.
- **Important symbols/config:** `None`, `Hdr10`, `Hdr10Plus`.
- **Dependencies:** none beyond base runtime.
- **Integration role:** Used in HDR-related metadata structures.
- **Risks/study notes:** Not GType-decorated here; likely plain managed enum use.

## `VideoHDRMeta.cs`
- **Purpose:** Buffer meta wrapper for HDR payload attachment.
- **Important symbols/config:** `Format`, `Data` byte start, `Size` (`UIntPtr` bridge), static `Info`.
- **Dependencies:** `Gst.Meta`, `gst_video_hdr_meta_get_info`.
- **Integration role:** Carries HDR payload blobs with buffers through pipeline.
- **Risks/study notes:** `Data` exposed as single byte suggests raw-pointer pattern is abstracted poorly in generated binding.

## `VideoInfo.cs`
- **Purpose:** Central managed wrapper for `GstVideoInfo` (format, geometry, timing, colorimetry, layout).
- **Important symbols/config:** direct field accessors (width/height/fps/par/flags/interlace/etc), conversion/util methods (`Align`, `Convert`, `ToCaps`, `FromCaps`, `SetFormat`), constructors/init/free, detailed ABI union mapping.
- **Dependencies:** `GLib.Opaque`, `Gst.Caps`, `VideoFormatInfo`, `VideoColorimetry`, many native `gst_video_info_*` APIs.
- **Integration role:** Core type for negotiation and buffer layout across decoder/filter/encoder paths.
- **Risks/study notes:**  
  - Unsafe direct memory writes assume ABI stability.  
  - Some setters allocate unmanaged structs without explicit old-value cleanup path.  
  - Union field (`multiview_mode/flags/field_order`) needs careful interpretation.

## `VideoInfoDmaDrm.cs`
- **Purpose:** Struct binding for DMA-DRM flavored video info (`VideoInfo` + DRM FourCC/modifier).
- **Important symbols/config:** `Vinfo`, `DrmFourcc`, `DrmModifier`, creation/from-caps/to-caps/from-video-info helpers, GType, GLib.Value conversion operators.
- **Dependencies:** `Gst.Caps`, `VideoInfo`, native `gst_video_info_dma_drm_*` APIs.
- **Integration role:** Bridge for DMA-BUF/DRM-capable caps negotiation and metadata transport.
- **Risks/study notes:** Struct copy semantics with embedded pointer to `VideoInfo`; ownership/lifetime should be verified when chaining conversions.

## `VideoInterlaceMode.cs`
- **Purpose:** Interlace mode enum.
- **Important symbols/config:** `Progressive`, `Interleaved`, `Mixed`, `Fields`, `Alternate`.
- **Dependencies:** native GType getter.
- **Integration role:** Used in `VideoInfo` and encoder/decoder state APIs.
- **Risks/study notes:** Mode impacts field-order handling and downstream expectations.

## `VideoMasteringDisplayInfo.cs`
- **Purpose:** Struct for mastering-display HDR static metadata.
- **Important symbols/config:** primaries/white point/luminance, caps roundtrip (`AddToCaps`, `FromCaps`), `ToString`/`FromString`, equality/init.
- **Dependencies:** `Gst.Caps`, coordinate struct, native `gst_video_mastering_display_info_*`.
- **Integration role:** Serialize/deserialize HDR mastering metadata into caps for negotiation.
- **Risks/study notes:** Array equality is shallow; string format compatibility tied to native implementation.

## `VideoMasteringDisplayInfoCoordinates.cs`
- **Purpose:** Small coordinate struct for mastering display primaries/white point.
- **Important symbols/config:** `X`, `Y`, `Zero`, `New(IntPtr)`.
- **Dependencies:** marshalling only.
- **Integration role:** Embedded in `VideoMasteringDisplayInfo`.
- **Risks/study notes:** Plain value type; low risk.

## `VideoMatrixMode.cs`
- **Purpose:** Matrix processing mode enum.
- **Important symbols/config:** `Full`, `InputOnly`, `OutputOnly`, `None`.
- **Dependencies:** native GType getter.
- **Integration role:** Likely controls color matrix application in relevant elements.
- **Risks/study notes:** Semantic meaning depends on native element implementation.

## `VideoMeta.cs`
- **Purpose:** Struct binding for `GstVideoMeta` (per-buffer frame layout/map hooks).
- **Important symbols/config:** buffer/format/flags/planes/stride/offset/alignment, mapping helpers (`Map`, `Unmap`), plane size/height helpers, static `Info`.
- **Dependencies:** `Gst.Meta`, `Gst.Buffer`, `Gst.MapInfo`, `VideoAlignment`, native `gst_video_meta_*`.
- **Integration role:** Exposes low-level per-plane memory details and map callbacks for buffer processing.
- **Risks/study notes:**  
  - Contains internal callback pointers (`_map`, `_unmap`) opaque to managed code.  
  - Obsolete `SetAlignment` retained; prefer `SetAlignmentFull`.

## `VideoMetaTransform.cs`
- **Purpose:** Struct for meta transform context (in/out `VideoInfo`) and scale quark lookup.
- **Important symbols/config:** `InInfo`, `OutInfo`, `ScaleGetQuark()`.
- **Dependencies:** `VideoInfo`, native quark API.
- **Integration role:** Auxiliary payload for meta transform operations.
- **Risks/study notes:** Lightweight context carrier; pointer-backed fields need valid lifetimes.

## `VideoMetaTransformMatrix.cs`
- **Purpose:** Struct representing transform matrix between input/output rectangles and infos.
- **Important symbols/config:** `Init`, point/rectangle transform APIs (clipped/non-clipped), static `Quark`, `Matrix[9]`.
- **Dependencies:** `VideoInfo`, `VideoRectangle`, native `gst_video_meta_transform_matrix_*`.
- **Integration role:** Geometry conversion helper for transformed video metadata propagation.
- **Risks/study notes:** Mutable struct with unmanaged roundtrips on each call; performance and correctness depend on consistent rectangle structs.

## `VideoMultiviewFlags.cs`
- **Purpose:** Flags for stereoscopic/multiview interpretation.
- **Important symbols/config:** view order/flip/flop, `HalfAspect`, `MixedMono`.
- **Dependencies:** native GType getter.
- **Integration role:** Used with multiview mode in caps/video info.
- **Risks/study notes:** Bitwise combinations can be non-trivial; ensure downstream agreement.

## `VideoMultiviewFlagsSet.cs`
- **Purpose:** Typed `Gst.FlagSet` wrapper for multiview flags.
- **Important symbols/config:** `GType` via `gst_video_multiview_flagset_get_type`, inherited `FlagSet` ABI.
- **Dependencies:** `Gst.FlagSet`.
- **Integration role:** Boxed/masked transport of multiview flag sets in properties/caps contexts.
- **Risks/study notes:** Thin wrapper; behavior inherited from base `FlagSet`.

## `VideoMultiviewFramePacking.cs`
- **Purpose:** Enum for multiview frame packing schemes.
- **Important symbols/config:** mono/left/right, side-by-side/top-bottom/interleaved/checkerboard.
- **Dependencies:** native GType getter.
- **Integration role:** Legacy/alternate representation for stereoscopic packing.
- **Risks/study notes:** Overlaps conceptually with `VideoMultiviewMode`; callers should choose correct API domain.

## `VideoMultiviewMode.cs`
- **Purpose:** Main enum for multiview layout/mode signaling.
- **Important symbols/config:** includes packed modes plus `FrameByFrame`, `MultiviewFrameByFrame`, `Separated`.
- **Dependencies:** native GType getter.
- **Integration role:** Stored in `VideoInfo` ABI union and caps semantics.
- **Risks/study notes:** `None = -1` sentinel must be handled explicitly in managed code.

## `VideoOrientationAdapter.cs`
- **Purpose:** GInterface adapter for `IVideoOrientation` with full native vtable hookup.
- **Important symbols/config:** callback delegates for get/set hflip/vflip/hcenter/vcenter, `FromTag`, per-property get/set helpers.
- **Dependencies:** `GLib.GInterfaceAdapter`, `IVideoOrientationImplementor`, native `gst_video_orientation_*`.
- **Integration role:** Bridges orientation-capable elements between managed implementations and native interface calls.
- **Risks/study notes:** Interface init uses `class_offset = 2 * IntPtr.Size`; ABI/layout assumptions are critical.

## `VideoOrientationMethod.cs`
- **Purpose:** Enum for orientation transforms.
- **Important symbols/config:** rotations, flips, diagonals, `Auto`, `Custom`.
- **Dependencies:** native GType getter.
- **Integration role:** Used by direction/orientation interfaces and tags.
- **Risks/study notes:** Names like `_90r`/`_180` are generated identifiers; API consumers may need wrappers for readability.

## `VideoOverlayAdapter.cs`
- **Purpose:** GInterface adapter for `IVideoOverlay` (window handle and render region control).
- **Important symbols/config:** vtable callbacks (`Expose`, `HandleEvents`, `SetRenderRectangle`, `SetWindowHandle`), helper APIs (`PrepareWindowHandle`, `GotWindowHandle`, `SetProperty`).
- **Dependencies:** `GLib.GInterfaceAdapter`, `IVideoOverlayImplementor`, native `gst_video_overlay_*`.
- **Integration role:** Connects managed UI/windowing hosts to native video sink overlay interface.
- **Risks/study notes:** Handle management is platform/window-system specific; wrong window handle type causes runtime failures outside this wrapper.

## `VideoOverlayComposition.cs`
- **Purpose:** Wrapper around `GstVideoOverlayComposition` miniobject for subtitle/overlay rectangles.
- **Important symbols/config:** `AddRectangle`, `Blend(VideoFrame)`, `GetRectangle`, `Seqnum`, `MakeWritable`, `NRectangles`, ctor from rectangle.
- **Dependencies:** `Gst.MiniObject`, `VideoOverlayRectangle`, `VideoFrame`.
- **Integration role:** Builds/blends overlay compositions into video frames in pipeline.
- **Risks/study notes:** `Blend` marshals `VideoFrame` by value; ensure mapped frame validity and writability before blending.

