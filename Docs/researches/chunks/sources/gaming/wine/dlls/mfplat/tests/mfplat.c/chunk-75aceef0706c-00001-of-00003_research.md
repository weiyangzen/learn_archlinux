### `sources/gaming/wine/dlls/mfplat/tests/mfplat.c` (chunk `00001/00003`)

**Purpose**
- Large Wine conformance test suite for `mfplat` (Media Foundation platform): validates API behavior, object lifetimes, async/event semantics, media type rules, stream/file handling, scheduler/work-queue behavior, clock/time-source math, and DXGI/D3D interop.
- Encodes Windows-version quirks via `todo_wine`, `broken(...)`, and dynamic feature checks, so Wine can match native behavior across Vista/7/8+/10 variations.

**Important symbols / configuration**
- Runtime capability switches and dynamic imports:
- `init_functions()` loads many entry points from `mfplat.dll`, `d3d11.dll`, `d3d12.dll`, `ole32.dll`, `rtworkq.dll` into `p...` function pointers.
- `is_win8_plus` is inferred from presence of `MFPutWaitingWorkItem`.
- Core test helpers:
- COM/refcount helpers: `EXPECT_REF`, `get_refcount`, `check_interface`, `check_service_interface`.
- Attribute/media-type validators: `struct attribute_desc`, `ATTR_*` macros, `check_attributes_()`.
- Async harness: `struct test_callback`, callback vtables, `wait_async_callback_result()`, `get_event()`.
- GPU readback utilities:
- D3D9: `d3d9_surface_readback`, `get/put_d3d9_*`.
- D3D11: `d3d11_resource_readback`, `get/put_d3d11_*`.
- Test data/config tables:
- `image_size_tests[]` (format-specific expected size/pitch/plane behavior).
- Inline media-type expectation tables in `test_compressed_media_types()`.

**Dependencies**
- Heavy Win32/COM/MF surface: `mfapi.h`, `mfidl.h`, `mfreadwrite.h`, `mfmediaengine.h`, `rtworkq.h`, property APIs, event queue APIs.
- Graphics interop coverage: D3D9 + D3D11 + D3D12 + DXGI + DXVA headers.
- Test media resources loaded from module `RT_RCDATA` via `load_resource()` (e.g., `test.mp4`, `test-h264.mp4`, etc.).
- Some flows are backend/environment dependent (explicitly mentions gstreamer-dependent paths under Wine).

**Integration role**
- Acts as executable spec for Wine’s `mfplat` behavior: startup/shutdown lock accounting, async scheduling, source resolver semantics, bytestream behavior, media buffer/sample contracts, format conversions, and event queue semantics.
- Provides regression coverage for subtle compatibility contracts (error codes, refcounts, queue semantics, timing/event ordering).

**Risks / fragile areas**
- Timing-sensitive tests (`Sleep`, wait timeouts, async callbacks) can be flaky under load/CI.
- Global mutable state (`bytestream_closed`, `expect_locks`, `periodic_counter`, lock counters) can increase coupling between tests.
- Environment/OS-version variability is high; many cases rely on `broken(...)` and `todo_wine`.
- Tests touch file system, temporary files, registration APIs (`MFTRegister`), and media parsing; permission or backend differences can skip/fail paths.
- Chunk ends mid-function (`test_dxgi_device_manager`), so later cleanup/assertions and remaining test families are not visible in this slice.

**Study notes**
- Read by thematic clusters:
1. Infrastructure/helpers first (`check_*`, callback structs, dynamic loader).
2. Startup/work-queue/lock-count lifecycle (`test_startup`, `test_startup_counts`, scheduled/serial/periodic queue tests).
3. Media object semantics (`test_media_type`, `test_attributes`, `test_sample`, buffers/legacy wrappers).
4. Source resolution and media-source event flow (`test_source_resolver`, `test_compressed_media_types`).
5. Format/size math (`test_MFCalculateImageSize`, `test_MFGetPlaneSize`, wave-format conversion).
6. Interop tests (D3D readback helpers and DXGI device manager section, continued in later chunks).
