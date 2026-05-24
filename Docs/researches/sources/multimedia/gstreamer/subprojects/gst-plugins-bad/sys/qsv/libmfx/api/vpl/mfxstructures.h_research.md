# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/api/vpl/mfxstructures.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/api/vpl/mfxstructures.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/api/vpl/mfxstructures.h/chunk-444685180ff2-00001-of-00002_research.md` |
| 2 | 262144-284033 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/libmfx/api/vpl/mfxstructures.h/chunk-444685180ff2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-444685180ff2-00001-of-00002`

## CHUNK Notes: `mfxstructures.h` (bytes 0–262144, partial file)

### Purpose
This chunk defines a large portion of the **oneVPL/Media SDK public ABI data model**: frame/surface metadata, codec/VPP configuration structs, and extended buffer contracts used by encode/decode/VPP APIs.

### Important Symbols and Configuration
- **ABI/layout control**
  - `MFX_PACK_BEGIN_*` / `MFX_PACK_END`, many `reserved[]` fields, version macros like `MFX_FRAMESURFACE1_VERSION`.
  - Indicates strict binary compatibility requirements across implementations/releases.
- **Core frame/surface model**
  - `mfxFrameId`, `mfxFrameInfo`, `mfxFrameData`, `mfxFrameSurface1`.
  - `mfxFrameSurfaceInterface` methods (`AddRef`, `Release`, `Map`, `Unmap`, `GetNativeHandle`, `Synchronize`, etc.) define lifetime, mapping, and sync semantics.
- **Global enums/constants**
  - Pixel formats: `MFX_FOURCC_*`
  - Picture/chroma/timestamp/corruption flags: `MFX_PICSTRUCT_*`, `MFX_CHROMAFORMAT_*`, `MFX_CORRUPTION_*`, etc.
  - Codec/profile/rate control/GOP knobs: `MFX_CODEC_*`, `MFX_PROFILE_*`, `MFX_RATECONTROL_*`, `MFX_GOP_*`.
- **Session/pipeline parameters**
  - `mfxInfoMFX`, `mfxInfoVPP`, `mfxVideoParam`, `MFX_IOPATTERN_*`.
- **Ext-buffer ecosystem**
  - Huge registry of `MFX_EXTBUFF_*` IDs plus corresponding payload structs, especially:
    - Encode control: `mfxExtCodingOption`, `mfxExtCodingOption2`, `mfxExtCodingOption3`
    - VPP filters: denoise/detail/procamp/scaling/deinterlace/composite/3DLUT/MCTF/etc.
    - Codec-specific controls: AVC/HEVC/VP9/AV1 parameter and runtime control buffers.

### Dependencies
- Direct include: `mfxcommon.h` (primitive types, macros, base structs like `mfxExtBuffer`, status/types, GUID/handle types).
- Implicit platform interop dependencies via handle/resource enums:
  - D3D9/D3D11, VA-API, CM device, etc.

### Integration Role
In this repository path (`gst-plugins-bad/sys/qsv/libmfx/api/vpl`), this header is the **contract boundary** between GStreamer QSV integration and the underlying oneVPL implementation.  
Everything that allocators, surface flow, and per-codec/per-filter controls do at runtime is keyed by these structs/enums and ext-buffer IDs.

### Risks / Footguns
- **ABI break risk** if packing/alignment/field order is changed.
- **Union misuse risk** (many format-dependent unions in frame data/control structs).
- **Ext-buffer mismatch risk**: wrong `Header.BufferId` or wrong struct attachment point causes ignored settings or errors.
- **Capability assumptions**: many fields are “query first”; unsupported options may be ignored or downgraded.
- **Surface lifecycle hazards**: incorrect `AddRef/Release`, map/unmap discipline, or lock assumptions can cause leaks/races/stalls.
- **Ambiguous defaults**: many “0 means unspecified” fields; behavior may differ by implementation.

### Study Notes
- Read this header as a **schema/spec**, not implementation logic.
- Build a quick map: API call → allowed ext buffers → required `BufferId` → runtime-valid vs init-only fields.
- Pay special attention to comments marking:
  - deprecated fields,
  - runtime-vs-init semantics,
  - codec-specific constraints.
- This chunk ends mid-definition of AV1 segmentation-related content, so some structures/enums continue in the next chunk.

### Chunk 2: `chunk-444685180ff2-00002-of-00002`

### CHUNK Research Notes — `mfxstructures.h` (bytes `262144-284033`)

**Purpose**
- This chunk defines late-stage oneVPL API data structures/enums for AV1 controls, surface-array lifetime management, decode+VPP channel/crop setup, HyperMode, temporal layering, and several `ONEVPL_EXPERIMENTAL` knobs.
- It is a header-only ABI contract (no logic), used by callers and runtime to exchange configuration/status via `mfxExtBuffer`-based extension buffers.

**Important symbols / configuration**
- AV1 segmentation:
  - `mfxExtAV1Segmentation` with `NumSegments`, per-segment params, optional segmentation map (`SegmentIdBlockSize`, `NumSegmentIdAlloc`, `SegmentIds`).
  - Contract is strict: conflicting/missing map parameters cause map discard.
- AV1 film grain:
  - Flags enum (`MFX_FILM_GRAIN_*`), point type `mfxAV1FilmGrainPoint`, and report buffer `mfxExtAV1FilmGrainParam` (decoder output-style params).
- Surface container:
  - `mfxSurfaceArray` (ref-counted object) with function pointers `AddRef`, `Release`, `GetRefCounter`, plus `Surfaces`/`NumSurfaces`.
- Decode/VPP channel and crop:
  - `mfxVideoChannelParam`, `mfxRect`, `mfxExtInCrops`.
- HyperMode:
  - `mfxHyperMode` enum + `mfxExtHyperModeParam`.
- Temporal layers:
  - `mfxTemporalLayer` (union for bitrate-control vs CQP fields) and `mfxExtTemporalLayers`.
- Experimental (`#ifdef ONEVPL_EXPERIMENTAL`):
  - `mfxExtSyncSubmission`, `mfxExtVPPPercEncPrefilter`, tune-quality enum + `mfxExtTuneEncodeQuality`, auto-select impl (`mfxAutoSelectImplType`, `mfxAutoSelectImplDeviceHandle`).

**Dependencies**
- Relies on core Media SDK/oneVPL types/macros defined elsewhere: `mfxExtBuffer`, `mfxStatus`, `mfxFrameSurface1`, `mfxFrameInfo`, `mfxSyncPoint`, `mfxAccelerationMode`, `MFX_PACK_*`, `MFX_STRUCT_VERSION`, `MFX_EXTBUFF_*` IDs.
- Uses C ABI packing and function-pointer callbacks; gated pieces depend on compile-time `ONEVPL_EXPERIMENTAL`.

**Integration role**
- Acts as the canonical struct layout for QSV/oneVPL interop in this plugin tree (`gst-plugins-bad` sys/qsv vendored headers).
- Upstream components attach these ext buffers to init/reset/runtime control paths; runtime validates and may ignore unsupported/invalid settings.

**Risks / gotchas**
- ABI fragility: packed struct layout and reserved fields must match runtime expectations exactly.
- Lifetime ownership hazards:
  - `SegmentIds` memory ownership stays with app but may remain “in use” across reset/close or while surface is locked.
  - `mfxSurfaceArray` requires disciplined refcount use (`AddRef`/`Release`) to avoid leaks/undefined behavior.
- Configuration mismatches silently degrade behavior (e.g., segmentation map discarded, out-of-range IDs).
- `mfxTemporalLayer` union requires caller to populate fields consistent with active rate-control mode.
- Experimental APIs may disappear/change and should be feature-gated.

**Study notes**
- Verify all attached `Header.BufferId` values against expected `MFX_EXTBUFF_*`.
- Trace where `mfxExtTemporalLayers` and AV1 ext buffers are attached in encode/decode control paths to understand runtime adoption/fallback behavior.
- For segmentation support, correlate with `Query` capability checks mentioned in comments.
