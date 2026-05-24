### `sources/multimedia/gstreamer/girs/GstGL-1.0.gir` (chunk `29b5fa7bd20f-00003-of-00003`)

**Purpose**
- This chunk is the tail of the GObject-Introspection GIR for GStreamer GL (`GstGL`), describing API surface (types, methods, constants, macros, ownership annotations, versions) rather than implementation logic.
- It focuses on high-level GL video conversion (`GLViewConvert`), windowing abstraction (`GLWindow`), GL memory/buffer utilities, format/conversion helpers, and context negotiation helpers.

**Important symbols and configuration**
- `GLViewConvert` class: stereoscopic/multiview conversion via shaders; lifecycle is `set_context` + `set_caps` + `perform/get_output`, with reset/reconfigure knobs and mode/flag override properties.
- `GLWindow` abstract class + `GLWindowClass` vfunc table: runloop, draw, resize, surface/handle management, event forwarding, sync/async cross-thread message dispatch (`send_message*`), and callbacks/signals (`key-event`, `mouse-event`, `scroll-event`, `window-handle-changed`).
- `GLWindowError` enum + quark function: structured error domain for window failures.
- Allocation/config constants: `GL_ALLOCATION_PARAMS_*`, allocator names (`GLMemory`, `GLBuffer`, `GLRenderbuffer`, etc.), `MAP_GL` mapping flag semantics.
- GL/GLSL/platform conversion helpers: `gl_api_*`, `gl_platform_*`, `glsl_*`, format and target mappers (`gl_texture_target_*`, `gl_format_*`, swizzle helpers).
- Context/display plumbing helpers: `gl_ensure_element_data`, `gl_handle_set_context`, `gl_handle_context_query`, `context_{get,set}_gl_display`.
- Versioning metadata is significant (`since 1.4/1.6/1.18/1.20/1.24/1.26/1.28`), indicating feature availability boundaries.

**Dependencies and coupling**
- Heavy coupling to `Gst`, `GstVideo`, `GLib/GObject`, and platform GL backends (EGL/GLX/WGL/CGL/EAGL).
- GIR annotations encode ownership/nullable/scope behavior used by language bindings.
- Many APIs are `moved-to` newer namespaced methods; macro-heavy type checks/casts remain `introspectable="0"` (C-facing only).

**Integration role**
- Serves as the binding contract for GL-capable elements/plugins: caps negotiation, memory allocation strategy, context propagation, and thread-safe window-thread execution.
- Bridges CPU/GPU interop and negotiated caps details (formats, texture targets, dmabuf DRM format transforms) into reusable helper calls.

**Risks / gotchas**
- Ownership-transfer mistakes are easy (`transfer-ownership="full"` on several params/returns, async destroy callbacks).
- Threading hazards around `GLWindow` message APIs and callback lifetime.
- Platform-conditional behavior: some helpers only succeed for EGL contexts (dmabuf transforms).
- Feature drift across versions: using newer methods/properties without runtime guards can break older stacks.
- GIR doc/annotation quality varies (typos, repeated docs), so binding users should verify against headers/C sources for edge behavior.

**Study notes**
- Treat this as API map, not behavior spec; pair with referenced C files (`gstglwindow.c`, `gstglviewconvert.c`, `gstglutils.c`, `gstglformat.c`) for semantics.
- Build a quick matrix while reading: API family, thread affinity, ownership model, and required context state (`display/context/caps`) before call.
- Prioritize `GLViewConvert`, `GLWindow`, and context helpers first; they are the core integration choke points for GL pipelines.
