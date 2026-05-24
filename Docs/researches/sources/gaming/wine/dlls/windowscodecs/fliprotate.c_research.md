# Research: sources/gaming/wine/dlls/windowscodecs/fliprotate.c

Source group: `group-019710-87d708fb1869`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/windowscodecs/ddsformat.c`

- **Purpose:** Implements WIC DDS codec objects: `IWICBitmapDecoder`/`IWICDdsDecoder`, frame decode (`IWICBitmapFrameDecode`/`IWICDdsFrameDecode`), plus a partially implemented DDS encoder path.
- **Key symbols/config:** `dds_format_table` (DDS pixel-format ↔ WIC GUID ↔ DXGI mapping), `compressed_formats`, `get_dds_info()`, `decode_block()` (BC1/BC2/BC3 software decode), `get_frame_count()`/`get_frame_dds_index()` (array+mip+slice indexing).
- **Dependencies:** COM/WIC interfaces, `wincodecs_private.h` helpers (`copy_pixels`, decoder info creation), DXGI enums, Wine debug/locking primitives, `IStream`.
- **Integration role:** Format-specific implementation behind WIC DDS CLSIDs (`DdsDecoder_CreateInstance`, `DdsEncoder_CreateInstance`), used alongside generic windowscodecs plumbing.
- **Risks/limitations:** Decoder initialization explicitly rejects most DDS variants (cube textures and formats beyond BC1/2/3), many encoder/frame-encode methods are stubs (`E_NOTIMPL`), and offset/size math for frame seeking uses many multiplications with limited overflow guarding.
- **Study notes:** The file advertises broad format tables but runtime support is intentionally narrow; focus on `DdsDecoder_Initialize()` gating logic and `DdsDecoder_Dds_GetFrame()` seek computation to understand actual behavior.

### `sources/gaming/wine/dlls/windowscodecs/decoder.c`

- **Purpose:** Provides the generic WIC decoder wrapper (`CommonDecoder`) and frame wrapper (`CommonDecoderFrame`) over format-specific `struct decoder` backends.
- **Key symbols/config:** `CommonDecoder`, `CommonDecoderFrame`, `metadata_block_reader`, `object_enumerator`, `DECODER_FLAGS_*` handling, metadata block lazy-init and reader materialization.
- **Dependencies:** Internal decoder abstraction (`decoder_initialize`, `decoder_get_frame_info`, `decoder_copy_pixels`, metadata APIs), WIC factory/component APIs, COM lifetime semantics, critical sections.
- **Integration role:** Central adapter used by concrete decoders (e.g., GIF) to expose standard IWIC interfaces without duplicating frame/metadata/plumbing logic.
- **Risks/limitations:** `QueryCapability()` calls `Initialize()` on the same instance (stateful side effect), several metadata/color-context paths depend on backend correctness, and many operations rely on lock discipline around shared stream/decoder state.
- **Study notes:** This is the architectural hub for decode flow; when debugging codec behavior, separate backend bugs from wrapper behavior by tracing `decoder_*` callbacks vs `CommonDecoder*` interface methods.

### `sources/gaming/wine/dlls/windowscodecs/encoder.c`

- **Purpose:** Generic WIC encoder wrapper (`CommonEncoder`) and frame writer (`CommonEncoderFrame`) around format-specific `struct encoder` backends.
- **Key symbols/config:** `encoder_option_properties`, `CommonEncoderFrame_Initialize()` property-bag parsing, `WritePixels`/`WriteSource` data path, frame/file commit state (`uncommitted_frame`, `committed`).
- **Dependencies:** Internal encoder abstraction (`encoder_initialize`, `encoder_create_frame`, `encoder_write_lines`, `encoder_commit_frame`, `encoder_commit_file`), WIC metadata writer/query writer helpers, COM and locking.
- **Integration role:** Shared implementation used by multiple concrete encoders so each format backend can focus on pixel/container specifics.
- **Risks/limitations:** `CommonEncoder_Initialize()` returns `S_OK` unconditionally even if `encoder_initialize()` fails (likely behavioral bug), metadata block writer methods are stubs, and state-machine errors can surface as `WRONGSTATE/NOTINITIALIZED` in non-obvious order.
- **Study notes:** Verify initialization/commit semantics first when triaging encode failures; this layer is responsible for most API contract enforcement.

### `sources/gaming/wine/dlls/windowscodecs/fliprotate.c`

- **Purpose:** Implements `IWICBitmapFlipRotator` transform over an `IWICBitmapSource`.
- **Key symbols/config:** `FlipRotator` flags (`flip_x`, `flip_y`, `swap_xy`), option mapping in `FlipRotator_Initialize()`, rotated/flipped pixel sampling in `CopyPixels()`.
- **Dependencies:** Upstream `IWICBitmapSource`, pixel-format bpp lookup (`get_pixelformat_bpp`), WIC copy APIs, critical sections.
- **Integration role:** Utility transform component in windowscodecs pipeline (can be chained with decoders/converters/scalers).
- **Risks/limitations:** For rotate/swap-x/y paths it issues per-pixel `CopyPixels` calls (high overhead), and `<8bpp` horizontal flip/rotation is explicitly unimplemented (`E_NOTIMPL`).
- **Study notes:** Behavior is straightforward but performance-sensitive; best viewed as correctness-first implementation, not an optimized raster transform.

### `sources/gaming/wine/dlls/windowscodecs/gifformat.c`

- **Purpose:** Implements GIF decode and encode, plus GIF metadata readers (LSD/IMD/GCE/APE/comment) and GIF-specific LZW compression.
- **Key symbols/config:** Decoder vtable (`gif_decoder_*`), metadata handler vtables (`LSDReader_Vtbl`, etc.), palette handling (`copy_palette`), interlace decode path (`copy_interlaced_pixels`), encoder/frame objects (`GifEncoder`, `GifFrameEncode`), LZW state/dictionary routines.
- **Dependencies:** `ungif` (`DGifOpen`, `DGifSlurp`, `DGifCloseFile`), common decoder/encoder wrappers, metadata helper framework, WIC stream/property/query APIs.
- **Integration role:** Concrete GIF codec module plugged into generic WIC infrastructure; exports both decoder and encoder COM factories.
- **Risks/limitations:** Many metadata writer/block-writer methods are stubs, GIF extension writing is mostly TODO (`FIXME`), LZW dictionary lookup is linear (can be slow), and several metadata loaders return benign success on short/invalid reads (silent metadata drop).
- **Study notes:** Decoder path is mature and integrated with `CommonDecoder`; encoder is functional for basic indexed frames but lacks full GIF feature parity (extensions/interlace/metadata editing).

### `sources/gaming/wine/dlls/windowscodecs/icoformat.c`

- **Purpose:** Implements ICO decoder producing 32bpp BGRA frames, including both DIB-backed and PNG-backed icon images.
- **Key symbols/config:** ICO structs (`ICONHEADER`, `ICONDIRENTRY`), `ReadIcoDib()`, `ReadIcoPng()`, AND-mask alpha reconstruction, frame object `IcoFrameDecode`.
- **Dependencies:** Internal BMP-in-ICO decoder (`IcoDibDecoder_CreateInstance`/`BmpDecoder_*` helpers), PNG decoder (`PngDecoder_CreateInstance`), stream region wrapper (`IWICStream_InitializeFromIStreamRegion`), generic `copy_pixels`.
- **Integration role:** Standalone format-specific WIC decoder (`CLSID_WICIcoDecoder`) used for multi-image icon extraction.
- **Risks/limitations:** No metadata/color-context support, limited robustness for uncommon frame magics, and frame decode allocates full-frame BGRA buffers per request.
- **Study notes:** Good example of container-with-embedded-codecs design: ICO parsing selects payload type, then delegates actual bitmap decode to BMP/PNG codecs and normalizes output.

