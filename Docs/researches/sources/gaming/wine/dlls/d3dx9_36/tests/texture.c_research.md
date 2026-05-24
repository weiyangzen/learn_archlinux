# Research: sources/gaming/wine/dlls/d3dx9_36/tests/texture.c

Source group: `group-018694-003af9dcfcfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/d3dx9_36/tests/texture.c`

- **Purpose:** Large conformance/regression suite for D3DX9 texture APIs (2D/cube/volume), covering requirement normalization, creation, filtering, filling, file/memory load-save paths, compressed formats (DXT), mip handling, and texture-shader execution.
- **Important symbols/configuration:** Global capability gates `has_2d_dxt1/3/5`, `has_cube_dxt5`, `has_3d_dxt3`; tolerance helpers (`ADMITTED_ERROR`, `compare_color`, `pixel_4bpp_max_channel_diff`); descriptor/miplevel validators (`check_surface_desc`, `check_*_level_desc`, `check_texture_mip_levels`); readback utilities (`surface_readback`, `get_*_readback`); many `test_*` entry points plus `START_TEST(texture)`.
- **Dependencies:** `wine/test.h` harness (`ok`, `todo_wine`, `skip`), D3D9/D3DX9 (`d3dx9tex.h`), embedded image fixtures/helpers (`d3dx9_test_images.h`), resource IDs (`resources.h`), Win32 window/device creation.
- **Integration role:** Primary verification surface for `d3dx9_36` texture behavior parity with native DirectX across API edges and format conversions; exercises both API return semantics and actual pixel results after transforms/codec operations.
- **Risks / fragility points:** Heavy hardware-capability branching (NPOT, autogen mipmaps, compressed format support), architecture-specific expected data (32-bit vs 64-bit paths), lossy codec tolerance issues (notably JPEG), and many `todo_wine` markers indicating known Wine/native deltas.
- **Study notes:** Focus first on helper assertions/readback flow, then on requirement-check APIs (`D3DXCheck*Requirements`), then file/memory loaders with mip-skip bits, and finally texture-shader tests (`D3DXCreateTextureShader`, `D3DXFill*TX`) since they validate constant-table semantics and runtime fill behavior.

## FILE: `sources/gaming/wine/dlls/d3dx9_36/tests/volume.c`

- **Purpose:** Focused tests for D3DX volume operations: loading raw memory into volumes, loading image files/memory into volumes, saving volumes to multiple formats, and filter-kernel correctness.
- **Important symbols/configuration:** Validation macros `check_release`, `check_pixel_4bpp`, `check_pixel_8bpp`; core tests `test_D3DXLoadVolumeFromMemory`, `test_D3DXLoadVolumeFromFileInMemory`, `test_d3dx_save_volume_to_file`, `test_image_filters`; custom fill callback `fill_func_volume`; quadrant/slice verification helper `check_volume_readback_slice_quadrants`.
- **Dependencies:** Same D3D9/D3DX9 test stack plus fixture arrays and helper utilities from `d3dx9_test_images.h` (`set_box`, `check_test_readback`, `volume_readback`, expected filtered outputs).
- **Integration role:** Complements `texture.c` by validating 3D-volume-specific data paths and serialization semantics (including DDS depth/volume flags and depth=1 edge behavior).
- **Risks / fragility points:** Filter outputs differ by platform/word size (explicit 32-bit alternates), strict box validation cases, temporary file I/O timing/cleanup, and some `todo_wine` expectations for formats/features not yet matched.
- **Study notes:** The most instructive parts are (1) invalid-call matrix for `D3DXLoadVolumeFrom*`, (2) DDS header assertions when saving sub-volume boxes, and (3) side-by-side expected outputs for `POINT/LINEAR/TRIANGLE/BOX` filters.

## FILE: `sources/gaming/wine/dlls/d3dx9_36/tests/xfile.c`

- **Purpose:** Unit tests for D3DX X-file parser/enumerator APIs (`ID3DXFile`), focused on template registration validity, object lock/unlock behavior, object naming semantics, and template type parsing quirks.
- **Important symbols/configuration:** Embedded X-file text fixtures for bad headers/versions/types/float sizes and valid templates/objects; tests `test_templates`, `test_lock_unlock`, `test_getname`, `test_type_index_color`.
- **Dependencies:** `d3dx9.h`, `d3dx9xof.h`, and Wine test macros; no D3D device setup needed (pure parser/COM behavior checks).
- **Integration role:** Guards non-rendering D3DX subsystem compatibility (template parsing and object model behavior) that can affect asset import pipelines.
- **Risks / fragility points:** Strict parser/error-code expectations can break on small behavior changes; tests assert nuanced differences (e.g., unnamed object returns length `1` with null terminator, and `indexColor` accepted while `IndexColor` rejected).
- **Study notes:** Key compatibility detail is divergence from older `d3dxof` behavior in `GetName` for unnamed objects and case-sensitive parsing of template type aliases.

