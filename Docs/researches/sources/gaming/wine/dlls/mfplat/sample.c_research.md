# Research: sources/gaming/wine/dlls/mfplat/sample.c

Source group: `group-019017-03f0532c0648`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mfplat/sample.c`

### Purpose
Implements Media Foundation sample primitives in Wine `mfplat`:
- `IMFSample` / `IMFTrackedSample` object creation and behavior (`MFCreateSample`, `MFCreateTrackedSample`).
- `IMFVideoSampleAllocatorEx` + callback plumbing (`MFCreateVideoSampleAllocatorEx`) for pooled video sample allocation backed by system memory, D3D9 surfaces, or D3D11 textures.

### Important Symbols and Configuration
- Core structs:
  - `struct sample`: attribute store + sample buffers + sample timing/flags + tracked-sample callback state.
  - `struct sample_allocator`: allocator interfaces, D3D manager handles, frame descriptor, sample queues, callback, lock.
  - `struct queued_sample`: list node wrapping `IMFSample *`.
- Sample property flags:
  - `SAMPLE_PROP_HAS_DURATION`, `SAMPLE_PROP_HAS_TIMESTAMP` control `GetSampleDuration/GetSampleTime` error behavior.
- Key exported constructors:
  - `MFCreateSample()`
  - `MFCreateTrackedSample()`
  - `MFCreateVideoSampleAllocatorEx()`
- Buffer operations:
  - `sample_ConvertToContiguousBuffer()`, `sample_CopyToBuffer()`, `sample_copy_to_buffer()`, `sample_get_total_length()`.
- Allocator lifecycle:
  - `sample_allocator_initialize()`, `sample_allocator_allocate_sample()`, `sample_allocator_release_samples()`, `sample_allocator_UninitializeSampleAllocator()`.
- Allocator config via MF attributes/media type:
  - Reads `MF_MT_FRAME_SIZE`, `MF_MT_SUBTYPE`, `MF_SA_BUFFERS_PER_SAMPLE`, `MF_SA_D3D11_USAGE`, `MF_SA_D3D11_BINDFLAGS`, sharing flags (`MF_SA_D3D11_SHARED*`).
  - Maps DX9 subtype to DXGI with `MFMapDX9FormatToDXGIFormat()`.

### Dependencies
- Internal Wine MF helpers: `mfplat_private.h`, attribute helper functions (`attributes_*`, `init_attributes_object`, `clear_attributes_object`, `mf_array_reserve`).
- Runtime work queue/tracking: `rtworkq.h`, `RtwqCreateAsyncResult`, `RtwqInvokeCallback`.
- Graphics stacks:
  - D3D9/DXVA2 path: `IDirect3DDeviceManager9`, `IDirectXVideoProcessorService`, `MFCreateDXSurfaceBuffer`.
  - D3D11/DXGI path: `IMFDXGIDeviceManager`, `ID3D11Device`, `MFCreateDXGISurfaceBuffer`.
  - Fallback software 2D buffers: `MFCreate2DMediaBuffer`.
- Wine list utilities + Win32 synchronization (`CRITICAL_SECTION`).

### Integration Role
- Serves as foundational MF sample implementation used by higher-level decoders/transforms/renderers.
- Allocator provides reusable frame sample pool with “in-use vs free” tracking.
- `IMFTrackedSample` + allocator async callback (`sample_allocator_tracking_callback_Invoke`) drives sample return-to-pool when client releases samples.
- Notifier hook (`IMFVideoSampleAllocatorNotify_NotifyRelease`) allows pipeline components to react when samples are freed.

### Risks / Edge Cases
- Threading correctness is lock-dependent; most mutable shared state is protected by `CRITICAL_SECTION`, but behavior relies on strict refcount/queue invariants.
- Tracking callback invocation in `sample_tracked_Release()` can fail if RT work queue not initialized; warning only, so pool return signaling may degrade.
- `sample_CopyToBuffer()` sets current length even when copy path errors; callers must check `HRESULT`.
- Media type comparison in `sample_allocator_set_media_type()` is minimal (frame size + subtype `Data1`), so nuanced media-type differences may be ignored.
- Potential allocation partial-success behavior: initialize loop tolerates per-sample failures and returns last `hr`; pool may be smaller than requested.

### Study Notes
- Two sample vtables matter: normal (`samplevtbl`) vs tracked (`sample_tracked_vtbl`, custom `Release` path).
- Key allocator semantics:
  - Free sample handed out without `AddRef`; later callback path adds ref when returning to free list to balance ownership.
  - “Cold samples” (`cold_sample_count`) represent capacity not yet materialized; created lazily when free list empties.
- To trace pool behavior, follow:
  1. `AllocateSample()` queue transition free→used.
  2. Tracked release invoking allocator callback.
  3. `tracking_callback_Invoke()` transition used→free + notify release.

