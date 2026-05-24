# Research: sources/gaming/wine/dlls/d3dx9_36/texture.c

Source group: `group-018691-73a830b723b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3dx9_36/surface.c`

- **Purpose:** Implements D3DX9 surface image I/O and conversion paths: get image info, load surface from file/resource/memory/surface, and save surface to file/memory.
- **Important symbols/config:** `lock_surface()` / `unlock_surface()` (core lock fallback via temp surfaces), `d3dx_load_surface_from_memory()` (pixel conversion + filtering), `D3DXLoadSurfaceFrom*`, `D3DXSaveSurfaceToFile*`, `D3DXSaveSurfaceToFileInMemory`.
- **Dependencies:** Direct3D9 surface/device APIs (`LockRect`, `StretchRect`, `UpdateSurface`), utility loaders (`map_view_of_file`, `load_resource_into_memory`), internal pixel/image helpers (`d3dx_image_init`, `d3dx_load_pixels_from_pixels`, `get_format_info`).
- **Integration role:** Core bridge between decoded image data and runtime GPU surfaces; reused by higher-level texture paths (notably mip/filter generation and save/export flows).
- **Risks:** Many failures collapse to `D3DXERR_INVALIDDATA`, hiding root cause; multisampled destination path is a no-op in one helper; unsupported formats/palette defaults return `E_NOTIMPL`; behavior depends on temporary surface creation/copy success.
- **Study notes:** Trace lock fallback carefully (read path may `StretchRect` into render target, write path uses sysmem + `UpdateSurface` on unlock). Fast path in `D3DXLoadSurfaceFromSurface()` uses `StretchRect` only under strict format/alignment/filter conditions.

## `sources/gaming/wine/dlls/d3dx9_36/texture.c`

- **Purpose:** Implements texture requirement checks, creation, loading (2D/cube/volume), mip filtering, fill utilities, and texture saving.
- **Important symbols/config:** `D3DXFilterTexture()`, `check_texture_requirements()`, `d3dx9_get_mip_filter_value()`, `D3DXCreate*FromFileInMemoryEx` (2D/cube/volume core loaders), `D3DXFill*Texture`, `D3DXSaveTextureToFileInMemory`.
- **Dependencies:** D3D9 caps/format checks (`CheckDeviceFormat`, `GetDeviceCaps`), surface/volume loaders (`D3DXLoadSurfaceFromSurface`, `D3DXLoadVolumeFromVolume`), image decode/pixel conversion internals, file/resource mappers from `util.c`.
- **Integration role:** Main entry point family apps call for texture asset ingestion and serialization; centralizes default handling (`D3DX_DEFAULT`, `D3DX_FROM_FILE`), fallback format selection, and staged uploads for default-pool non-dynamic textures.
- **Risks:** Some APIs are stubs (`D3DXComputeNormalMap`, `D3DXFillVolumeTextureTX`); non-DDS save path delegates to a single top-level surface/volume representation; multiple wrappers rely on deep callee validation, so error consistency may vary.
- **Study notes:** The Ex loaders share a common pattern: decode image -> normalize requested params -> `D3DXCheck*Requirements` -> create staging/runtime texture -> load available mips -> generate remaining mips via `D3DXFilterTexture` -> optional `UpdateTexture`.

## `sources/gaming/wine/dlls/d3dx9_36/util.c`

- **Purpose:** Shared D3DX9 utility layer for format/resource/file-format mapping, image-info projection, memory/file/resource I/O helpers, and debug string helpers.
- **Important symbols/config:** `d3dformat_from_d3dx_pixel_format_id()`, inverse mapping, `d3dximage_info_from_d3dx_image()`, `map_view_of_file()`, `load_resource_into_memory()`, `write_buffer_to_file()`, `get_format_info()`.
- **Dependencies:** Internal pixel-format tables (`get_d3dx_pixel_format_info`), Windows file/resource APIs, D3DX buffer interface (`ID3DXBuffer`).
- **Integration role:** Foundational helper module used by surface/texture/volume/xfile codepaths for decoding metadata, format negotiation, and raw data acquisition.
- **Risks:** `GetFileSize` is 32-bit (large file edge case), write helper does not validate full-byte write count explicitly, unknown formats often degrade to `FIXME` + fallback enum values.
- **Study notes:** `d3dximage_info_from_d3dx_image()` has compatibility quirks (e.g., PNG/JPG BGR24 mapped to `X8R8G8B8`), which directly affects caller-visible `D3DXIMAGE_INFO`.

## `sources/gaming/wine/dlls/d3dx9_36/volume.c`

- **Purpose:** Implements D3DX9 volume load/save and conversion between memory, files/resources, and other volumes.
- **Important symbols/config:** `d3dx_load_volume_from_memory()` (internal conversion core), `D3DXLoadVolumeFromMemory/File*/Volume`, `D3DXSaveVolumeToFileInMemory/File*`.
- **Dependencies:** D3D9 volume lock/unlock APIs (`LockBox`), image decode/pixel conversion helpers (`d3dx_image_init`, `d3dx_load_pixels_from_pixels`), utility mappers from `util.c`.
- **Integration role:** 3D-texture data path complementing `surface.c`; reused by volume-texture creation/filter flows in `texture.c`.
- **Risks:** Unsupported/unknown/indexed cases return `E_NOTIMPL`; strict box validation causes `D3DERR_INVALIDCALL`/`E_FAIL` split; format/filter behavior parity with native D3DX may be sensitive around edge boxes and block alignment.
- **Study notes:** Destination box is alignment-adjusted before locking, then unaligned logical rect is re-based into locked memory; this mirrors block-compressed handling strategy used for 2D surfaces.

## `sources/gaming/wine/dlls/d3dx9_36/xfile.c`

- **Purpose:** Provides a Wine `ID3DXFile` implementation by wrapping legacy `IDirectXFile`/`dxfile` interfaces.
- **Important symbols/config:** COM wrappers `d3dx9_file`, `d3dx9_file_enum_object`, `d3dx9_file_data`; factory `D3DXFileCreate`; recursive builder `d3dx9_file_data_create`; error mapper `error_dxfile_to_d3dxfile()`.
- **Dependencies:** `dxfile.h` COM interfaces (`IDirectXFile*`, `IDirectXFileData*`), D3DX xof interfaces (`d3dx9xof.h`), Win32 COM lifetime primitives (`InterlockedIncrement/Decrement`).
- **Integration role:** Enables D3DX X-file enumeration/template registration used by higher-level mesh/content loaders expecting D3DX9 interfaces.
- **Risks:** Several methods are unimplemented (`GetEnum`, `GetFile`, `GetDataObjectById/Name`, save-object APIs, enum-template registration); `GetChild` methods do not bounds-check `id`; unknown object kinds fall back to failure.
- **Study notes:** Enumeration eagerly materializes full child trees and resolves references into concrete data nodes, so memory/lifetime behavior is deterministic but potentially heavy for large X files.

