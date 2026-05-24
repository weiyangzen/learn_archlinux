# Research: sources/gaming/wine/dlls/windowscodecs/imgfactory.c

Source group: `group-019711-95897f781cfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/windowscodecs/imgfactory.c`

- Purpose: Implements the core WIC factory object (`IWICImagingFactory2` + `IWICComponentFactory`) and most object-creation entry points (decoders, encoders, bitmaps, palettes, streams, metadata readers/writers).
- Important symbols/config:
- `ImagingFactory` COM object with dual interfaces and shared refcount.
- Decoder selection path: `ImagingFactory_CreateDecoderFrom*()` -> `find_decoder()` using `CreateComponentEnumerator(WICDecoder, ...)` + `IWICBitmapDecoderInfo_MatchesPattern`.
- Bitmap creation path: `create_bitmap_from_source_rect()` handles cache mode, pixel format introspection, copy, palette transfer, and DPI propagation.
- Metadata construction framework: `foreach_component()` + iterator callbacks (`create_metadata_reader_iterator`, `create_metadata_writer_iterator`, etc.).
- Exports: `ImagingFactory_CreateInstance`, `WICCreateBitmapFromSectionEx`, `WICCreateBitmapFromSection`.
- Dependencies:
- Internal helpers from `wincodecs_private.h` (`StreamImpl_Create`, `BitmapImpl_Create`, `CreateComponentInfo`, `CreateComponentEnumerator`, metadata query helpers, unknown metadata reader/writer, stream wrapper).
- COM/WIC interfaces and Win32 GDI APIs (`GetDIBits`, `GetIconInfo`, palettes, section mapping).
- Integration role: This is the runtime orchestration layer that binds registry-discovered codec components (from `info.c`) to app-facing WIC API calls.
- Risks:
- Multiple explicit stubs (`CreateFastMetadataEncoder*`, `CreateImageEncoder`) return `E_NOTIMPL`.
- Decoder choice has a `FIXME` for capability-based selection; current first-match behavior can pick suboptimal decoders.
- Format handling in `CreateBitmapFromHBITMAP/HICON` has limited/heuristic mapping and unsupported cases.
- Study notes: Track metadata fallbacks (`WICMetadataCreationFailUnknown`) and stream-position restoration logic; these are central for compatibility behavior.

## FILE: `sources/gaming/wine/dlls/windowscodecs/info.c`

- Purpose: Registry-backed component introspection and enumeration layer for WIC codec/info objects (`IWIC*Info`), plus component caching and format-conversion discovery.
- Important symbols/config:
- Base object: `ComponentInfo` with shared registry key + CLSID + rbtree cache node.
- Helper readers: `ComponentInfo_GetStringValue`, `ComponentInfo_GetGUIDValue`, `ComponentInfo_GetUINTValue`, `ComponentInfo_GetGuidList`.
- Per-type constructors/vtables for decoder/encoder/format-converter/pixel-format/metadata reader/writer infos.
- `categories[]` maps `WICComponentType` to COM category GUID and constructor.
- Global cache: `component_info_cache` guarded by `component_info_cache_cs`.
- Enumerator implementation: `ComponentEnum` (`IEnumUnknown`) used by `CreateComponentEnumerator`.
- Conversion helper: `WICConvertBitmapSource()` finds converter components and initializes one.
- Dependencies:
- Heavy use of Windows registry (`HKCR\CLSID\{CATID}\Instance\{CLSID}`).
- Wine data structures (`wine/list.h`, `wine/rbtree.h`) and COM object creation (`create_instance`).
- Integration role: Supplies discovery metadata and component enumeration consumed by `imgfactory.c` for decoder/encoder/metadata resolution.
- Risks:
- Many capability/introspection methods are stubbed (`E_NOTIMPL`) across info interfaces.
- Behavior depends on registry correctness; malformed/missing keys can surface as `E_FAIL`/component-not-found.
- Pattern loading allocates variable-sized buffers from registry-declared lengths; robustness depends on registry trust.
- Study notes: `CreateComponentInfo()` and `CreateComponentEnumerator()` are the key control points for codec availability and ordering.

## FILE: `sources/gaming/wine/dlls/windowscodecs/libjpeg.c`

- Purpose: JPEG codec backend (decoder + encoder) using libjpeg with `IStream` adapters.
- Important symbols/config:
- Error bridge: `error_exit_fn`/`emit_message_fn` with `setjmp/longjmp`.
- Decoder object: `jpeg_decoder` with custom `jpeg_source_mgr`; decodes full image into memory on initialize.
- Pixel format mapping: grayscale -> `8bppGray`, RGB/YCbCr -> `24bppBGR`, CMYK/YCCK -> `32bppCMYK`.
- Metadata block scan: `jpeg_decoder_get_metadata_blocks()` currently identifies APP1 Exif blocks only.
- Encoder formats table: supports `24bppBGR`, `32bppCMYK`, `8bppGray`.
- Dependencies: libjpeg API, `stream_read/write/seek`, shared WIC helpers (e.g., `copy_pixels`, `reverse_bgr8`).
- Integration role: Registered JPEG codec implementation instantiated by higher-level factory/common encoder-decoder wrappers.
- Risks:
- Metadata extraction is intentionally incomplete (TODO for additional block types).
- Full-frame decode buffering can be memory-heavy for large images.
- Error flow relies on libjpeg longjmp discipline; misuse across call boundaries would be fragile.
- Study notes: Validate how encoder options exposed in `jpeg_encoder_create()` are actually consumed by upper layers.

## FILE: `sources/gaming/wine/dlls/windowscodecs/libpng.c`

- Purpose: PNG codec backend (decoder + encoder) using libpng over `IStream`.
- Important symbols/config:
- Decoder chooses WIC pixel format from PNG color type/bit depth, handles `tRNS`, palette, `pHYs` DPI, ICC profile (`iCCP`).
- Decoder metadata enumeration scans chunks and classifies ancillary chunks (excluding `tRNS`/`pHYs`) as metadata blocks.
- Encoder format table supports BGRA/BGR/gray/high-bit-depth/indexed variants.
- Encoder options: interlace (`ADAM7`) and filter mapping via `WICPngFilter*`.
- Interlaced write path buffers full image and writes multi-pass during commit.
- Dependencies: libpng read/write structs, stream wrappers, shared `copy_pixels`, `read_png_chunk`.
- Integration role: WIC PNG codec implementation; also supplies color-context payload from embedded ICC profile.
- Risks:
- Interlaced encoding requires full-frame buffer (high memory use).
- Chunk-based metadata classification is heuristic and may miss/over-include edge cases.
- Decode path loads full image into memory before use.
- Study notes: Follow `read_png_chunk` and metadata reader classes to understand how block offsets become queryable metadata trees.

## FILE: `sources/gaming/wine/dlls/windowscodecs/libtiff.c`

- Purpose: TIFF codec backend with rich decode/encode support via libtiff, including multi-frame, tiled/striped reads, palette/ICC handling.
- Important symbols/config:
- Stream bridge callbacks (`tiff_stream_*`) for `TIFFClientOpen`.
- Decode descriptor: `tiff_decode_info` drives format mapping, tiling geometry, palette/reversal/inversion behavior.
- `tiff_decoder_collect_frames()` filters out reduced-image directories (`FILETYPE_REDUCEDIMAGE`) and builds frame map.
- Tile/strip decode path includes conversions for packed/nonstandard sample layouts (e.g., 3bpp RGB, 12bpp RGB, 4bpp/16bpp RGBA variants).
- Encoder format table defines photometric, bps, samples, alpha semantics, BGR swap, indexed mode.
- Dependencies: libtiff tags and directory APIs, stream wrappers, shared pixel helpers.
- Integration role: Multi-frame WIC TIFF implementation with metadata block export (`CLSID_WICIfdMetadataReader`).
- Risks:
- Numerous unhandled photometric/sample combinations return failure.
- Manual bit-unpack/conversion logic is complex and prone to edge-case bugs.
- Tile caching/allocation behavior can be memory-sensitive on large/tiled assets.
- Study notes: `tiff_get_decode_info()` is the compatibility hotspot; verify tag interpretation against Windows behavior for tricky TIFF variants.

## FILE: `sources/gaming/wine/dlls/windowscodecs/main.c`

- Purpose: DLL entry/lifecycle and thin factory wrappers that connect codec backends to common WIC COM wrappers.
- Important symbols/config:
- `DllMain`: captures module handle, disables thread callbacks, releases component-info cache on process detach.
- `get_pixelformat_bpp()`: resolves bpp through `CreateComponentInfo` + `IWICPixelFormatInfo`.
- Instance wrappers: `TiffDecoder_CreateInstance`, `TiffEncoder_CreateInstance`, `JpegDecoder_CreateInstance`, `JpegEncoder_CreateInstance` call backend `*_create` then `Common*CreateInstance`.
- Dependencies: `wincodecs_private.h` common wrapper APIs and backend create functions.
- Integration role: Entry-point glue between COM class factories and codec-specific implementations.
- Risks:
- Cleanup depends on `ReleaseComponentInfos()` being reached on normal detach path.
- This unit is glue-only; behavior correctness depends on backend/common-layer contracts.
- Study notes: For end-to-end instantiation flow, pair this with class-factory registration and `CommonDecoder/CommonEncoder` implementations.

