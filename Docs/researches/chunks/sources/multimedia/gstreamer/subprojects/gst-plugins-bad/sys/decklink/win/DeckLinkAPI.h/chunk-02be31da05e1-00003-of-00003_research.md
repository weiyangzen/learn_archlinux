## `DeckLinkAPI.h` (chunk `02be31da05e1-00003-of-00003`)

### Purpose
This chunk is the compatibility-heavy tail of the DeckLink COM header: it defines many **versioned interface contracts** for video/audio I/O, deck control, configuration, frame/timecode objects, callbacks, and iterator factories. It supports both C++ pure virtual declarations and C-style vtable/macros.

### Important symbols and configuration surface
- Interface families and versions:
  - `IDeckLinkInput_v9_2`, `IDeckLinkOutput_v7_6/v7_3/v7_1`
  - `IDeckLinkDeckControl_v8_1` and `IDeckLinkDeckControl_v7_9`
  - `IDeckLinkDisplayMode*`, `IDeckLinkVideoFrame*`, `IDeckLinkVideoInputFrame*`, `IDeckLinkMutableVideoFrame_v7_6`
  - `IDeckLinkInputCallback_*`, `IDeckLinkVideoOutputCallback_*`, `IDeckLinkDeckControlStatusCallback_v8_1`
  - `IDeckLinkConfiguration_v7_6`, `IDeckLinkVideoConversion_v7_6`, `IDeckLinkGLScreenPreviewHelper_v7_6`
- C API usability layer:
  - `COBJMACROS` wrappers for every method (`This->lpVtbl->Method(...)`) to call COM interfaces from C.
- COM identity/factory points:
  - `IID_*` and `CLSID_*` declarations.
  - Factory function: `IDeckLinkIterator* CreateDeckLinkIteratorInstance(void);`
- Capability/control knobs exposed through methods:
  - Mode probing (`DoesSupportVideoMode`)
  - Stream lifecycle (`Enable*`, `Disable*`, `StartStreams`, `StopStreams`, `PauseStreams`, `FlushStreams`)
  - Scheduling and clocks (`ScheduleVideoFrame`, `ScheduleAudioSamples`, `GetHardwareReferenceClock`)
  - Device configuration (`SetVideoOutputFormat`, conversion modes, analog flags, audio input format)
  - VTR/deck transport operations (play/stop/jog/shuttle/timecode/export/capture).

### Dependencies
- Strong dependency on Windows COM ABI: `IUnknown`, `HRESULT`, `REFIID`, `BSTR`, `BOOL`, ref-count semantics.
- Strong dependency on DeckLink SDK type system: many `BMD*` enums/flags/time types and cross-referenced interfaces.
- Uses callback interfaces that imply asynchronous invocation from driver/hardware threads.

### Integration role
- Acts as the ABI contract boundary between client code (e.g., capture/output plugin code) and DeckLink driver runtime on Windows.
- Enables runtime negotiation across old/new SDK generations by exposing multiple interface versions in one header.
- Provides the primitives for real-time ingest/playout, clock sync, and external deck control needed by multimedia pipelines.

### Risks and pitfalls
- ABI/version mismatch risk: selecting wrong interface version can silently drop capabilities or fail `QueryInterface`.
- Lifetime risk: manual `AddRef/Release` and callback ownership errors can leak or UAF.
- Real-time/threading risk: callback methods (`VideoInputFrameArrived`, scheduled completion callbacks) need low-latency, thread-safe handlers.
- Timebase correctness risk: multiple clock/timecode APIs with version differences can cause A/V drift if mixed incorrectly.
- Legacy surface complexity: duplicated methods across `v7_1/v7_3/v7_6/v7_9/v8_1/v9_2` increases maintenance and test matrix size.

### Study notes
- Treat this chunk as an **evolution map** of DeckLink API versions; compare signatures across versions before implementing wrappers.
- Focus first on “core pipeline” interfaces (`Input/Output`, frame types, callbacks), then deck control/configuration.
- Build a version-compat table (interface -> missing/added methods) to avoid accidental down-level assumptions.
