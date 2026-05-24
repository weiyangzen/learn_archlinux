# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11screencapturedevice.cpp

Source group: `group-024537-661e6f4516bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11h265dec.cpp`
- **Purpose:** Implements `d3d11h265dec`, a DXVA-backed H.265 decoder element on top of D3D11.
- **Important symbols/config:** `GST_D3D11_DECODER_DEFINE_TYPE`, decoder virtuals (`open/close/negotiate/decide_allocation`), DXVA callbacks (`configure/new_picture/start/end/output`), runtime registration in `gst_d3d11_h265_dec_register`.
- **Dependencies:** GStreamer `GstVideoDecoder`, `GstDxvaH265Decoder`, D3D11 decoder proxy/helpers (`gstd3d11decoder` APIs), DXGI formats (`NV12`, `P010`).
- **Integration role:** Bridges generic H.265 DXVA decode flow to shared D3D11 decoder infrastructure; dynamically registers per-device element names/rank and caps based on actual profile/format/resolution support.
- **Risks:** Caps/profile logic depends on runtime GPU probing; missing interlaced D3D11 path is explicitly deferred (`#if 0` FIXME); multi-device registration and rank lowering can affect autoplugging behavior.
- **Study notes:** Registration path is the key: profile detection → max resolution probing → sink/src caps construction with features → unique type/feature naming.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11h265dec.h`
- **Purpose:** Public declaration for H.265 D3D11 decoder registration.
- **Important symbols/config:** `gst_d3d11_h265_dec_register(GstPlugin*, GstD3D11Device*, guint rank)`.
- **Dependencies:** `gstd3d11decoder.h`, plugin/device types.
- **Integration role:** Called by plugin init/registration logic to expose device-specific decoder element.
- **Risks:** None in header; behavior depends on cpp runtime probing.
- **Study notes:** Thin API surface; most behavior is internal in the `.cpp`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11ipc.cpp`
- **Purpose:** Defines IPC packet encoding/decoding utilities and small Win32/string helpers for D3D11 inter-process transport.
- **Important symbols/config:** `GstD3D11IpcPacketHeader` handling, `GST_D3D11_IPC_MAGIC_NUMBER`, builders/parsers for `CONFIG`, `NEED_DATA`, `HAVE_DATA`, `READ_DONE`, `RELEASE_DATA`, `EOS`, `FIN`.
- **Dependencies:** GStreamer caps serialization/deserialization, Win32 `HANDLE`, `FormatMessageW`, STL containers/strings.
- **Integration role:** Shared protocol layer used by both IPC client and server implementations.
- **Risks:** Uses raw `memcpy/strcpy` with trust in packet payload integrity; protocol is versionless and magic-number based only; no explicit endian/version negotiation.
- **Study notes:** `pkt_identify()` resizes buffer to full payload; all higher layers rely on this framing contract.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11ipc.h`
- **Purpose:** Declares IPC protocol types, packet structures, formats, and helper function APIs.
- **Important symbols/config:** `GstD3D11IpcPktType`, packed `GstD3D11IpcPacketHeader`, `GstD3D11IpcMemLayout`, `GST_D3D11_IPC_FORMATS`.
- **Dependencies:** GStreamer core/video/d3d11 headers, Win32, STL.
- **Integration role:** Protocol contract between `d3d11ipcsink/server` and `d3d11ipcsrc/client`.
- **Risks:** Packed structs + native types (`HANDLE`) imply ABI assumptions; cross-arch compatibility would need care.
- **Study notes:** The ASCII sequence diagram in this header is the authoritative message flow.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11ipcclient.cpp`
- **Purpose:** Implements async named-pipe IPC client that imports or copies server-exported D3D11 textures and exposes them as `GstSample`s.
- **Important symbols/config:** `GstD3D11IpcClient` GObject, `GstD3D11IpcIOMode` (`COPY`/`IMPORT`), loop thread with `ReadFileEx/WriteFileEx`, state flags (`shutdown`, `aborted`, `server_eos`, `io_pending`), sample queue/backpressure.
- **Dependencies:** Win32 overlapped I/O/events, D3D11 shared resources (`OpenSharedResource1`, `IDXGIKeyedMutex`), GStreamer buffer pools/meta/memory wrapping.
- **Integration role:** Backend engine used by `d3d11ipcsrc` for connection, protocol handling, memory import, and timestamped sample delivery.
- **Risks:** Complex concurrency (mutex + condvar + alertable waits); lifetime of imported handles/resources is subtle; drop policy (`samples.size()>2`) can discard frames; error paths can abort entire session quickly.
- **Study notes:** Core flow is `CONFIG` parse/device setup → repeated `NEED_DATA/HAVE_DATA/READ_DONE` → `RELEASE_DATA` recycling → `EOS/FIN` shutdown handshake.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11ipcclient.h`
- **Purpose:** Public API for creating/running/stopping IPC client and retrieving samples/caps.
- **Important symbols/config:** `GstD3D11IpcIOMode`, `gst_d3d11_ipc_client_new`, `get_sample`, `get_caps`, `run`, `stop`, `set_flushing`, `deinit`.
- **Dependencies:** GStreamer object model, D3D11 device, IPC protocol header.
- **Integration role:** Consumed mainly by `d3d11ipcsrc`.
- **Risks:** Caller must honor lifecycle/threading expectations around `stop` and flushing.
- **Study notes:** I/O mode choice directly changes memory semantics and stop behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11ipcserver.cpp`
- **Purpose:** Implements async named-pipe IPC server distributing shared D3D11 handles/samples to multiple clients.
- **Important symbols/config:** `GstD3D11IpcServer`, per-connection state (`configured`, `pending_have_data`, `peer_handles`, `eos`), server data snapshots (`sample/handle/layout/pts/seq_num`), event-driven loop.
- **Dependencies:** Win32 named pipes + overlapped I/O, STL maps/vectors/shared_ptr, IPC packet helpers.
- **Integration role:** Backend for `d3d11ipcsink`; fans out latest sample and tracks per-client handle ownership/release.
- **Risks:** Multi-client state correctness is critical; shutdown branch manually closes pipes when handles drained; release tracking mismatch causes forced disconnect.
- **Study notes:** `on_idle()` is the main scheduler: config new clients, feed waiting clients, or drain/send EOS during shutdown.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11ipcserver.h`
- **Purpose:** Public API for IPC server lifecycle and sample publication.
- **Important symbols/config:** `gst_d3d11_ipc_server_new`, `send_data`, `stop`, `get_adapter_luid`.
- **Dependencies:** GStreamer object types, D3D11, IPC protocol types.
- **Integration role:** Used by `d3d11ipcsink`.
- **Risks:** Caller must provide valid shared-handle layout metadata consistency.
- **Study notes:** API is intentionally minimal; transport semantics are in cpp.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11ipcsink.cpp`
- **Purpose:** GStreamer sink element exporting frames via D3D11 shared handles over IPC.
- **Important symbols/config:** Properties `adapter`, `pipe-name`, `min-buffer-size`; caps include D3D11-memory and system-memory fallback formats; prepare/render split with `prepared_sample` + `prepared_handle`.
- **Dependencies:** `GstBaseSink`, `gstd3d11ipcserver`, D3D11 buffer pools/allocation params, plugin utils (`gst_d3d11_buffer_copy_into`).
- **Integration role:** Producer side of `d3d11ipcsink`↔`d3d11ipcsrc`; normalizes inputs to shareable textures and sends timing-aware PTS to clients.
- **Risks:** If upstream buffers are incompatible, extra upload/copy path adds cost; clock conversion logic can produce warnings/edge timestamps; server creation deferred until first buffer.
- **Study notes:** Critical path is `prepare`: ensure server/device alignment, ensure shareable texture, extract NT handle/layout, then `render` publishes.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11ipcsink.h`
- **Purpose:** Type declaration for `GstD3D11IpcSink`.
- **Important symbols/config:** `GST_TYPE_D3D11_IPC_SINK`, final type over `GstBaseSink`.
- **Dependencies:** GStreamer base/video/d3d11 headers.
- **Integration role:** Plugin type exposure.
- **Risks:** None in header.
- **Study notes:** Runtime behavior entirely in `.cpp`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11ipcsrc.cpp`
- **Purpose:** GStreamer source element receiving frames from IPC server and outputting D3D11 buffers.
- **Important symbols/config:** Properties `pipe-name`, `processing-deadline`, `io-mode`, `connection-timeout`; source is live/time-format; create path maps remote timestamps to local clock/base-time.
- **Dependencies:** `GstBaseSrc`, `gstd3d11ipcclient`, D3D11 context helpers.
- **Integration role:** Consumer side of IPC pair; negotiates caps from remote and emits buffers with adjusted PTS.
- **Risks:** Clock-domain conversion can clamp to zero and warn when clocks diverge; caps negotiation is mostly remote-driven; flush/unlock interplay must be correct to avoid hangs.
- **Study notes:** `get_caps()` may block until client config arrives; `create()` is the runtime handshake between IPC timing and local pipeline timing.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11ipcsrc.h`
- **Purpose:** Type declaration for `GstD3D11IpcSrc`.
- **Important symbols/config:** `GST_TYPE_D3D11_IPC_SRC`, final type over `GstBaseSrc`.
- **Dependencies:** GStreamer base/video/d3d11 headers.
- **Integration role:** Plugin type exposure for source element.
- **Risks:** None in header.
- **Study notes:** Public behavior controlled by properties in `.cpp`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11mpeg2dec.cpp`
- **Purpose:** Implements `d3d11mpeg2dec`, a DXVA-backed MPEG-2 decoder element.
- **Important symbols/config:** Similar proxy/virtual wiring to H.265 decoder; adds `duplicate_picture` callback (codec-specific); registration checks MPEG-2 NV12 profile support.
- **Dependencies:** `GstDxvaMpeg2Decoder`, D3D11 decoder proxy infrastructure.
- **Integration role:** Device-aware hardware decode path for MPEG-2 in D3D11 plugin.
- **Risks:** Registration caps are fixed to main/simple 4:2:0 NV12 and hard-coded max resolution 1920; behavior limited by these assumptions.
- **Study notes:** Architecture mirrors `gstd3d11h265dec.cpp`; codec differences mostly in DXVA class callbacks and caps/profile constraints.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11mpeg2dec.h`
- **Purpose:** Public declaration for MPEG-2 decoder registration.
- **Important symbols/config:** `gst_d3d11_mpeg2_dec_register`.
- **Dependencies:** `gstd3d11decoder.h`.
- **Integration role:** Plugin registration hook.
- **Risks:** None in header.
- **Study notes:** Thin wrapper header only.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11overlay.cpp`
- **Purpose:** Implements `d3d11overlay` filter that exposes render target view to app code via signal for custom drawing.
- **Important symbols/config:** Signals `draw` (returns whether rendered) and `caps-changed`; fallback pool for inputs lacking RTV; transform-in-place path with optional copy-back.
- **Dependencies:** `GstD3D11BaseFilter`, D3D11 memory APIs, buffer pool/allocation params.
- **Integration role:** Application hook point for GPU overlay rendering inside pipeline.
- **Risks:** Signal callback runs under device lock; heavy/slow callbacks can stall pipeline; fallback copy path adds overhead and potential format/size constraints.
- **Study notes:** Rendering contract: element maps target D3D11 memory, emits `draw(device, rtv, pts, duration)`, and may copy fallback result back.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11overlay.h`
- **Purpose:** Type declaration for `GstD3D11Overlay`.
- **Important symbols/config:** Final type on `GstD3D11BaseFilter`.
- **Dependencies:** `gstd3d11basefilter.h`.
- **Integration role:** Plugin API surface for overlay element.
- **Risks:** None in header.
- **Study notes:** Signal/API details are documented in `.cpp`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11overlaycompositor.cpp`
- **Purpose:** GPU compositor for `GstVideoOverlayCompositionMeta` rectangles onto D3D11 render targets.
- **Important symbols/config:** `GstD3D11OverlayCompositor` private shader pipeline, `GstD3D11CompositionOverlay` cache entries (rect→texture/srv/vertex buffer), upload/update/draw routines.
- **Dependencies:** D3D11 shaders/states/buffers, plugin shader utils, video overlay composition APIs.
- **Integration role:** Reusable helper used by d3d11 elements needing subtitle/overlay-composition blending.
- **Risks:** Overlay cache identity uses pointer equality of rectangle objects; state setup assumes BGRA-like ARGB upload path for non-D3D11 overlay buffers; shader selection for premultiplied flag must match content.
- **Study notes:** Flow is meta scan → create/reuse overlay GPU resources → prune stale entries → draw each overlay quad with blend state.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11overlaycompositor.h`
- **Purpose:** Declares compositor object and APIs.
- **Important symbols/config:** `new`, `upload`, `update_viewport`, `draw`, `draw_unlocked`.
- **Dependencies:** GstObject, GStreamer video types, D3D11.
- **Integration role:** Shared internal utility interface.
- **Risks:** Mixed old-style GObject macros/manual structs; callers must respect locking for `_draw_unlocked`.
- **Study notes:** `draw()` acquires device lock internally; `_draw_unlocked()` expects caller already synchronized.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11pluginutils.cpp`
- **Purpose:** Central utility module for D3D11 plugin: enums, caps sizing, vendor detection, HDR metadata conversion, buffer helpers, shader accessors.
- **Important symbols/config:** Enum GTypes (`alpha`, `msaa`, `sampling`), `_gst_d3d11_texture_max_dimension`, buffer copy/map helpers, shader getter family (`get_pixel_shader_*`, `get_vertex_shader_*`), `gst_d3d11_sampling_method_to_native`.
- **Dependencies:** GStreamer D3D11 private APIs, `gstd3dshader`, Win32/DirectXMath/D3D11.
- **Integration role:** Widely shared by multiple D3D11 elements for common behavior and avoiding duplicated low-level code.
- **Risks:** Feature-level and format assumptions in helpers; fallback CPU copy path can be expensive; shader token caching and compiled blob availability are hard dependencies.
- **Study notes:** This file is foundational; understanding memory copy/map helpers and shader getters unlocks much of the D3D11 subsystem behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11pluginutils.h`
- **Purpose:** Public/internal declarations for plugin utility enums and helper APIs.
- **Important symbols/config:** Vendor enum, alpha/MSAA/sampling enums + GTypes, buffer utility APIs, shader getter APIs.
- **Dependencies:** GStreamer D3D11 public/private headers.
- **Integration role:** Shared include for many D3D11 plugin components.
- **Risks:** Private-header dependencies (`*-private.h`) indicate this is internal plugin API, not stable external ABI.
- **Study notes:** Header maps the utility surface; implementation details are in `.cpp`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11screencapture.cpp`
- **Purpose:** Abstract base class for D3D11 screen capture backends plus monitor lookup helpers.
- **Important symbols/config:** Virtual dispatch wrappers (`prepare/get_size/unlock/do_capture/show_border`), helper functions to locate primary/nth/specific monitor via DXGI.
- **Dependencies:** GstObject class system, DXGI factory/adapter/output enumeration, Win32 monitor APIs.
- **Integration role:** Backend abstraction under concrete screen capture source implementations.
- **Risks:** Helper functions depend on DXGI enumeration order and monitor matching logic; backend subclasses must implement core virtuals correctly.
- **Study notes:** This file contains infrastructure, not capture algorithm; real capture happens in subclass `do_capture`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11screencapture.h`
- **Purpose:** Declares abstract screen capture class contract and helper APIs/constants.
- **Important symbols/config:** Flow constants (`EXPECTED_ERROR`, `SIZE_CHANGED`, `UNSUPPORTED`), `ShaderResource` struct, virtual method signatures.
- **Dependencies:** GStreamer, D3D11 interfaces.
- **Integration role:** Defines backend plugin contract for D3D11 capture sources.
- **Risks:** Virtual contract is broad (sync, capture, border rendering); subclasses must maintain threading/error semantics.
- **Study notes:** Good entry for understanding backend interface requirements before reading concrete implementations.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11screencapturedevice.cpp`
- **Purpose:** Implements `GstDevice` + `GstDeviceProvider` for discoverable D3D11 screen capture monitor devices.
- **Important symbols/config:** Device property `monitor-handle`; provider probe enumerates DXGI adapters/outputs, resolves monitor names/types, builds device caps/properties.
- **Dependencies:** DXGI enumeration, Win32 display config APIs (`QueryDisplayConfig`, `DisplayConfigGetDeviceInfo`), GStreamer device/provider APIs.
- **Integration role:** Enables device discovery UX (`gst-device-monitor`, auto selection) for `d3d11screencapturesrc`.
- **Risks:** Heavy dependence on Windows display APIs and friendly-name availability; fallback naming used when monitor metadata missing.
- **Study notes:** Probe path enriches properties with monitor coordinates, adapter LUID/description, output technology, and primary flag.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d11/gstd3d11screencapturedevice.h`
- **Purpose:** Type declarations for screen capture device and provider.
- **Important symbols/config:** `GstD3D11ScreenCaptureDevice`, `GstD3D11ScreenCaptureDeviceProvider`.
- **Dependencies:** GStreamer and plugin utils headers.
- **Integration role:** Registration/types used by plugin device discovery.
- **Risks:** None in header.
- **Study notes:** Minimal declaration layer; behavior is all in provider probe implementation.

