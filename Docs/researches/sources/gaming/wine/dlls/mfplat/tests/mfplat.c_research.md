# Research: sources/gaming/wine/dlls/mfplat/tests/mfplat.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/mfplat/tests/mfplat.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/mfplat/tests/mfplat.c/chunk-75aceef0706c-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/mfplat/tests/mfplat.c/chunk-75aceef0706c-00002-of-00003_research.md` |
| 3 | 524288-607257 | `Docs/researches/chunks/sources/gaming/wine/dlls/mfplat/tests/mfplat.c/chunk-75aceef0706c-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-75aceef0706c-00001-of-00003`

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

### Chunk 2: `chunk-75aceef0706c-00002-of-00003`

## CHUNK Notes: `sources/gaming/wine/dlls/mfplat/tests/mfplat.c` (bytes 262144–524288)

- **Purpose (this chunk):** Large conformance test block for Wine’s `mfplat` behavior across Media Foundation + Direct3D interop, media-type translation, buffer semantics, and sample allocator behavior.
- **Scope caveat:** This is a **mid-file partial view** (starts/ends inside functions), so conclusions are limited to observed tests.

- **Important symbols / tested areas:**
  - `IMFDXGIDeviceManager_*`: handle lifecycle, lock/unlock semantics, cross-thread behavior, error codes (`E_HANDLE`, `E_INVALIDARG`, `MF_E_DXGI_VIDEO_DEVICE_LOCKED`, etc.).
  - `create_dxgi_sample()`, `test_xvp_process_sample()`, `test_xvp_playback_mode()`: Video Processor MFT + D3D11 sample flow; `MF_XVP_PLAYBACK_MODE` changes output-sample ownership behavior.
  - `test_MFTRegisterLocal()`, `test_MFCreateTransformActivate()`: local MFT registration/enumeration and activation basics.
  - Queue/apartment tests: `test_queue_com_state*`, `MFPutWorkItem`, `MFAllocateWorkQueueEx`.
  - Buffer APIs: `test_MFCreate2DMediaBuffer()`, `test_MFCreateMediaBufferFromMediaType()`, D3D9/11/12 surface buffer tests; lock nesting, pitch/alignment, contiguous copy, lock-flag behavior.
  - Media-type conversion matrix:
    - `MFInitMediaTypeFromWaveFormatEx`, `MFCreateWaveFormatExFromMFMediaType`
    - `MFInitAMMediaTypeFromMFMediaType`, `MFCreateAMMediaTypeFromMFMediaType`
    - `MFInitMediaTypeFromMFVideoFormat`, `MFCreateMFVideoFormatFromMFMediaType`
    - GUID/subtype mapping table `am_mf_guid_tests`.
  - Utilities: frame-rate conversion (`MFFrameRateToAverageTimePerFrame`, `MFAverageTimePerFrameToFrameRate`), format mapping (`MFMapDXGIFormatToDX9Format`, reverse), arithmetic helper (`MFllMulDiv`), shared DXGI manager lock APIs.

- **Dependencies observed:**
  - Media Foundation COM interfaces (`IMF*`, `MFT*` APIs), MF attributes/constants.
  - D3D9/DXVA2, D3D11, D3D12, DXGI formats/resources.
  - Win32 threading/process APIs (`CreateThread`, `CreateProcessA`, waits, events).
  - Wine test harness macros/helpers (`ok`, `todo_wine`, `win_skip`, `check_interface`, `EXPECT_REF`).

- **Integration role in repo:**
  - Acts as an executable compatibility contract for Wine `mfplat` implementations.
  - Encodes Windows-version quirks (`broken(...)`, `todo_wine`) so Wine can track “expected mismatch vs real regression.”

- **Risks / fragility points:**
  - Heavy reliance on exact HRESULTs, reference counts, lock recursion semantics.
  - Hardware/driver/path variability (D3D hardware vs WARP vs reference) can affect outcomes.
  - OS-version-specific behavior explicitly noted; easy to regress if “cleaned up” without preserving compatibility intent.
  - Some tests intentionally allow dual outcomes (`ok(...) || broken(...)`), which can mask subtle regressions if overused.
  - One D3D11 subresource test notes it can leave WARP device state broken.

- **Study notes (high-value takeaways):**
  - This chunk is effectively a behavioral spec for MF buffer/format conversion edge cases, not just happy-path API usage.
  - `MF_MT_DEFAULT_STRIDE` sign and `MFVideoFlag_BottomUpLinearRep` are key for top-down vs bottom-up interpretation.
  - D3D9 and D3D11 `IMF2DBuffer2` lock-flag semantics differ materially in these tests (D3D9 flags mostly ignored; D3D11 enforces read/write behavior).
  - Conversion between MF and AM/WAVEFORMAT structures is tested with many corner cases (user-data blobs, AAC specifics, MPEG headers, ambiguous subtype mappings).

### Chunk 3: `chunk-75aceef0706c-00003-of-00003`

### `sources/gaming/wine/dlls/mfplat/tests/mfplat.c` (chunk `00003/00003`)

**Purpose**
- Final third of the Wine `mfplat` conformance tests, centered on Media Foundation video media type initialization, URL-to-path conversion, 2D media buffer behavior, async work queue IDs, and the `START_TEST` orchestration.
- Validates Windows-compatible attribute population, error codes, and edge-case behavior.

**Important symbols / configuration**
- Video init test functions:
  - `test_MFInitMediaTypeFromVideoInfoHeader()`
  - `test_MFInitMediaTypeFromVideoInfoHeader2()`
  - `test_MFInitMediaTypeFromMPEG1VideoInfo()`
  - `test_MFInitMediaTypeFromMPEG2VideoInfo()`
  - `test_MFInitMediaTypeFromAMMediaType()`
- Key MF attributes under test:
  - `MF_MT_FRAME_SIZE`, `MF_MT_PIXEL_ASPECT_RATIO`, `MF_MT_INTERLACE_MODE`
  - `MF_MT_DEFAULT_STRIDE`, `MF_MT_SAMPLE_SIZE`
  - `MF_MT_FIXED_SIZE_SAMPLES`, `MF_MT_ALL_SAMPLES_INDEPENDENT`
  - MPEG-specific attrs (`MF_MT_MPEG_START_TIME_CODE`, `MF_MT_MPEG_SEQUENCE_HEADER`, `MF_MT_MPEG2_PROFILE/LEVEL/FLAGS`)
  - Aperture attrs (`MF_MT_MINIMUM_DISPLAY_APERTURE`, `MF_MT_PAN_SCAN_APERTURE`, `MF_MT_PAN_SCAN_ENABLED`)
- Format/sign semantics tested:
  - `biHeight < 0` vs `> 0` affects stride direction.
  - `biBitCount` drives implicit RGB subtype mapping when GUID is `NULL`.
  - Palette vs user-data handling for 8-bit/non-8-bit paths.
- URL parsing:
  - `test_MFCreatePathFromURL()` exercises many `file:` URL permutations and expected path normalization.
- 2D buffer helpers:
  - `check_reset_data_()`, `test_2dbuffer_copy_()`, `test_2dbuffer_copy()`
  - Verifies pitch sign, contiguous copy, and sample copy size behavior (`MF_E_BUFFERTOOSMALL`).
- Queue behavior:
  - `test_undefined_queue_id()` checks acceptance/rejection boundaries for queue IDs (e.g., `0x10000` invalid).

**Dependencies**
- COM + Media Foundation interfaces (`IMFMediaType`, `IMFMediaBuffer`, `IMF2DBuffer2`, `IMFSample`, async APIs).
- Direct3D/DXGI for surface-buffer tests (`ID3D11Device`, `ID3D11Texture2D`, `MFCreateDXGISurfaceBuffer`).
- Winetest framework macros/utilities: `ok`, `todo_wine`, `broken`, `win_skip`, `winetest_push_context`.
- Dynamically loaded MF entry points via `p...` function pointers (feature-gated tests).

**Integration role**
- Acts as parity/compatibility contract for Wine’s `mfplat` implementation against native Windows behavior.
- `START_TEST(mfplat)` wires this file into the full test suite, including child-process tests for startup/queue COM behavior and a long ordered battery of subsystem tests.

**Risks / gaps highlighted by this chunk**
- Many `todo_wine` assertions indicate known divergence from Windows behavior.
- Some checks are OS-version-sensitive (`broken(... /* Win7 */)`), so expected outcomes are not universally strict.
- Hardware/API availability causes skips (`d3d11/d3d12`, optional MF exports), reducing coverage in constrained environments.
- URL conversion cases are subtle and easy to regress due to slash/escape/hostname handling edge cases.

**Study notes**
- For implementation work, prioritize unresolved `todo_wine` blocks in video header init and palette/user-data paths.
- Track attribute lifecycle carefully: several tests assert that stale attrs must disappear (`MF_E_ATTRIBUTENOTFOUND`) after re-init.
- Review earlier chunks for helper setup (`init_functions`, GUID maps like `am_mf_guid_tests`, callback utilities) to understand full test assumptions.
