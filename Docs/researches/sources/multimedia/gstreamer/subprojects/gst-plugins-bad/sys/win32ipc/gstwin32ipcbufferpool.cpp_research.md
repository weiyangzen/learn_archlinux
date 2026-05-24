# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/win32ipc/gstwin32ipcbufferpool.cpp

Source group: `group-024616-1fb72f2c5f43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstwin32ipc.cpp`
- **Purpose:** Registers `GstWin32IpcLeakyType` as a GObject enum type for properties/signals.
- **Important symbols/config:** `gst_win32_ipc_leaky_type_get_type()`, enum values `NONE/UPSTREAM/DOWNSTREAM`, `std::call_once` for thread-safe lazy registration.
- **Dependencies:** GLib type system (`g_enum_register_static`), C++ `<mutex>`.
- **Integration role:** Shared enum type used by base src/sink/server/client queue behavior properties.
- **Risks:** Minimal; static registration correctness depends on enum/value order matching header.
- **Study notes:** Confirms API marked “Since: 1.28”.

## `gstwin32ipc.h`
- **Purpose:** Declares shared leaky-policy enum and exported GType macro/function.
- **Important symbols/config:** `GstWin32IpcLeakyType`, `GST_TYPE_WIN32_IPC_LEAKY_TYPE`.
- **Dependencies:** `<gst/gst.h>` and GLib type declarations.
- **Integration role:** Common contract between plugin elements and transport internals.
- **Risks:** ABI-sensitive enum ordering.
- **Study notes:** C API wrapped in `G_BEGIN_DECLS` for C/C++ interoperability.

## `gstwin32ipcbasesink.cpp`
- **Purpose:** Abstract sink base implementing IPC server lifecycle, queueing policy, timing conversion, metadata serialization, EOS signaling.
- **Important symbols/config:** Properties `pipe-name`, `leaky-type`, `max-buffers`, `wait-for-connection`, `current-level-buffers`, `num-clients`; virtual `upload()` call in subclass; `gst_win32_ipc_server_send_data`.
- **Dependencies:** `GstBaseSink`, `GstWin32IpcServer`, GLib object/property/signals, C++ mutex/condition_variable.
- **Integration role:** Core producer-side control plane used by `win32ipcsink` and `win32ipcvideosink`.
- **Risks:**  
  - Locking and async notify interactions are complex (server thread vs object thread).  
  - Timing conversion between monotonic/system clock domains can drift if clock assumptions break.  
  - `wait-for-connection` can block pipeline if no clients.
- **Study notes:** Sends null payload on EOS as explicit stream-end marker; exports provided/required clock flags.

## `gstwin32ipcbasesink.h`
- **Purpose:** Declares abstract base sink type and subclass hook.
- **Important symbols/config:** `GstWin32IpcBaseSinkClass::upload(...)`.
- **Dependencies:** `GstBaseSink`.
- **Integration role:** Extension point for format-specific upload/copy behavior.
- **Risks:** Subclass must return valid `uploaded` buffer/size ownership correctly.
- **Study notes:** Uses legacy type macros rather than `G_DECLARE_*`.

## `gstwin32ipcbasesrc.cpp`
- **Purpose:** Abstract source base implementing IPC client lifecycle, sample pulling, latency query, caps propagation, timestamp rebasing.
- **Important symbols/config:** Properties `pipe-name`, `processing-deadline`, `leaky-type`, `max-buffers`, `current-level-buffers`; methods `start/stop/unlock/create/get_caps/query`.
- **Dependencies:** `GstBaseSrc`, `GstWin32IpcClient`, GLib/GStreamer clock and caps APIs, C++ mutex.
- **Integration role:** Core consumer-side logic reused by generic/video source elements.
- **Risks:**  
  - `get_caps()` references `client` but calls `gst_win32_ipc_client_get_caps(priv->client)` (not local ref), creating potential race if client changes.  
  - Clock conversion path for non-monotonic clock depends on current clock readings and can produce jitter.  
  - Source is live and can block in client fetch path.
- **Study notes:** Posts latency message when `processing-deadline` changes; dynamically updates src caps from incoming samples.

## `gstwin32ipcbasesrc.h`
- **Purpose:** Declares abstract base src type.
- **Important symbols/config:** Type macros and `gst_win32_ipc_base_src_get_type()`.
- **Dependencies:** `GstBaseSrc`.
- **Integration role:** Base for `win32ipcsrc` and `win32ipcvideosrc`.
- **Risks:** No subclass virtuals here; behavior centralized in cpp.
- **Study notes:** Includes autoptr cleanup helper.

## `gstwin32ipcbufferpool.cpp`
- **Purpose:** Custom `GstBufferPool` allocating MMF-backed buffers via Win32 IPC allocator.
- **Important symbols/config:** `set_config` validates caps/size; optional `GST_BUFFER_POOL_OPTION_VIDEO_META`; pool `start/stop` toggles allocator active state.
- **Dependencies:** `GstBufferPool`, `GstVideoInfo`, `GstWin32IpcAllocator`.
- **Integration role:** Shared fallback pool used by sink elements to upload non-IPC memory into IPC memory.
- **Risks:** Misconfigured caps/size returns failure; allocator activation failures propagate pipeline errors.
- **Study notes:** Supports non-video buffers too, but video path adds `GstVideoMeta`.

## `gstwin32ipcbufferpool.h`
- **Purpose:** Declares final buffer pool type and constructor.
- **Important symbols/config:** `gst_win32_ipc_buffer_pool_new()`.
- **Dependencies:** GStreamer base types.
- **Integration role:** Public helper for sink implementations.
- **Risks:** None beyond allocator internals.
- **Study notes:** Modern `G_DECLARE_FINAL_TYPE` usage.

## `gstwin32ipcclient.cpp`
- **Purpose:** Named-pipe IPC client implementing protocol state machine, overlapped I/O callbacks, shared-memory import, queue/leaky behavior, graceful shutdown.
- **Important symbols/config:**  
  - Thread/IPC objects: `loop_thread`, `cancellable`, `wakeup_event`, `ReadFileEx/WriteFileEx`.  
  - Protocol handlers: CONFIG, HAVE_DATA, READ_DONE, RELEASE_DATA, EOS, FIN.  
  - Queue controls: `max_buffers`, `leaky`, `samples`.
- **Dependencies:** Win32 APIs (pipe, process handle duplication, events, APC waits), protocol module, MMF wrapper, GStreamer sample/buffer/meta APIs.
- **Integration role:** Transport backend for `GstWin32IpcBaseSrc`.
- **Risks:**  
  - High concurrency complexity (APC callbacks + condition variables + atomics).  
  - Correct handle lifecycle depends on RELEASE-DATA path and wrapped-memory destroy callback.  
  - Timeout/abort paths can yield `GST_FLOW_ERROR` and abrupt stream ends.
- **Study notes:** Uses server PID from CONFIG to `OpenProcess(PROCESS_DUP_HANDLE)` before importing MMF handles.

## `gstwin32ipcclient.h`
- **Purpose:** Declares client object API for run/get_sample/stop/flow control.
- **Important symbols/config:** `gst_win32_ipc_client_new(address, timeout, max_buffers, leaky)`.
- **Dependencies:** MMF and shared enum headers, GStreamer core.
- **Integration role:** Consumed by base source.
- **Risks:** API exposes C++ `std::string` and `bool` in header; this is C++-only ABI (intentional in this plugin code).
- **Study notes:** Includes queue level introspection API.

## `gstwin32ipcmemory.cpp`
- **Purpose:** Custom allocator for MMF-backed `GstMemory` with pooling/recycling and delayed free semantics.
- **Important symbols/config:** `GstWin32IpcAllocatorPrivate`, global GC allocator `gc_allocator`, custom `dispose` hook `gst_win32_ipc_memory_release`.
- **Dependencies:** `GstAllocator`, MMF module, C++ queue/mutex/atomics.
- **Integration role:** Foundation for zero-copy transfer between sink/server and client via handle passing.
- **Risks:**  
  - Manual lock/unlock patterns are nontrivial; correctness relies on disciplined paths.  
  - Global GC allocator marked `MAY_BE_LEAKED`; intentional but can look like leak in tooling.  
  - Flush/active transitions must align with outstanding refs.
- **Study notes:** Memory initially allocated with GC allocator, then rebound to active allocator on acquire.

## `gstwin32ipcmemory.h`
- **Purpose:** Declares allocator type, MMF-backed memory struct, and allocator APIs.
- **Important symbols/config:** `GstWin32IpcMemory { GstMemory mem; GstWin32IpcMmf *mmf; }`.
- **Dependencies:** GStreamer memory model + MMF wrapper.
- **Integration role:** Public allocator contract for pool/sink/server paths.
- **Risks:** Consumers must not assume non-MMF memory compatibility.
- **Study notes:** `gst_is_win32_ipc_memory()` is key fast-path predicate in sinks.

## `gstwin32ipcmmf.cpp`
- **Purpose:** Thin RAII wrapper over Win32 file-mapping handles and mapped views with refcounting.
- **Important symbols/config:** `gst_win32_ipc_mmf_alloc/open/get_raw/get_handle/ref/unref`.
- **Dependencies:** Win32 `CreateFileMappingW`, `MapViewOfFile`, `UnmapViewOfFile`, `CloseHandle`, interlocked ops.
- **Integration role:** Primitive shared-memory container used by allocator/server/client.
- **Risks:** Handle ownership is strict; error paths must close handle to avoid leaks (implemented).
- **Study notes:** Mapping created unnamed (`nullptr` name), so sharing relies on duplicated handle transfer.

## `gstwin32ipcmmf.h`
- **Purpose:** Declares opaque MMF type and helper functions.
- **Important symbols/config:** Opaque `struct GstWin32IpcMmf`.
- **Dependencies:** `windows.h`, GStreamer types.
- **Integration role:** Shared low-level API across allocator/client/server.
- **Risks:** API is Win32-specific by design.
- **Study notes:** Explicitly exposes raw pointer and native handle accessors.

## `gstwin32ipcprotocol.cpp`
- **Purpose:** Packet serialization/deserialization for control/data messages over named pipes.
- **Important symbols/config:**  
  - Magic/version: `WIN32_IPC_MAGIC64` with tag + bitness + version.  
  - Packet ops: build/parse for CONFIG/NEED_DATA/HAVE_DATA/READ_DONE/RELEASE_DATA/EOS/FIN.  
  - Safety limit: `MAX_PKT_SIZE = 64 MiB` in `identify`.
- **Dependencies:** STL vectors/strings, raw memcpy.
- **Integration role:** Wire protocol shared by server and client state machines.
- **Risks:**  
  - Uses host `SIZE_T` and `HANDLE` in payload, so interoperability assumes matching ABI/bitness.  
  - No endianness conversion (same-platform expectation).
- **Study notes:** `identify()` resizes receive buffer based on header payload size after validation.

## `gstwin32ipcprotocol.h`
- **Purpose:** Declares packet enum, packed header, and build/parse APIs.
- **Important symbols/config:** `enum class GstWin32IpcPktType`, `#pragma pack(push,1)` header.
- **Dependencies:** Windows integer/handle types, STL.
- **Integration role:** Public protocol contract for both endpoints.
- **Risks:** Packed struct and raw casts require consistent compiler/layout assumptions.
- **Study notes:** Includes helper type-string conversion for logging.

## `gstwin32ipcserver.cpp`
- **Purpose:** Named-pipe IPC server implementing multi-client fanout, per-client sequencing, queue/leaky policy, overlapped I/O callbacks, EOS/FIN handling.
- **Important symbols/config:**  
  - `GstWin32IpcServerData` holds MMF handle/caps/meta/timestamps.  
  - `conn_map`, `data_queue`, per-client `seq_num`, `pending_have_data`.  
  - Property `num-clients`; methods for flushing/leaky/max-buffers updates.
- **Dependencies:** Win32 named pipes + APC async I/O, protocol module, MMF/memory modules, GStreamer object/caps/buffer APIs.
- **Integration role:** Transport backend for `GstWin32IpcBaseSink`; central producer-side queue and fanout engine.
- **Risks:**  
  - Complex async/GC lifecycle for connections with pending I/O.  
  - Queue backpressure and per-client lag can stall or drop based on policy.  
  - Correctness depends on RELEASE-DATA acknowledgments for handle lifetime.
- **Study notes:** New clients get CONFIG from current head data; queue drops consumed entries based on minimum client seq.

## `gstwin32ipcserver.h`
- **Purpose:** Declares server object API and queue/flow controls.
- **Important symbols/config:** `send_data`, `set_flushing`, `set_max_buffers`, `set_leaky`, queue level getter.
- **Dependencies:** GStreamer + MMF + shared enum.
- **Integration role:** Used directly by base sink.
- **Risks:** API assumes caller passes IPC-backed or upload-converted buffers consistently.
- **Study notes:** Constructor takes address and initial queue policy.

## `gstwin32ipcsink.cpp`
- **Purpose:** Generic sink element (`win32ipcsink`) built on base sink; uploads arbitrary buffers into IPC memory, optimized for raw video when possible.
- **Important symbols/config:**  
  - Pad template `ANY`.  
  - `set_caps` detects `video/x-raw`; creates fallback pool.  
  - `upload` fast-path for existing win32 IPC memory; otherwise copy into fallback MMF buffer.
- **Dependencies:** Base sink, buffer pool, allocator memory predicate, video frame APIs for raw video.
- **Integration role:** User-facing non-video-specific producer element.
- **Risks:**  
  - Copies data when upstream memory not IPC-backed (CPU overhead).  
  - Fallback pool resizing for non-video buffers can churn.
- **Study notes:** File-level doc block appears mismatched (`SECTION:element-win32ipcsrc` in sink file), likely documentation typo.

## `gstwin32ipcsink.h`
- **Purpose:** Declares final generic sink type.
- **Important symbols/config:** `GST_TYPE_WIN32_IPC_SINK`.
- **Dependencies:** Base sink header + video includes.
- **Integration role:** Plugin registration target.
- **Risks:** None substantial.
- **Study notes:** Thin declaration only.

## `gstwin32ipcsrc.cpp`
- **Purpose:** Generic source element (`win32ipcsrc`) on top of base src; mostly metadata/pad template.
- **Important symbols/config:** Pad template `ANY`, static metadata.
- **Dependencies:** Base src, shared ipc header.
- **Integration role:** User-facing non-video-specific consumer element.
- **Risks:** Behavioral complexity inherited from base src/client.
- **Study notes:** Minimal class; no extra properties/overrides.

## `gstwin32ipcsrc.h`
- **Purpose:** Declares final generic source type.
- **Important symbols/config:** `GST_TYPE_WIN32_IPC_SRC`.
- **Dependencies:** Base src header.
- **Integration role:** Plugin registration target.
- **Risks:** None substantial.
- **Study notes:** Thin declaration only.

## `gstwin32ipcvideosink.cpp`
- **Purpose:** Video-specific sink with raw-video caps template and default video pipe/leaky policy.
- **Important symbols/config:**  
  - Defaults: pipe `\\.\pipe\gst.win32.ipc.video`, leaky downstream.  
  - Raw-video fallback pool and frame-copy upload logic.  
  - Allocation proposal adds `GST_VIDEO_META_API_TYPE`.
- **Dependencies:** Base sink, video info/frame APIs, IPC buffer pool/memory helpers.
- **Integration role:** User-facing optimized producer for raw video pipelines.
- **Risks:** Copy path incurs overhead if upstream isn’t IPC memory; clock timing behavior inherited from base sink.
- **Study notes:** Similar to generic sink but constrained to `GST_VIDEO_CAPS_MAKE(...)`.

## `gstwin32ipcvideosink.h`
- **Purpose:** Declares final video sink type.
- **Important symbols/config:** `GST_TYPE_WIN32_IPC_VIDEO_SINK`.
- **Dependencies:** Base sink + video headers.
- **Integration role:** Plugin registration target.
- **Risks:** None significant.
- **Study notes:** Declaration-only file.

## `gstwin32ipcvideosrc.cpp`
- **Purpose:** Video-specific source with raw-video caps template and default video pipe/leaky policy.
- **Important symbols/config:**  
  - Defaults mirror videosink (`...ipc.video`, leaky downstream).  
  - Override `fixate()` to prefer 320x240 when unresolved.
- **Dependencies:** Base src, video caps helpers.
- **Integration role:** User-facing raw-video consumer.
- **Risks:** Forced fixate heuristic may be suboptimal for some pipelines if negotiation is unconstrained.
- **Study notes:** Most runtime behavior still inherited from base src/client.

## `gstwin32ipcvideosrc.h`
- **Purpose:** Declares final video source type.
- **Important symbols/config:** `GST_TYPE_WIN32_IPC_VIDEO_SRC`.
- **Dependencies:** Base src + video headers.
- **Integration role:** Plugin registration target.
- **Risks:** None significant.
- **Study notes:** Thin type declaration.

## `meson.build`
- **Purpose:** Build definition for `gstwin32ipc` plugin library and docs source aggregation.
- **Important symbols/config:**  
  - `win32ipc_sources/headers`, plugin map entry, `library('gstwin32ipc', ...)`.  
  - Build guards: only on Windows; reject UWP builds.
- **Dependencies:** `gstbase_dep`, `gstvideo_dep`, plugin bad args/config include dirs.
- **Integration role:** Wires all module sources into installable GStreamer plugin.
- **Risks:** Platform guards intentionally skip build on non-Windows/UWP; missing header list entries may affect docs/export tooling only.
- **Study notes:** `plugin.cpp` and all transport/core files are compiled into one plugin library.

## `plugin.cpp`
- **Purpose:** GStreamer plugin entrypoint; registers four elements.
- **Important symbols/config:** `plugin_init`, `GST_PLUGIN_DEFINE`, registrations for `win32ipcvideosink/src` and `win32ipcsink/src`.
- **Dependencies:** GStreamer plugin API and element headers.
- **Integration role:** Final runtime glue exposing the module to GStreamer registry.
- **Risks:** Registration failures are not individually checked (relies on return behavior/typical patterns).
- **Study notes:** Declares top-level debug category `win32ipc`; plugin metadata indicates feature “Since: 1.22”.

