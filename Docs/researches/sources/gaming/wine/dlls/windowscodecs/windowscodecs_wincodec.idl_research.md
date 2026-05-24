# Research: sources/gaming/wine/dlls/windowscodecs/windowscodecs_wincodec.idl

Source group: `group-019713-7a2508c5be55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/windowscodecs/scaler.c`
- Purpose: COM implementation of bitmap scaling for WIC (`IWICBitmapScaler`) plus MIL compatibility surface (`IMILBitmapScaler`).
- Important symbols/config: `BitmapScaler` state struct; vtables `BitmapScaler_Vtbl` / `IMILBitmapScaler_Vtbl`; init gate via `source == NULL`; function pointers `fn_get_required_source_rect` / `fn_copy_scanline`; only `WICBitmapInterpolationModeNearestNeighbor` is implemented.
- Dependencies: `IWICBitmapSource` methods (`GetSize`, `GetPixelFormat`, `CopyPixels`, etc.), `WICConvertBitmapSource`, `get_pixelformat_bpp`, Wine debug/COM helpers, `CRITICAL_SECTION`.
- Integration role: Acts as the reusable scaler object created by `BitmapScaler_Create`, used by imaging factory paths that expose scaler behavior to WIC and MIL callers.
- Risks: Non-nearest modes silently fall back with `FIXME`; `CopyPixels` allocates temporary source buffers per call (performance/memory pressure); no scanline cache despite comment; behavior depends on source pixel format conversion when bpp is not byte-aligned.
- Study notes: `IMILBitmapScaler` mostly forwards to WIC implementation; `IMILBitmapScaler_GetPixelFormat` does an extra `IID_IMILBitmapSource` query and calls MIL-specific format getter.

## `sources/gaming/wine/dlls/windowscodecs/stream.c`
- Purpose: Implements `IWICStream` and three internal `IStream` backends: memory-backed, file-handle-backed (mapped), and subrange-on-stream.
- Important symbols/config: `StreamOnMemory`, `StreamOnFileHandle`, `StreamOnStreamRange`, `IWICStreamImpl`; one-time initialization enforced with `InterlockedCompareExchangePointer`; many methods intentionally return `E_NOTIMPL` to mirror native behavior.
- Dependencies: COM `IStream`/`IWICStream`; `SHCreateStreamOnFileW`; file mapping APIs (`CreateFileMappingW`, `MapViewOfFile`); Win32 sync (`CRITICAL_SECTION`).
- Integration role: Core stream adapter layer used by decoders/encoders and factory APIs to normalize input sources (filename, memory, handle, stream region).
- Risks: `InitializeFromMemory` is non-owning (caller must keep buffer valid); mapped-file path rejects large files (`size.HighPart != 0`); `StreamOnStreamRange` seeks underlying stream on each op (shared-stream contention risk).
- Study notes: `stream_initialize_from_filehandle()` composes wrappers (`map_file` + internal `IWICStream` + read-only `IStream` facade), and denies writes with `ERROR_ACCESS_DENIED`.

## `sources/gaming/wine/dlls/windowscodecs/ungif.c`
- Purpose: Embedded GIF reader/decoder (libungif-derived) that parses GIF records and performs LZW decompression into in-memory `SavedImage` frames.
- Important symbols/config: `GifFilePrivateType` LZW state; `DGifOpen`, `DGifSlurp`, `DGifCloseFile`; parsing helpers (`DGifGetScreenDesc`, `DGifGetImageDesc`, extension block handlers); decompression path (`DGifSetupDecompress`, `DGifDecompressLine`, `DGifDecompressInput`).
- Dependencies: `ungif.h` data model/API, caller-provided `InputFunc` (`READ` macro), libc allocation/memory ops, Wine debug logging.
- Integration role: Low-level GIF parser used by higher windowscodecs GIF decoder logic to populate frame rasters, color maps, and extension metadata.
- Risks: Full-file slurp model can be memory-heavy; dimension multiplications (`Width * Height`) lack explicit overflow guards; tolerant EOF-as-terminator behavior may accept malformed files by design.
- Study notes: Wine-specific compatibility tweak in `DGifGetRecordType` treats unexpected EOF as `TERMINATE_RECORD_TYPE` to match native leniency.

## `sources/gaming/wine/dlls/windowscodecs/ungif.h`
- Purpose: Public header for the internal ungif decoder API and core GIF data structures.
- Important symbols/config: status codes (`GIF_OK`, `GIF_ERROR`), format markers (`GIF_STAMP`, `GIF87/89`), structs (`GifFileType`, `SavedImage`, `Extensions`, `ColorMapObject`), extension function codes.
- Dependencies: Plain C types; consumed by `ungif.c` and likely GIF codec components.
- Integration role: Contract between GIF parsing implementation and windowscodecs callers.
- Risks: Legacy/deprecated fields remain (`Extensions.Function`), and error-code defines are present but not strongly typed.
- Study notes: API surface is intentionally small: `DGifOpen`, `DGifSlurp`, `DGifCloseFile`.

## `sources/gaming/wine/dlls/windowscodecs/uuid.c`
- Purpose: Defines GUIDs for internal MIL interfaces not provided by standard WIC headers.
- Important symbols/config: `DEFINE_GUID` entries for `IID_IMILBitmap`, `IID_IMILBitmapSource`, `IID_IMILBitmapLock`, `IID_IMILBitmapScaler`, `IID_IMILFormatConverter`, `IID_IMILPalette`.
- Dependencies: `initguid.h`, `wincodec.h`, `wincodecsdk.h`, COM/OLE headers.
- Integration role: Single translation unit that materializes IID storage used by `wincodecs_private.h` extern declarations.
- Risks: GUID mismatches would break `QueryInterface` interop; otherwise low runtime complexity.
- Study notes: `#pragma makedep implib` is disabled with `#if 0`, indicating build-system-specific handling.

## `sources/gaming/wine/dlls/windowscodecs/wincodecs_common.c`
- Purpose: Shared helper implementations for encoder setup, source writing, and stream utility wrappers.
- Important symbols/config: `configure_write_source`, `write_source`, `stream_getsize`, `stream_read`, `stream_seek`, `stream_write`.
- Dependencies: WIC COM APIs (`IWICBitmapFrameEncode`, `IWICBitmapSource`, `IWICPalette`, imaging factory creation), private helper `create_instance`.
- Integration role: Common glue used by multiple codec implementations to reduce duplicated encoder/data-path logic.
- Risks: `write_source` buffers the entire rect in memory before `WritePixels`; conversion failure maps to `E_NOTIMPL` (drops original failure detail); palette path depends on `CopyPalette` success.
- Study notes: `configure_write_source` auto-fills unset size/format/resolution from source, then applies them to frame encode object.

## `sources/gaming/wine/dlls/windowscodecs/wincodecs_common.h`
- Purpose: Shared inline/utility layer for decoder/encoder vtable dispatch plus pixel/PNG helper routines.
- Important symbols/config: decoder/encoder wrapper functions (`decoder_*`, `encoder_*`), `copy_pixels`, `read_png_chunk`, `reverse_bgr8`, `read_ulong_be`.
- Dependencies: Types and helpers from `wincodecs_private.h` (`stream_read` etc.), WIC structs, libc memory ops.
- Integration role: Provides reusable helper logic consumed by codec implementations, especially generic pixel copy and PNG chunk parsing.
- Risks: `copy_pixels` cannot reliably handle non-byte-aligned sub-byte formats (`bpp < 8` with bit offset) and returns `E_FAIL`; `read_png_chunk` intentionally ignores CRC; header contains non-static function definitions, so inclusion discipline matters.
- Study notes: `copy_pixels` has fast paths for whole-buffer and byte-aligned row copies, with strict stride/buffer bounds checks.

## `sources/gaming/wine/dlls/windowscodecs/wincodecs_private.h`
- Purpose: Central private contract for windowscodecs internals: custom interfaces, constructors, shared helpers, metadata/decoder/encoder abstractions.
- Important symbols/config: IMIL interface declarations; factory/create prototypes (`*_CreateInstance`, `create_instance`); decoder/encoder vtable structs and flags; metadata handler types; utility helpers like `debug_wic_rect`.
- Dependencies: `wincodec.h`, `wincodecsdk.h`, COM/PROPVARIANT types, Wine debug.
- Integration role: Main internal API boundary tying together object implementations across the DLL.
- Risks: High coupling and large surface area increase regression risk when signatures/flags change; many ownership/threading contracts are implicit and enforced by callers.
- Study notes: Contains both component-level constructors and generic codec-framework abstractions (`struct decoder_funcs`, `struct encoder_funcs`), indicating a shared backend architecture.

## `sources/gaming/wine/dlls/windowscodecs/windowscodecs.spec`
- Purpose: Export specification for `windowscodecs.dll` symbols, including COM entry points and proxy/stub exports.
- Important symbols/config: private exports (`DllGetClassObject`, etc.), many `*_Proxy` forwards to `*_W` implementations, and explicit `@ stub` entries.
- Dependencies: Wine build/export system; generated proxy code from IDL.
- Integration role: Defines ABI/export map exposed by the DLL and RPC proxy entrypoints expected by clients/runtime.
- Risks: Stubbed exports (`WICGetMetadataContentSize`, `WICMatchMetadataContent`, etc.) represent known functional gaps; wrong ordinal/signature mappings would break binary compatibility.
- Study notes: Heavy proxy list reflects broad WIC COM surface marshaling requirements.

## `sources/gaming/wine/dlls/windowscodecs/windowscodecs_wincodec.idl`
- Purpose: IDL coclass registration for WIC components and metadata handlers, with proxy/register generation directives.
- Important symbols/config: `#pragma makedep proxy/register`; coclass declarations for imaging factories, decoders/encoders (BMP/PNG/GIF/JPEG/TIFF/DDS), format converter, and many metadata readers/writers with CLSIDs and threading models.
- Dependencies: `wincodec.idl` base interface definitions; MIDL/Wine IDL toolchain.
- Integration role: Source of COM registration/proxy metadata that aligns runtime class factory behavior with CLSID/interface declarations.
- Risks: Threading model mismatches or CLSID drift can cause activation/interoperability failures.
- Study notes: Includes both `WICImagingFactory` and `WICImagingFactory2`, and separates multiple metadata block handlers into dedicated coclasses.

