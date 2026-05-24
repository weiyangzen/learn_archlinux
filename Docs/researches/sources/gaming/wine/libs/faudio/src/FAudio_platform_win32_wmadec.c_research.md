# Research: sources/gaming/wine/libs/faudio/src/FAudio_platform_win32_wmadec.c

Source group: `group-020043-250cc37ebbba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/faudio/src/FAudio_internal_simd.c`

- **Purpose:** CPU-specialized DSP primitives for FAudio: PCM-to-float conversion, linear resampling, gain, and channel mixing; selects scalar/SSE2/NEON implementations at runtime.
- **Important symbols/config:** `NEED_SCALAR_CONVERTER_FALLBACKS`, `HAVE_SSE2_INTRINSICS`, `HAVE_NEON_INTRINSICS`; scale constants `DIVBY128`, `DIVBY32768`, `DIVBY8388607`; fixed-point resample macros (`FIXED_*`) from internal headers; function-pointer dispatch via `FAudio_INTERNAL_InitSIMDFunctions`.
- **Dependencies:** `FAudio_internal.h`; SSE2 intrinsics (`emmintrin.h`) and AArch64 NEON (`arm_neon.h`); platform layer provides `hasSSE2/hasNEON`.
- **Integration role:** Central hot path for voice decode/mix/update. Other engine code calls the exported function pointers (`FAudio_INTERNAL_Convert_*`, `FAudio_INTERNAL_Resample*`, `FAudio_INTERNAL_Amplify`, `FAudio_INTERNAL_Mix_Generic`) after init.
- **Risks:** pointer/alignment-heavy SIMD code is brittle; reverse-walk converter logic is hard to modify safely; S32->F32 intentionally drops 8 LSBs (precision/perceptual tradeoff); NEON path uses scalar generic mix (no NEON generic mixer), so ARM may underperform for matrix-heavy cases.
- **Study notes:** Keep scalar/SIMD numerical behavior aligned when changing formulas. Validate with per-format bit-exact/near-equal tests and stress unaligned buffers/small tail sizes.

## `sources/gaming/wine/libs/faudio/src/FAudio_operationset.c`

- **Purpose:** Implements deferred “operation sets” (batched voice state changes) to emulate XAudio-style commit semantics.
- **Important symbols/config:** `FAudio_OPERATIONSET_Type`; linked-list node `FAudio_OPERATIONSET_Operation`; queue/commit/execute APIs (`FAudio_OPERATIONSET_Queue*`, `Commit`, `CommitAll`, `Execute`, `Clear*`).
- **Dependencies:** `FAudio_internal.h`; voice control APIs (`FAudioVoice_*`, `FAudioSourceVoice_*`); engine allocators (`pMalloc/pFree`) and mutex (`operationLock`).
- **Integration role:** Frontend API queues ops under lock; audio/update thread later moves queued ops to committed list and executes them atomically-ish via `FAUDIO_COMMIT_NOW`.
- **Risks:** `QueueOperation` appends in O(n) (can degrade with many queued ops); no explicit allocation failure handling in queue path; execution occurs while holding `operationLock`, so long-running API calls could increase lock contention.
- **Study notes:** When adding new deferred operations, update enum, union payload, `ExecuteOperation`, `DeleteOperation`, and voice-clear logic (`RemoveFromList`) together.

## `sources/gaming/wine/libs/faudio/src/FAudio_platform_win32.c`

- **Purpose:** Win32 backend for device enumeration, WASAPI render thread, synchronization/thread wrappers, I/O streams, and XNA Song playback via Media Foundation.
- **Important symbols/config:** `FAUDIO_WIN32_PLATFORM`; global `device_enumerator` refcounted via `FAudio_PlatformAddRef/Release`; `FAudioWin32PlatformData`; render thread `FAudio_AudioClientThread`; SIMD init in `FAudio_PlatformInit`.
- **Dependencies:** Win32/COM/WASAPI (`IAudioClient`, `IMMDevice*`), Media Foundation (`IMFSourceReader`), and FAudio internals (`FAudio_INTERNAL_UpdateEngine`, alloc/log/mutex wrappers).
- **Integration role:** Bridge between FAudio engine and OS audio stack; also hosts optional high-level XNA Song APIs (`XNA_*`) reusing FAudio voices.
- **Risks:** resource lifecycle complexity (thread/event/client handles); `PlatformQuit` does not visibly free platform struct or close all handles in this TU; heavy reliance on `FAudio_assert` means many runtime failures are fatal in debug-style builds; device invalidation exits render loop without automatic recovery.
- **Study notes:** Device index remapping intentionally places default render device at logical index 0 to mimic XAudio behavior; verify this when debugging “wrong device selected” reports.

## `sources/gaming/wine/libs/faudio/src/FAudio_platform_win32_wmadec.c`

- **Purpose:** Media Foundation transform wrapper for WMA/XMA decode to float PCM when `HAVE_WMADEC` is enabled.
- **Important symbols/config:** `FAudioWMADEC` state (`decoder`, optional `output_sample`, input/output cursors); `FAudio_WMADEC_init/free/end_buffer`; decode callback `FAudio_INTERNAL_DecodeWMAMF`.
- **Dependencies:** MF transform COM APIs (`IMFTransform`, `IMFSample`, `IMFMediaType`), FAudio source-voice decode hooks (`voice->src.decode`), and codec IDs (WMA2/3/Lossless/XMA2 GUID paths).
- **Integration role:** Installed per source voice for supported compressed formats; feeds decoder incrementally and fills engine decode cache on demand.
- **Risks:** output buffer can grow large (stores cumulative decoded bytes); many decode failures are asserted rather than recovered; codec “fake private data” for WMA2/3 is fragile/format-sensitive; pointer-cast writes into byte arrays may be alignment-sensitive on stricter architectures.
- **Study notes:** Key control flow is “push input until accepted” + “pull output until need-more-input”; EOS/DRAIN message sequencing is critical for clean teardown and end-of-buffer behavior.

## `sources/gaming/wine/libs/faudio/src/matrix_defaults.inl`

- **Purpose:** Static default channel-mix coefficient table for source-channel × destination-channel combinations (1..8), generated from real XAudio2 output matrices.
- **Important symbols/config:** 8x8 matrix-of-matrices literal; comment includes generator program and method.
- **Dependencies:** Included by mixer/default-routing logic elsewhere (not in this file) expecting XAudio2-compatible coefficients and channel ordering.
- **Integration role:** Fallback/default output matrix when app does not provide explicit coefficients.
- **Risks:** opaque large literal is hard to audit manually; tied to assumed speaker/channel conventions and Windows/XAudio behavior; regeneration process is external/manual.
- **Study notes:** Treat as data artifact, not hand-edited logic. If channel mapping policy changes, regenerate from authoritative runtime behavior using the documented snippet.

## `sources/gaming/wine/libs/faudio/src/stb.h`

- **Purpose:** Trimmed vendored subset of `stb.h` utility header used by FAudio (not full upstream feature set).
- **Important symbols/config:** requires exactly one `#define STB_DEFINE` translation unit; optional `STB_MEMCPY_OVERRIDE` redirects `memcpy` to `FAudio_memcpy`; exposed utilities include `stb_swap`, LCG RNG, and MT RNG (`stb_rand`, `stb_frand`).
- **Dependencies:** Standard C types/functions plus FAudio memory wrappers when overrides are enabled.
- **Integration role:** Provides lightweight utility implementations without external library linkage.
- **Risks:** single-header/`STB_DEFINE` pattern can cause ODR/multiple-definition issues if misused; global RNG state is process-global and not thread-safe; vendored fork can diverge from upstream bugfixes/security hardening.
- **Study notes:** This file is intentionally pruned and patched; when upgrading, compare local overrides/macros carefully to avoid breaking FAudio allocator and symbol expectations.

