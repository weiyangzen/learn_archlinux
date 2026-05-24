# Research: sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoSEIUserDataUnregisteredMeta.cs

Source group: `group-025200-9aeb1dc904fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/Gst.Video/VideoOverlayCompositionMeta.cs`
- **Purpose:** Managed struct wrapper for `GstVideoOverlayCompositionMeta` buffer metadata.
- **Important symbols/config:** `Meta`, private `_overlay`, `Overlay` property, static `Info` via `gst_video_overlay_composition_meta_get_info()`.
- **Dependencies:** `Gst.Meta`, `Gst.Video.VideoOverlayComposition`, `GLib.Opaque`, `Marshal`.
- **Integration role:** Lets C# code read overlay-composition meta attached to `Gst.Buffer`.
- **Risks:** `Equals`/`GetHashCode` call `Overlay.Equals`/`Overlay.GetHashCode` without null guard; pointer ownership semantics depend on `GetOpaque(..., false)`.
- **Study notes:** Treat as ABI mirror only; avoid manual edits (generated).

### `.../VideoOverlayFormatFlags.cs`
- **Purpose:** Overlay pixel-format behavior flags.
- **Important symbols/config:** `None`, `PremultipliedAlpha`, `GlobalAlpha`; GLib GType bridge.
- **Dependencies:** `gst_video_overlay_format_flags_get_type()`.
- **Integration role:** Used by overlay rectangle pixel extraction/scaling APIs.
- **Risks:** No validation at managed side; invalid bit combos pass through.
- **Study notes:** Check native docs for exact flag semantics per conversion path.

### `.../VideoOverlayProperties.cs`
- **Purpose:** Opaque handle wrapper for overlay properties.
- **Important symbols/config:** Inherits `GLib.Opaque`; empty ABI field list.
- **Dependencies:** `GLib.Opaque`, `GLib.AbiStruct`.
- **Integration role:** Type placeholder so APIs can carry this native type.
- **Risks:** No managed members; all behavior is external/native.
- **Study notes:** If functionality is needed, look for APIs in other generated files.

### `.../VideoOverlayRectangle.cs`
- **Purpose:** Managed `GstVideoOverlayRectangle` mini-object wrapper.
- **Important symbols/config:** `Copy()`, `Flags`, `GlobalAlpha`, `GetPixels*`/`GetPixelsUnscaled*`, render rectangle getters/setters, `Seqnum`, constructor from raw pixels.
- **Dependencies:** `Gst.MiniObject`, `Gst.Buffer`, `VideoOverlayFormatFlags`, `gstvideo-1.0-0.dll`.
- **Integration role:** Core unit for subtitle/OSD overlay regions and pixel payload access.
- **Risks:** Raw pointer/memory lifetime handling is manual; alpha range not validated; return ownership of buffers is implicit (`GetOpaque(..., false)`).
- **Study notes:** Verify native refcount contract before retaining returned `Gst.Buffer`s.

### `.../VideoPackFlags.cs`
- **Purpose:** Flags controlling video packing behavior.
- **Important symbols/config:** `TruncateRange`, `Interlaced`.
- **Dependencies:** GType getter for enum registration.
- **Integration role:** Passed to packing/unpacking routines elsewhere in bindings.
- **Risks:** Thin pass-through; misuse only detected native side.
- **Study notes:** Pair with pack API callsites for practical meaning.

### `.../VideoPrimariesMode.cs`
- **Purpose:** Enum for video primaries handling mode.
- **Important symbols/config:** `None`, `MergeOnly`, `Fast`.
- **Dependencies:** `gst_video_primaries_mode_get_type()`.
- **Integration role:** Configuration token for color metadata processing paths.
- **Risks:** No managed constraints.
- **Study notes:** Confirm native behavior differences between `MergeOnly` and `Fast`.

### `.../VideoRectangle.cs`
- **Purpose:** Simple value struct for rectangle geometry.
- **Important symbols/config:** `X`, `Y`, `W`, `H`; `New(IntPtr)`.
- **Dependencies:** `Marshal.PtrToStructure`.
- **Integration role:** Shared geometry type (e.g., sink centering helper).
- **Risks:** No dimension validation (negative/zero values possible).
- **Study notes:** Use as raw transport struct, not a validated geometry model.

### `.../VideoRegionOfInterestMeta.cs`
- **Purpose:** Wrapper for ROI metadata attached to buffers.
- **Important symbols/config:** ROI identity/parent/box fields, `AddParam`, `GetParam`, static `Info`.
- **Dependencies:** `Gst.Meta`, `Gst.Structure`, GLib marshalling helpers.
- **Integration role:** Carries detection/tracking regions plus auxiliary named params.
- **Risks:** Per-call heap alloc/free + struct copy; `_parms` remains opaque; ownership of returned `Gst.Structure` is implicit.
- **Study notes:** Review native ROI-param lifetime rules before caching structures.

### `.../VideoResampler.cs`
- **Purpose:** Low-level resampler state/config wrapper.
- **Important symbols/config:** `InSize`, `OutSize`, `MaxTaps`, `NPhases`, pointer fields; `Init(...)`, `Clear()`.
- **Dependencies:** `VideoResamplerMethod`, `VideoResamplerFlags`, optional `Gst.Structure` options.
- **Integration role:** Backing state for scaling/filtering operations.
- **Risks:** Stateful native memory represented by value-type struct; lifecycle correctness depends on explicit `Clear`.
- **Study notes:** Treat as mutable native state blob; avoid accidental copies.

### `.../VideoResamplerFlags.cs`
- **Purpose:** Resampler options.
- **Important symbols/config:** `HalfTaps`.
- **Dependencies:** GType getter.
- **Integration role:** Modulates filter kernel behavior during init.
- **Risks:** Minimal managed safeguards.
- **Study notes:** Check native docs for quality/perf implications of `HalfTaps`.

### `.../VideoResamplerMethod.cs`
- **Purpose:** Resampling algorithm selection enum.
- **Important symbols/config:** `Nearest`, `Linear`, `Cubic`, `Sinc`, `Lanczos`.
- **Dependencies:** GType getter.
- **Integration role:** Passed into `VideoResampler.Init`.
- **Risks:** None in wrapper; algorithm costs differ significantly native-side.
- **Study notes:** Benchmark method choice in real pipelines.

### `.../VideoSEIUserDataUnregisteredMeta.cs`
- **Purpose:** Wrapper for unregistered SEI user-data metadata.
- **Important symbols/config:** `Uuid[16]`, `Data`, `Size` (`UIntPtr` backing), static `Info`.
- **Dependencies:** `Gst.Meta`, marshalling attributes.
- **Integration role:** Exposes SEI payload metadata from encoded video streams.
- **Risks:** `Data` as single `byte` with separate `Size` suggests payload access may be limited/awkward in this binding; pointer-level layout should be verified.
- **Study notes:** Validate against native header before relying on full payload extraction.

### `.../VideoScaler.cs`
- **Purpose:** Opaque wrapper for scaler instance operations.
- **Important symbols/config:** `TwoD`, `Horizontal`, `Vertical`, `MaxTaps`, custom unmanaged free hook.
- **Dependencies:** `VideoFormat`, native scaler/resampler functions.
- **Integration role:** Executes actual scaling passes over raw planes.
- **Risks:** Raw `IntPtr` buffers/strides are unmanaged-unsafe; overloads with zero pointers are easy to misuse.
- **Study notes:** Ensure source/dest buffers are pinned and stride-correct.

### `.../VideoScalerFlags.cs`
- **Purpose:** Flags for scaler configuration.
- **Important symbols/config:** `Interlaced`.
- **Dependencies:** GType getter.
- **Integration role:** Used in scaler setup paths.
- **Risks:** None in wrapper.
- **Study notes:** Confirm interaction with field order/interlaced content handling.

### `.../VideoSink.cs`
- **Purpose:** Managed subclassable wrapper for `GstVideoSink`.
- **Important symbols/config:** Property `ShowPrerollFrame`; raw struct fields `Width`/`Height`; virtual hooks `OnShowFrame`, `OnSetInfo`; ABI/class ABI descriptors; static `CenterRect` (obsolete).
- **Dependencies:** `Gst.Base.BaseSink`, `Gst.Buffer`, `Gst.Caps`, `VideoInfo`, GLib object/type internals.
- **Integration role:** Main extension point for implementing custom video sinks in C#.
- **Risks:** Heavy unsafe ABI offset logic is version-fragile; callback bridge depends on correct class vfunc offsets; exceptions in callbacks escalate to unhandled exception manager.
- **Study notes:** High-priority file for compatibility audits when upgrading GStreamer/ABI.

### `.../VideoTileInfo.cs`
- **Purpose:** Struct describing tiled video unit dimensions/layout.
- **Important symbols/config:** `Width`, `Height`, `Stride`, `Size`, internal `Padding[4]`.
- **Dependencies:** Marshalling only.
- **Integration role:** Carries tile layout info across managed/native boundary.
- **Risks:** Padding not exposed/compared; purely ABI transport.
- **Study notes:** Use with tile mode/type metadata for interpretation.

### `.../VideoTileMode.cs`
- **Purpose:** Enum of tile layout modes.
- **Important symbols/config:** `Unknown`, `Zflipz2x2`, `Linear` (explicit numeric values).
- **Dependencies:** GType getter.
- **Integration role:** Format metadata token for tiled frame interpretation.
- **Risks:** Sparse numeric values imply bit-encoded/native-defined semantics.
- **Study notes:** Do not infer ordering; use explicit enum values only.

### `.../VideoTileType.cs`
- **Purpose:** Enum for tile indexing/type.
- **Important symbols/config:** `Indexed`.
- **Dependencies:** GType getter.
- **Integration role:** Companion to tile mode/info.
- **Risks:** Single-value enum currently; future expansion likely.
- **Study notes:** Keep switch statements default-safe.

### `.../VideoTimeCode.cs`
- **Purpose:** Full wrapper for `GstVideoTimeCode` creation, mutation, conversion, comparison.
- **Important symbols/config:** `Config`, clock fields, constructors (`New*`, `NewFromString`), ops (`AddFrames`, `AddInterval`, `Compare`, `IsValid`, `ToDateTime`, `ToString`), GType and `GLib.Value` conversions.
- **Dependencies:** `GLib.DateTime`, `VideoTimeCodeFlags`, `VideoTimeCodeInterval`, native timecode functions.
- **Integration role:** Central managed API for frame-accurate timecode handling and serialization.
- **Risks:** Many methods marshal/copy struct each call; value-type semantics can hide mutable native state transitions; ownership of returned native objects/strings must match wrapper assumptions.
- **Study notes:** Candidate for focused tests around drop-frame, interlaced field counts, and date-time roundtrips.

### `.../VideoTimeCodeConfig.cs`
- **Purpose:** Timecode configuration struct wrapper.
- **Important symbols/config:** `FpsN`, `FpsD`, `Flags`, private `_latest_daily_jam`.
- **Dependencies:** `VideoTimeCodeFlags`.
- **Integration role:** Embedded config inside `VideoTimeCode`.
- **Risks:** `_latest_daily_jam` is opaque pointer, not surfaced as typed `DateTime`.
- **Study notes:** Read alongside `VideoTimeCode.Init`/constructors for practical usage.

### `.../VideoTimeCodeFlags.cs`
- **Purpose:** Timecode behavior flags.
- **Important symbols/config:** `DropFrame`, `Interlaced`.
- **Dependencies:** GType getter.
- **Integration role:** Drives timecode math/validation paths.
- **Risks:** Invalid combinations not blocked in managed layer.
- **Study notes:** Drop-frame correctness should be verified at fractional FPS values.

### `.../VideoTimeCodeInterval.cs`
- **Purpose:** Interval struct for timecode arithmetic.
- **Important symbols/config:** `Hours`, `Minutes`, `Seconds`, `Frames`; factories from values/string; `Init`, `Clear`; GType/`GLib.Value` conversions.
- **Dependencies:** Native interval helpers.
- **Integration role:** Input to `VideoTimeCode.AddInterval`.
- **Risks:** No range checks in managed code.
- **Study notes:** Validate parse formats expected by `NewFromString`.

### `.../VideoTimeCodeMeta.cs`
- **Purpose:** Buffer metadata wrapper carrying a `VideoTimeCode`.
- **Important symbols/config:** `Meta`, `Tc`, static `Info`.
- **Dependencies:** `Gst.Meta`, `VideoTimeCode`.
- **Integration role:** Attaches per-buffer timecode to pipeline data.
- **Risks:** No null/state checks beyond marshaling.
- **Study notes:** Use `Info` for meta API registration/lookup workflows.

### `.../VideoTransferFunction.cs`
- **Purpose:** Enum of transfer characteristics/gamma curves.
- **Important symbols/config:** Includes SDR/HDR entries like `Bt709`, `Srgb`, `Bt202010/12`, `Smpte2084`, `AribStdB67`.
- **Dependencies:** GType getter.
- **Integration role:** Colorimetry metadata across caps/info processing.
- **Risks:** Semantic misuse can cause visible color errors; wrapper does not validate context.
- **Study notes:** Cross-check with primaries/matrix/range settings in full color pipeline.

### `.../VideoVBIEncoder.cs`
- **Purpose:** Wrapper for VBI ancillary data encoder.
- **Important symbols/config:** `New(format, pixel_width)`, `AddAncillary(...)`, `WriteLine(byte[])`, GType/`GLib.Value` conversions.
- **Dependencies:** `VideoFormat`, native VBI encoder functions.
- **Integration role:** Produces encoded VBI line payload from ancillary packets.
- **Risks:** Managed struct is fieldless while native state is opaque; lifecycle/free behavior is not visible here; buffer sizing correctness left to caller.
- **Study notes:** Verify expected `byte[]` line length and native object lifetime externally.

### `.../VideoVBIParser.cs`
- **Purpose:** Wrapper for VBI ancillary parser.
- **Important symbols/config:** `New(format, pixel_width)`, `AddLine(byte[])`, `GetAncillary(out VideoAncillary)` returning `VideoVBIParserResult`.
- **Dependencies:** `VideoFormat`, `VideoAncillary`, parser result enum.
- **Integration role:** Consumes VBI lines and extracts ancillary packets.
- **Risks:** Same opaque state/lifecycle concern as encoder; out-struct marshalling correctness is critical.
- **Study notes:** Test loop behavior around `Done`/`Ok`/`Error` transitions.

### `.../VideoVBIParserResult.cs`
- **Purpose:** Parser status enum.
- **Important symbols/config:** `Done`, `Ok`, `Error`.
- **Dependencies:** GType getter.
- **Integration role:** Control flow signal for incremental VBI parse.
- **Risks:** Caller must interpret `Done` vs `Ok` correctly to avoid packet loss or infinite loops.
- **Study notes:** Document expected state machine at callsites.

