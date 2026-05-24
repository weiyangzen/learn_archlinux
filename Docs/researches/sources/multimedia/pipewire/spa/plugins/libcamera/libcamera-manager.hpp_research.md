# Research: sources/multimedia/pipewire/spa/plugins/libcamera/libcamera-manager.hpp

Source group: `group-025597-a9865ab1664d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/plugins/libcamera/libcamera-device.cpp`
- **Purpose**: Implements a SPA `Device` handle for one concrete libcamera camera ID; exposes camera metadata and a child object (node factory) to PipeWire.
- **Important symbols/config**:
  - `struct impl`: owns `CameraManager`, `Camera`, SPA device iface/hooks.
  - Property helpers: `cameraDevice`, `cameraModel`, `cameraLoc`, `cameraRot`.
  - `emit_info()`: publishes `SPA_KEY_*` props (`OBJECT_PATH`, `API_LIBCAMERA_PATH`, model, location/rotation, devids JSON-ish string) and object info with `SPA_NAME_API_LIBCAMERA_SOURCE`.
  - Methods mostly minimal: `add_listener`, `sync`; `enum_params`/`set_param` return `-ENOTSUP`.
- **Dependencies**: SPA device/monitor APIs, libcamera camera properties, shared manager acquisition via `libcamera_manager_acquire`.
- **Integration role**: Middle layer between manager enumerator and actual source node creation; manager advertises device object, this factory instantiates per-camera device metadata and points to source factory.
- **Risks**:
  - `emit_info(bool full)` ignores `full` in behavior.
  - Unsupported params/profile methods may limit control surface expected by some clients.
  - Device IDs are trusted from `SPA_KEY_API_LIBCAMERA_PATH`; wrong ID yields `-ENOENT`.
- **Study notes**: Compare prop keys emitted here with ones consumed by session manager rules to understand autolinking/policy.

### `sources/multimedia/pipewire/spa/plugins/libcamera/libcamera-manager.cpp`
- **Purpose**: Implements libcamera monitor/enumerator SPA `Device` that tracks camera hotplug and emits/removes device objects.
- **Important symbols/config**:
  - `struct impl` with fixed `max_devices = 64`, `devices[]`, hotplug queue + mutex + event source.
  - `try_add_camera`, `try_remove_camera`, `emit_object_info`.
  - libcamera signal wiring: `cameraAdded` / `cameraRemoved` enqueue events; `on_hotplug_event` consumes on SPA loop context.
  - Global singleton-ish manager cache: `libcamera_manager_acquire(int &res)` uses static `weak_ptr` + mutex.
- **Dependencies**: libcamera `CameraManager` lifecycle/signals, SPA loop utils (`add_event`, `signal_event`), SPA device monitor events.
- **Integration role**: Top-level discoverer exported as `SPA_NAME_API_LIBCAMERA_ENUM_MANAGER`; emits per-camera objects pointing to `SPA_NAME_API_LIBCAMERA_DEVICE`.
- **Risks**:
  - Hard cap of 64 cameras.
  - If event source creation fails, init aborts early.
  - Correctness depends on loop/event-thread handoff; queue/mutex is simple but central.
- **Study notes**: Track object ID stability (`id_of` slot index) under add/remove churn; can matter for consumers caching IDs.

### `sources/multimedia/pipewire/spa/plugins/libcamera/libcamera-manager.hpp`
- **Purpose**: Declares shared manager acquisition helper.
- **Important symbols/config**: `std::shared_ptr<libcamera::CameraManager> libcamera_manager_acquire(int& res);`
- **Dependencies**: libcamera manager type and C++ shared ownership.
- **Integration role**: Shared contract used by manager/device/source factories to reuse one started `CameraManager`.
- **Risks**: Header has no include guard shown in snippet; relies on surrounding build/include patterns.
- **Study notes**: Check translation units for ODR/include-order assumptions if modifying this header.

### `sources/multimedia/pipewire/spa/plugins/libcamera/libcamera-source.cpp`
- **Purpose**: Implements SPA `Node` video source backed by libcamera capture requests, format/control negotiation, buffer allocation, and streaming loop integration.
- **Important symbols/config**:
  - Core structs: `impl`, `port`, `buffer`.
  - Constants: `MAX_BUFFERS=32`, ring mask `MASK_BUFFERS=31`, `BUFFER_FLAG_OUTSTANDING`.
  - Format map (`format_info[]`) between libcamera `PixelFormat` and SPA media subtype/format.
  - Control mapping (`control_map[]`) and converters (`control_value_from_pod`, `control_details_to_pod`, `spa_libcamera_apply_controls`).
  - Streaming path:
    - `spa_libcamera_set_format` -> `camera->configure` + allocator/request pool.
    - `spa_libcamera_stream_on/off`, `impl::requestComplete`, `libcamera_on_fd_events`, `handle_completed_request`.
    - Node `process` hands ready buffers to PipeWire IO and recycles returned buffers.
  - Metadata handling: `SPA_META_Header`, `SPA_META_VideoTransform` from libcamera orientation.
- **Dependencies**: SPA node/IO/param/pod/ringbuffer/dll APIs, libcamera camera/config/request/framebuffer/control APIs, eventfd via SPA system, data loop locking.
- **Integration role**: Final producer node (`SPA_NAME_API_LIBCAMERA_SOURCE`) instantiated from device object; supplies negotiated camera frames into PipeWire graph.
- **Risks**:
  - `spa_libcamera_use_buffers` is unimplemented (`-ENOTSUP`): only alloc path supported.
  - Buffer/request indexing assumes `request->cookie()` aligns with local buffer IDs.
  - Real-time/event ordering sensitivity around ringbuffer + eventfd.
  - Format/control support is partial by explicit maps; unsupported control types/arrays are dropped.
- **Study notes**:
  - Follow lifecycle: `set_format` -> `port_use_buffers` -> `Start` -> `process` -> `reuse_buffer`.
  - Inspect how `port->buffers_blocks` interacts with multi-plane/discontiguous memory clients.
  - Review clock correction (`spa_dll`) if investigating A/V timing drift.

### `sources/multimedia/pipewire/spa/plugins/libcamera/libcamera.c`
- **Purpose**: Plugin entrypoint exporting factory enumeration for this SPA module.
- **Important symbols/config**:
  - `SPA_LOG_TOPIC_DEFINE(libcamera_log_topic, "spa.libcamera")`.
  - `spa_handle_factory_enum`: returns factories in order:
    1. `spa_libcamera_manager_factory`
    2. `spa_libcamera_device_factory`
    3. `spa_libcamera_source_factory`
- **Dependencies**: SPA plugin ABI (`spa_handle_factory_enum`), shared declarations in `libcamera.h`.
- **Integration role**: Loader-visible registration glue so PipeWire can instantiate manager/device/source components.
- **Risks**: Factory ordering is explicit; changes can affect discovery expectations if external code assumes order.
- **Study notes**: Confirm module loader references by factory name, not index, before reordering.

### `sources/multimedia/pipewire/spa/plugins/libcamera/libcamera.h`
- **Purpose**: Shared declarations for factories and log topic utilities across C/C++ units.
- **Important symbols/config**:
  - `extern` declarations for three handle factories.
  - `SPA_LOG_TOPIC_DEFAULT` redirection to `libcamera_log_topic`.
  - `libcamera_log_topic_init(spa_log*)` helper.
- **Dependencies**: SPA logging/system headers; linux media header included (though not visibly used in snippet).
- **Integration role**: Common ABI surface binding module pieces together.
- **Risks**: Global default log topic macro affects all includes after this header in TU.
- **Study notes**: If adding shared APIs, keep C linkage blocks consistent for C/C++ interoperability.

### `sources/multimedia/pipewire/spa/plugins/libcamera/meson.build`
- **Purpose**: Build definition for the libcamera SPA plugin shared library.
- **Important symbols/config**:
  - Source list: `libcamera.c`, `libcamera-manager.cpp`, `libcamera-device.cpp`, `libcamera-source.cpp`.
  - `shared_library('spa-libcamera', ...)` with deps: `spa_dep`, `libcamera_dep`, `pthread_lib`.
  - Install path: `spa_plugindir / 'libcamera'`.
- **Dependencies**: Meson targets/deps from broader PipeWire build.
- **Integration role**: Produces installable plugin binary that PipeWire SPA loader discovers under libcamera plugin dir.
- **Risks**: Missing source/dependency updates here will silently exclude new functionality from build.
- **Study notes**: Keep C++ ABI flags/toolchain compatibility aligned with libcamera when changing compile settings.

