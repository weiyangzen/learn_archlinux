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
