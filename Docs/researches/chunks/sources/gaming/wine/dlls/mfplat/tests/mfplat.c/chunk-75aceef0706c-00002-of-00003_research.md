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
