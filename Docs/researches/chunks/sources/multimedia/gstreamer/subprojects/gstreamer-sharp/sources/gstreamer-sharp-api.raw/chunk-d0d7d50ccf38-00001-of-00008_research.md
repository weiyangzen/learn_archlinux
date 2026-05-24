## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw` (Chunk `d0d7d50ccf38-00001-of-00008`)

### Purpose
This is a GIR-style API metadata file for the `Gst` namespace (`library="gstreamer-1.0"`), used to generate/maintain C# bindings (`gstreamer-sharp`).  
This chunk defines a large part of core type surface: enums/flags, callback signatures, interfaces, and foundational objects.

### Important symbols and configuration
- **Enums/flags (broad core coverage)**: state machine (`State`, `StateChange`, `StateChangeReturn`), pad/link/flow (`Pad*`, `FlowReturn`), events/queries/messages (`EventType`, `QueryType`, `MessageType`), seek/segment (`SeekFlags`, `SegmentFlags`), errors (`CoreError`, `ResourceError`, etc.).
- **Version-gated API** is explicit via `version="..."` attributes (e.g., 1.4, 1.6, 1.10, 1.20, 1.28), and **deprecations** are annotated (e.g., `ElementCallAsyncFunc`, `gst_element_call_async`, state name helpers).
- **Ownership/marshalling metadata** is pervasive: `owned="true"`, `pass_as="out"/"ref"`, `allow-none`, closure/destroy indices on callbacks.
- **Key interfaces**: `ChildProxy`, `Preset`, `TagSetter`, `TocSetter`, `URIHandler`.
- **Key objects in this chunk**: `Object`, `Element`, `Pad`, `Bin`, `Bus`, `Clock`, `Allocator`, `BufferPool`, `Device*`, `ElementFactory`, `GhostPad`, etc.
- **Binding-quality warnings in metadata**: many `<warning>missing glib:type-name</warning>` markers on params/returns/fields.

### Dependencies
- Depends heavily on **GStreamer core ABI** and **GLib/GObject** types (`GType`, `GObject`, `GParamSpec`, `GList`, `GError`, mutex/cond/thread structs).
- Uses callback conventions tied to C ABI lifetimes and notifier patterns (`GDestroyNotify`, closure indices), which must map cleanly to managed delegates.

### Integration role
- Serves as a **binding contract** between native GStreamer and managed C# API.
- Encodes enough semantic detail (type IDs, ownership, versioning, virtual methods/signals) for wrapper generation and runtime interop behavior.
- Core runtime classes (`GstObject` → `GstElement` → `GstPad`/`GstBin` etc.) indicate this file is central to almost all high-level pipeline usage in `gstreamer-sharp`.

### Risks / pitfalls
- **Interop correctness risk** from missing `glib:type-name` hints; generator may need overrides/manual fixes.
- **Lifetime bugs** likely if `owned/ref/out` metadata is misinterpreted (double-free, leaks, invalid refs).
- **Version skew risk**: symbols gated at newer versions may appear in bindings when linked runtime is older.
- **Deprecated APIs still present** can leak into public managed surface unless filtered.
- **Bitflag width/sign issues** (e.g., values like `4294967295`) can break if mapped to signed enums in C#.

### Study notes (next-pass focus)
- Compare generated C# signatures for callbacks and out/ref ownership against this metadata.
- Audit handling of deprecated + versioned members in generator templates.
- Inspect remaining chunks for:
  - completion of `Pad`/`Element` definitions,
  - boxed/struct types and miniobject handling,
  - any custom overrides that compensate for current warnings.
