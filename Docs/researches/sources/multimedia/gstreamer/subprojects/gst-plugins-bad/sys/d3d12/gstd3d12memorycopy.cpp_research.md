# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12memorycopy.cpp

Source group: `group-024543-eafc712c29db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstd3d12h265dec.cpp`
- Purpose: Registers and implements `d3d12h265dec`, a D3D12-backed H.265 decoder built as a thin wrapper around `GstDxvaH265Decoder` plus shared `gst_d3d12_decoder_*` helpers.
- Important symbols/config:
  - Type macro: `GST_D3D12_DECODER_DEFINE_TYPE(...)`.
  - Decoder vfunc wiring: `open/stop/close/negotiate/decide_allocation/query/event/drain/finish/flush`.
  - DXVA hooks: `configure/new_picture/get_picture_id/start_picture/end_picture/output_picture`.
  - Registration path: `gst_d3d12_h265_dec_register(...)`, feature support check via `gst_d3d12_decoder_check_feature_support(..., GST_DXVA_CODEC_H265)`.
- Dependencies: GStreamer video decoder base classes, DXVA H.265 decoder base, D3D12 decoder utility layer, `ID3D12VideoDevice`.
- Integration role: Codec-specific façade in the D3D12 plugin stack; most heavy lifting is delegated to reusable D3D12 decoder infrastructure.
- Risks:
  - Correct ordering of parent-class drain/finish/flush vs internal drain/flush is important for EOS behavior.
  - Multi-device registration naming/rank logic (`index` suffix, rank decrement) affects plugin selection.
- Study notes: This file is primarily dispatch glue; follow `gstd3d12decoder.*` and `gstdxvah265decoder.*` for real decode behavior.

### `gstd3d12h265dec.h`
- Purpose: Public local declaration for H.265 decoder registration entrypoint.
- Important symbols/config: `gst_d3d12_h265_dec_register(...)` with device, video device, rank, and D3D11 interop flag.
- Dependencies: `gstd3d12decoder.h`, GStreamer plugin API, D3D12 video device types.
- Integration role: Called by plugin init/device-probing code to conditionally publish element instances.
- Risks: None in-file; correctness depends on caller passing matching `GstD3D12Device`/`ID3D12VideoDevice`.
- Study notes: Header is intentionally minimal; behavior is entirely in `.cpp`.

### `gstd3d12interlace.cpp`
- Purpose: Implements `d3d12interlace`, converting progressive D3D12 video to interleaved output with configurable field pattern and engine (3D/compute/auto).
- Important symbols/config:
  - Properties: `top-field-first`, `field-pattern` (`1:1`, `2:2`), `engine` (`auto`, `3d`, `compute`).
  - Core state: `GstD3D12InterlacePrivate` with `weave`, optional conversion context (`InterlaceConvCtx`), latency, engine choice.
  - Data path: `submit_input_buffer -> weave push`, `generate_output -> weave pop`, optional pre/post conversion for unsupported RGB15/16 variants.
  - Latency handling: adds one-frame latency for `1:1` pattern and reports through latency query/message.
- Dependencies: `GstD3D12BaseFilter`, `gstd3d12weaveinterlace`, D3D12 converter/pools/fence/cmd alloc APIs, Win32 D3D12 command list.
- Integration role: GPU filter in D3D12 pipelines for interlace generation while preserving D3D12 memory flow and overlay composition meta.
- Risks:
  - Threading: properties/state guarded by mutex, but event/query paths and GPU scheduling require careful race-free sequencing.
  - Resource lifetime: conversion context destructor blocks on fence wait; can stall stop/shutdown.
  - Framerate/field-order negotiation correctness is sensitive to pattern mode.
- Study notes: Focus on `set_info`, `prepare_convert`, and `convert` for performance/format corner cases.

### `gstd3d12interlace.h`
- Purpose: Declares final GObject type `GstD3D12Interlace`.
- Important symbols/config: `GST_TYPE_D3D12_INTERLACE`, `G_DECLARE_FINAL_TYPE(..., GstD3D12BaseFilter)`.
- Dependencies: `gstd3d12basefilter.h`, GStreamer type system.
- Integration role: Type exposure for element registration and class linkage.
- Risks: None in-file.
- Study notes: All runtime logic is in implementation file.

### `gstd3d12ipc.cpp`
- Purpose: Defines D3D12 IPC packet serialization/parsing helpers and Win32 string/error utilities.
- Important symbols/config:
  - Magic constant: `GST_D3D12_IPC_MAGIC_NUMBER`.
  - Packet helpers for `CONFIG`, `NEED_DATA`, `HAVE_DATA`, `READ_DONE`, `RELEASE_DATA`, `EOS`, `FIN`.
  - Header validation/resizing via `gst_d3d12_ipc_pkt_identify`.
  - UTF-8/wstring conversion and `FormatMessageW` error text helper.
- Dependencies: `gstd3d12ipc.h`, GStreamer caps serialize/parse, Win32 handle types/APIs, STL containers.
- Integration role: Shared wire protocol layer used by both IPC client and server implementations.
- Risks:
  - Binary struct packing and raw `memcpy` rely on identical ABI assumptions across peers.
  - Handle transport and caps string parsing are trust boundaries; malformed payloads can fail parsing paths.
- Study notes: Protocol is simple message framing with optional caps updates embedded in `HAVE_DATA`.

### `gstd3d12ipc.h`
- Purpose: Declares IPC protocol types, packet structs, mem layout struct, and helper APIs.
- Important symbols/config:
  - `GstD3D12IpcPktType` enum, packed `GstD3D12IpcPacketHeader`, `GstD3D12IpcMemLayout`.
  - Supported IPC formats macro `GST_D3D12_IPC_FORMATS`.
  - Commented request/response sequence documents expected client/server lifecycle.
- Dependencies: GStreamer core/video, D3D12 headers, Win32 headers, STL.
- Integration role: Contract header shared by sink/src client/server stack.
- Risks: Packed struct changes are protocol-breaking.
- Study notes: The sequence diagram is the key reference for state-machine expectations.

### `gstd3d12ipcclient.cpp`
- Purpose: Implements named-pipe IPC client that imports or copies remote D3D12 textures and exposes them as `GstSample`s.
- Important symbols/config:
  - I/O mode enum type registration: `copy` vs `import`.
  - Async Win32 overlapped I/O callbacks (`ReadFileEx`/`WriteFileEx`) and loop thread.
  - Runtime state: sample queue, imported-handle tracking, release queue, server process/fence handles, shutdown/abort/flushing flags.
  - Key functions: config parse/device switch, `HAVE_DATA` import/copy path, release handshake, FIN/EOS handling.
- Dependencies: IPC helpers, D3D12 device/queue APIs, Win32 process+handle duplication APIs, GStreamer threading/object model.
- Integration role: Backend transport for `d3d12ipcsrc`; bridges remote producer textures into local pipeline buffers.
- Risks:
  - Complex async state machine; subtle ordering issues can deadlock or leak handles.
  - `import` mode lifetime depends on downstream releasing memory; stop path uses async GC pool.
  - Cross-adapter/device mismatch handling relies on server-reported LUID and dynamic device recreation.
- Study notes: Trace `continue()` and callback transitions first; they encode protocol flow control.

### `gstd3d12ipcclient.h`
- Purpose: Public interface for IPC client object and control/data APIs.
- Important symbols/config:
  - `GstD3D12IpcIOMode` enum.
  - APIs: `new/run/get_caps/get_sample/set_flushing/stop/deinit`.
- Dependencies: `gstd3d12ipc.h`, GStreamer object system.
- Integration role: Consumed by `d3d12ipcsrc` element.
- Risks: Callers must respect lifecycle (`run` before data pulls, `stop` on teardown).
- Study notes: Header reflects a pull-style sample API over async internals.

### `gstd3d12ipcserver.cpp`
- Purpose: Implements named-pipe IPC server that publishes shared D3D12 handles and coordinates per-client ownership/release.
- Important symbols/config:
  - Connection struct holds per-client message buffers, caps cache, pending flags, held peer handles.
  - Global state tracks current sample data with `seq_num`, connection map, shutdown state.
  - Protocol handlers: `NEED_DATA`, `READ_DONE`, `RELEASE_DATA`, `FIN`, plus EOS handling.
  - Thread loop accepts new pipe connections via overlapped `ConnectNamedPipe`.
- Dependencies: IPC helpers, Win32 named pipe/overlapped APIs, D3D12 fence shared-handle creation.
- Integration role: Backend transport used by `d3d12ipcsink` to fan out frames to multiple IPC clients.
- Risks:
  - Connection/handle lifecycle correctness is critical to avoid stale shared handles and forced connection drops.
  - Shutdown logic waits for peer handle release; long-lived imports can delay termination.
- Study notes: `on_idle()` is the main dispatcher for both normal frame push and shutdown EOS orchestration.

### `gstd3d12ipcserver.h`
- Purpose: Public API for IPC server construction, frame send, stop, adapter LUID query.
- Important symbols/config: `gst_d3d12_ipc_server_new/send_data/stop/get_adapter_luid`.
- Dependencies: `gstd3d12ipc.h`, GStreamer object system.
- Integration role: Called by sink element to expose frames over IPC.
- Risks: Caller must pass shareable fence and valid handle metadata for each sample.
- Study notes: API is intentionally narrow; protocol details stay private to `.cpp`.

### `gstd3d12ipcsink.cpp`
- Purpose: `d3d12ipcsink` element exporting D3D12 textures to IPC clients.
- Important symbols/config:
  - Properties: `adapter`, `pipe-name`.
  - Caps: accepts D3D12 memory or system memory in `GST_D3D12_IPC_FORMATS`.
  - Data flow: `prepare` ensures upload/shareable resource and captures layout+NT handle; `render` computes transport PTS and calls server `send_data`.
  - Allocation: proposes D3D12 shared-heap pools when possible; fallback upload pool for non-shareable input.
- Dependencies: `gstd3d12ipcserver`, D3D12 plugin utils, GStreamer BaseSink timing/allocation APIs.
- Integration role: Producer endpoint for cross-process GPU video transport.
- Risks:
  - Clock-domain conversion logic in `render` is nuanced; wrong assumptions can skew synchronization.
  - Requires shareable resource flags; otherwise incurs copy overhead through fallback pool.
- Study notes: `gst_d3d12_ipc_upload()` is central for zero-copy vs copy behavior.

### `gstd3d12ipcsink.h`
- Purpose: Declares `GstD3D12IpcSink` type.
- Important symbols/config: `GST_TYPE_D3D12_IPC_SINK`, final type over `GstBaseSink`.
- Dependencies: GStreamer base/video/D3D12 headers.
- Integration role: Type exposure for plugin registration.
- Risks: None in-file.
- Study notes: Behavior lives in `.cpp`.

### `gstd3d12ipcsrc.cpp`
- Purpose: `d3d12ipcsrc` element consuming IPC-published D3D12 frames from a peer sink.
- Important symbols/config:
  - Properties: `pipe-name`, `processing-deadline`, `io-mode` (copy/import), `connection-timeout`.
  - BaseSrc config: live source, time format, provides/requires clock.
  - Data path: start creates client; `create()` pulls sample, converts remote/system clock PTS into local running time, updates output caps dynamically.
  - Query support: latency (from `processing-deadline`) and context.
- Dependencies: `gstd3d12ipcclient`, D3D12 plugin utils, GStreamer BaseSrc.
- Integration role: Consumer endpoint for cross-process GPU transport.
- Risks:
  - Cross-clock timestamp reconciliation can introduce jitter/drift if remote and local clocks diverge.
  - Dynamic caps updates during streaming must stay synchronized with downstream negotiation.
- Study notes: `create()` timestamp conversion and `get_caps()` lazy client startup are key behavioral points.

### `gstd3d12ipcsrc.h`
- Purpose: Declares `GstD3D12IpcSrc` type.
- Important symbols/config: `GST_TYPE_D3D12_IPC_SRC`, final type over `GstBaseSrc`.
- Dependencies: GStreamer base/video/D3D12 headers.
- Integration role: Element type declaration for plugin system.
- Risks: None in-file.
- Study notes: Implementation details are in source file.

### `gstd3d12memorycopy.cpp`
- Purpose: Core abstract transform for memory-domain transfer (`d3d12upload` and `d3d12download`), including optional D3D11 interop and staging paths.
- Important symbols/config:
  - Transfer modeling: `TransferType`, `MemoryType`, `DeviceSearchType`, queue selection enum/property.
  - Properties: `adapter`, `queue-type`, `use-staging-memory`.
  - Caps/allocation negotiation supports system, D3D12, and optionally D3D11 memory features.
  - Transform path:
    - Fast paths for D3D11<->D3D12 shared-resource copies when interop is viable.
    - Fallback to system/staging copies using `gst_d3d12_buffer_copy_into_full`.
  - Subclasses: `GstD3D12Upload` (`is_uploader=true`) and `GstD3D12Download`.
- Dependencies: GStreamer base/video/meta, D3D12 APIs, optional D3D11 APIs and fence interop, buffer pools/alloc params.
- Integration role: Foundational conversion element used broadly where memory domain transitions are needed.
- Risks:
  - Interop path complexity (fences, shared handles, device LUID matching) can degrade to fallback unexpectedly.
  - Dynamic device changes trigger reconfiguration; race/latency impacts possible in live pipelines.
  - Async fence waiter thread (D3D11 builds) introduces lifecycle synchronization requirements.
- Study notes: Start with `set_caps()` decision tree, then `transform()` fallback cascade.

### `gstd3d12memorycopy.h`
- Purpose: Declares abstract `GstD3D12MemoryCopy` base and concrete `GstD3D12Upload`/`GstD3D12Download`.
- Important symbols/config: Manual type macros for abstract base, final type declarations for upload/download.
- Dependencies: `gstbasetransform.h`.
- Integration role: Public type contract for memory copy elements.
- Risks: None in-file.
- Study notes: Private state is intentionally opaque (`GstD3D12MemoryCopyPrivate`).

### `gstd3d12mipmapping.cpp`
- Purpose: Implements `d3d12mipmapping`, converting input to supported output format and generating mip levels on GPU.
- Important symbols/config:
  - Properties: `async-depth` (in-flight command throttling), `mip-levels` (0 = max).
  - Context: converter + mip generator + command allocator pool + command list + scheduled fence queue.
  - Negotiation: format-fixation scoring logic and colorimetry/chroma transfer rules.
  - Allocation: forces D3D12 resources with UAV/RT/simultaneous-access and shared heap; sets requested mip levels.
  - Transform: optional crop handling, convert to output, barrier to shader-resource state, mip generation dispatch, fence tracking/throttling.
- Dependencies: `GstD3D12BaseFilter`, D3D12 converter/mipgen APIs, command queue/fence APIs, video crop/overlay meta.
- Integration role: Specialized GPU post-process stage producing mipmapped textures for downstream GPU consumers.
- Risks:
  - GPU state transitions/barriers must stay correct; mistakes can cause rendering hazards.
  - `async-depth=0` allows unbounded in-flight scheduling; memory/latency pressure possible.
  - Format support is intentionally restricted on src pad; negotiation failures possible with incompatible downstream.
- Study notes: `set_info()` chooses shader variant (`GRAY`, `AYUV`, `VUYA`) based on output/input alpha/format.

### `gstd3d12mipmapping.h`
- Purpose: Declares `GstD3D12MipMapping` final type.
- Important symbols/config: `GST_TYPE_D3D12_MIP_MAPPING`, type declaration over `GstD3D12BaseFilter`.
- Dependencies: `gstd3d12basefilter.h`, GStreamer.
- Integration role: Type exposure for plugin registration and linking.
- Risks: None in-file.
- Study notes: Header is declaration-only; GPU pipeline logic is in `.cpp`.

