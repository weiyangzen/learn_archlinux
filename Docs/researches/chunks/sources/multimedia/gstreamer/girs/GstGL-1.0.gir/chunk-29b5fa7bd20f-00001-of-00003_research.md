### CHUNK: `sources/multimedia/gstreamer/girs/GstGL-1.0.gir` (bytes `0-262144`, part 1/3)

**Purpose**
- Auto-generated GObject Introspection Repository (GIR) metadata for `gstreamer-gl-1.0` (`libgstgl-1.0.so.0`).
- Defines the public `GstGL` API surface for language bindings (types, methods, vfuncs, ownership rules, versions, signals, enums/bitfields/constants).
- This chunk covers core GL infrastructure: context/display/threading, GL memory/allocators/pools, base element classes, and color conversion/filter primitives.

**Important symbols and configuration**
- Core constants/caps options: `CAPS_FEATURE_MEMORY_GL_MEMORY`, `CAPS_FEATURE_MEMORY_GL_BUFFER`, GL texture-target buffer-pool options, sync-meta option.
- API selection and conversion: `GLAPI` bitfield with `from_string`/`to_string`.
- Context/dislay env controls (documented in `GLContext`/`GLDisplay` docs): `GST_GL_API`, `GST_GL_PLATFORM`, `GST_GL_CONFIG`, `GST_GL_WINDOW`.
- Context lifecycle and thread model: `GLContext` (`create`, `destroy`, `activate`, `thread_add`, `get_proc_address`, config request/get, sharing checks).
- Display lifecycle/integration: `GLDisplay` (`create_context`, `ensure_context`, `create_window`, `filter_gl_api`, `create-context` signal).
- Memory stack:
  - `GLAllocationParams` + copy/free callbacks.
  - `GLBaseMemory` / `GLBaseMemoryAllocator` virtual function set (`alloc/create/map/unmap/copy/destroy`).
  - `GLBuffer`, `GLBufferAllocator`, `GLBufferPool`, `GLBufferAllocationParams`.
- Element base classes for GL pipeline stages:
  - `GLBaseFilter`, `GLBaseSrc`, `GLBaseMixer` (+ pad/class structs, `supported_gl_api` fields).
  - `GLFilter` for single-in/single-out texture/FBO processing (`filter_texture`, `render_to_target`, fullscreen quad helper).
  - `GLColorConvert` utility object (`transform_caps`, `fixate_caps`, `set_caps`, `perform`, shader-string helpers).
- Error domains and flags: `GLContextError`, `GLBaseMemoryError`, `GLBaseMemoryTransfer`, `GLConfigCaveat`, `GLConfigSurfaceType`, `GLDisplayType`, `GLDrmFormatFlags`.
- Chunk ends mid-`GLFormat` enum; coverage is partial.

**Dependencies**
- GIR includes: `Gst 1.0`, `GstBase 1.0`, `GstVideo 1.0`.
- Heavy use of `GObject`/`GLib` concepts: GTypes, callbacks, `GDestroyNotify`, `GThread`, `GMainContext`, signals, `GError` quarks.
- OpenGL platform abstraction dependencies implied: EGL/GLX/WGL/CGL/EAGL, platform windows/displays.

**Integration role**
- Acts as the contract consumed by PyGObject/JS/etc bindings; ownership annotations (`transfer-ownership`, nullable, scope) are critical for safe marshaling.
- Bridges GStreamer negotiation/allocation to GPU-backed paths (caps features, bufferpool options, allocator vfuncs).
- Provides standardized base classes so plugin elements can implement GL behavior without redoing context and threading plumbing.

**Risks / sharp edges**
- Thread affinity is explicit: many operations require a current GL context and/or GL thread; misuse can cause subtle runtime failures.
- Ownership semantics are dense; binding generators or manual wrapper code can leak/free incorrectly if annotations are misread.
- Runtime behavior depends on environment variables and platform backend availability; portability/debug reproducibility risk.
- Wrapped contexts (`new_wrapped`) have lifetime and sharing constraints; docs note sharing limitations for wrapped contexts.
- Locking requirements are called out for several `GLDisplay` methods (“object lock held”); misuse can race.
- Deprecated API present (`find_window` deprecated in 1.18), so consumers should migrate to `retrieve_window`.

**Study notes**
- Treat this GIR as generated interface metadata, not implementation logic; follow referenced C headers/sources for behavior details.
- For downstream research, map each base class to actual plugin subclasses to understand concrete execution paths.
- In next chunks, continue from `GLFormat` onward and reconcile additional enums/types with shader/memory negotiation paths.
