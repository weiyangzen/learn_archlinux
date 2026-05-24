# Research: sources/gaming/wine/libs/jxr/jxrgluelib/JXRGluePFC.c

Source group: `group-020151-6d7a32631582`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/jxr/jxrgluelib/JXRGlue.c`
- **Purpose:** Core glue/runtime layer for JXR codec objects: memory helpers, pixel-format lookup, extension-to-codec IID routing, and base factory/encode/decode object construction.
- **Important symbols/configuration:** `pixelInfo[]` (central GUID-to-format metadata table), `PixelFormatLookup`, `GetPixelFormatFromHash`, `GetImageEncodeIID`/`GetImageDecodeIID`, `PKCreateFactory`, `PKCreateCodecFactory`, base `PKImageEncode_*` and `PKImageDecode_*` virtual-method setup.
- **Dependencies:** `JXRGlue.h` types/APIs, GUID definitions, `CreateWS_File`/`CreateWS_Memory` stream constructors, WMP-specific constructors `PKImageEncode_Create_WMP` and `PKImageDecode_Create_WMP`, and error macros (`Call`, `FailIf`).
- **Integration role:** Entry point used by callers to instantiate streams/codecs and to bridge generic encode/decode paths to WMP-specific implementations.
- **Risks:** `PKStrnicmp` compares lowered chars but returns raw `*s1-*s2` (case-insensitive compare not fully consistent); several methods are abstract/NYI and rely on concrete overrides; extension-based codec selection is narrow (`.jxr/.wdp/.hdp` only).
- **Study notes:** `WriteSource` and `Transcode` do stride math from `PKPixelInfo`; YUV420/422 special-case stride halving; aligned buffer path (`PKAllocAligned`) is performance-sensitive and used for conversion staging.

## `sources/gaming/wine/libs/jxr/jxrgluelib/JXRGlue.h`
- **Purpose:** Public glue API and ABI contract for factories, codec objects, format converter, pixel GUID catalog, and metadata-bearing encode/decode structs.
- **Important symbols/configuration:** extensive `GUID_PKPixelFormat*` definitions, `PKPixelInfo`, lookup constants (`LOOKUP_FORWARD`, `LOOKUP_BACKWARD_TIF`), object vtables (`PKFactory`, `PKCodecFactory`, `PKImageEncode`, `PKImageDecode`, `PKFormatConverter`), stream flags, metadata fields on encode/decode structs.
- **Dependencies:** `JXRMeta.h`, `guiddef.h`, `windowsmediaphoto`-style types through included headers.
- **Integration role:** Shared header across all glue implementation units; defines function pointers that concrete codec backends must populate.
- **Risks:** Very large mutable structs with many ownership-bearing pointers make lifecycle bugs likely if partial init/release paths diverge; `max/min` macros may clash with external code.
- **Study notes:** `PKImageEncode`/`PKImageDecode` contain both generic state and nested `WMP` state; many methods are intentionally overridable by format-specific modules (`*_WMP`).

## `sources/gaming/wine/libs/jxr/jxrgluelib/JXRGlueJxr.c`
- **Purpose:** WMP/JXR-specific encode/decode implementation, including container/PFD writing/parsing, metadata serialization, bitstream encode/decode/transcode, and banded encode support.
- **Important symbols/configuration:** `WriteContainerPre`/`WriteContainerPost`, metadata helpers (`CalcMetadata*`, `CopyDescMetadata`, `WriteDescMetadata`), WMP encode pipelines (`PKImageEncode_EncodeContent_*`, `PKImageEncode_EncodeAlpha_*`), banded APIs, decode parser (`ReadContainer`, `ParsePFDEntry`, `PKImageDecode_Copy_WMP`), metadata getters.
- **Dependencies:** `JXRGlue.h` + `JXRMeta` helpers (`WriteWmpDE`, `BufferCopyIFD`, `StreamCalcIFDSize`, `ReadPropvar`), low-level codec engine calls (`ImageStrEnc*`, `ImageStrDec*`, `WMPhotoTranscode`), WMP stream APIs.
- **Integration role:** Concrete backend plugged by `PKImageEncode_Create_WMP` / `PKImageDecode_Create_WMP`; supplies real behavior for abstract base methods in `JXRGlue.c`.
- **Risks:** Complex offset math and conditional metadata inclusion can corrupt container if counts drift; many assert-guarded assumptions (tag order, metadata types, alignment) may fail in malformed input; banded planar-alpha path depends on temp stream correctness.
- **Study notes:** Decode orientation explicitly prefers container tag over bitstream orientation; transcode path enforces strict alpha-mode compatibility; EXIF/GPS IFD payloads are copied/rebased before writing.

## `sources/gaming/wine/libs/jxr/jxrgluelib/JXRGluePFC.c`
- **Purpose:** Pixel format conversion engine used by `PKFormatConverter`, with a large table-driven map of source/destination GUID pairs and in-place conversion routines.
- **Important symbols/configuration:** conversion kernels (`RGB24_BGR24`, `RGB96Float_RGB24`, half/fixed/float converters), helper numeric transforms (`Convert_Half_To_Float`, `Convert_Float_To_Half`, `Convert_Float_To_U8`), conversion tables `s_pcInfo` and `s_pcInfo2`, init logic `PKFormatConverter_InitializeConvert`.
- **Dependencies:** `JXRGlue.h`, math functions (`pow`, `ldexp`, `frexp`), decoder callback path (`pFC->pDecoder->Copy`).
- **Integration role:** Bridges decoded pixel buffers to encoder/consumer-required formats; also exposes enum of supported conversion targets.
- **Risks:** Most conversions are in-place with aliasing assumptions and width-order traversal dependencies; precision/clamping behavior differs per path; unsupported pairs fail at runtime unless covered by table entries.
- **Study notes:** `.bmp` and `.tif/.tiff` extension-based channel-order adjustments are handled during converter initialization; `s_pcInfo2` is a compatibility hack for “no-op” but permitted format pairings.

## `sources/gaming/wine/libs/jxr/jxrgluelib/JXRMeta.c`
- **Purpose:** Metadata/container binary utilities: endian-safe buffer/stream read-write primitives, TIFF/IFD size computation, IFD rebasing/copying, and DE/property read/write helpers.
- **Important symbols/configuration:** `getbf*`/`setbf*` endian helpers, `BufferCalcIFDSize`/`StreamCalcIFDSize`, `BufferCopyIFD`/`StreamCopyIFD`, scalar stream ops (`GetUShort`, `PutULong`), `ReadPropvar`, `WriteWmpDE`.
- **Dependencies:** `JXRMeta.h`, `JXRGlue.h` for shared constants like `IFDEntryTypeSizes`/`SizeofIFDEntry`, stream interface methods.
- **Integration role:** Foundational support layer consumed heavily by WMP container read/write in `JXRGlueJxr.c`.
- **Risks:** Recursive IFD traversal assumes sane offsets/tags and can fail or recurse deeply on malformed data; several paths have “untested” asserts for multi-value SHORT/LONG writes.
- **Study notes:** EXIF/GPS/interoperability sub-IFDs are treated specially and recursively copied with offset rebasing; `ReadBinaryData` allocates extra bytes to enforce safe null termination for string-like payloads.

## `sources/gaming/wine/libs/jxr/jxrgluelib/JXRMeta.h`
- **Purpose:** Metadata/container constants and API declarations shared by glue and JXR backend code.
- **Important symbols/configuration:** WMP TIFF-like tag IDs (`WMP_tag*`), type IDs (`WMP_typ*`), `DPKPROPVARIANT`, `DESCRIPTIVEMETADATA`, `WmpDE`, `WmpDEMisc`, and declarations for endian/IFD/stream metadata functions.
- **Dependencies:** `windowsmediaphoto.h`, `wmspecstring.h` (non-WIN32), plus external stream/type definitions.
- **Integration role:** Canonical schema for container metadata handling and descriptor entry serialization.
- **Risks:** Tag/type correctness is critical; mismatch between declared metadata type and actual payload can cause asserts/failures in parser/writer.
- **Study notes:** Comments emphasize maintaining tag sort order for deterministic output; `WMP_INTEL_ENDIAN` is the expected canonical write endianness for copied IFD output.

