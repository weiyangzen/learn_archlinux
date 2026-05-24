## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/generated/gstreamer-sharp-api.xml` (chunk `0cb402cf2ec6-00003-of-00008`)

**Purpose**
- Generated GStreamer-Sharp API metadata that defines C# bindings for GStreamer core, `Gst.App`, and beginning of `Gst.Audio`.
- Encodes method signatures, ownership semantics, version gates, deprecations, signals, properties, and constants used by the binding generator/runtime interop layer.

**Important symbols/configuration in this chunk**
- Core boxed/struct/object coverage: `GstQuery` setters, `GstSample`, `GstSegment`, `GstStructure`, `GstTagList`, `GstToc`, `GstUri`, `GstValueTable`.
- Large static utility surfaces: `GstGlobal`, `GstParse`, `GstDebug`, `GstApplication`, `GstValue`, `GstTag`, `GstUtil`.
- Constant table includes broad runtime constants/tags/element factory class strings and version constants (`VERSION_MAJOR/MINOR/MICRO/NANO`).
- `Gst.App` namespace introduces `AppSink`/`AppSrc`, callback structs/simple-callback boxed types, signals, and queue/backpressure properties (`max-*`, `leaky-type`, `emit-signals`, `drop` deprecation).
- Versioned API evolution markers are pervasive (`version="1.2"... "1.28"`, deprecated APIs and replacements such as `Id*` → `IdStr*`, `Serialize` → `SerializeFull`).

**Dependencies**
- Heavy dependency on GLib/GObject types and containers: `GType`, `GValue`, `GError`, `GList`, `GSList`, `GHashTable`, `GDate`.
- GStreamer object model: `GstMiniObject`, `GstBuffer`, `GstCaps`, `GstMessage`, `GstEvent`, `GstBaseSink`, `GstBaseSrc`, `GstPlugin`.
- Cross-library linkage visible via namespaces/libraries: core `Gst`, `gstapp-1.0-0.dll`, then `gstaudio-1.0-0.dll`.

**Integration role**
- Acts as the contract source for generated managed wrappers, method overload shaping (`out/ref/owned/allow-none`), and runtime availability checks by GStreamer version.
- Bridges plugin/runtime diagnostics and tooling (`Debug*`, `Parse*`, `Util*`) together with media data-plane APIs (`AppSrc`/`AppSink`, `TagList`, `Structure`, `Uri`).

**Risks / sharp edges**
- Many entries show `warning: missing glib:type-name`; binding generation may rely on fallback type mapping and can mis-handle marshalling for complex pointers.
- Ownership annotations are complex and easy to misuse (`owned="true"`, `pass_as="out/ref"`, `allow-none`), especially in `Take/Replace` patterns and callback lifetimes (`scope="async/notified"` + destroy notify).
- API duplication across classes (`Global`, `Tag`, `Util`) can cause confusing call sites and inconsistent abstraction choice.
- Signal/method name collisions already forced renames (`*Event`), which can surprise users expecting canonical GStreamer signal names.
- Mixed deprecated/new APIs in same surface raises compatibility debt if callers ignore `version`/`deprecated-version`.

**Study notes**
- Prioritize `AppSrc`/`AppSink` flow-control semantics (queue limits, leak policy, blocking, EOS behavior, callback vs signal mode).
- Track new `GstStructure` 1.26+ `IdStr` APIs and deprecated `Id` paths for forward-compatible codegen.
- Review `GstUri` object methods vs older utility-style URI helpers to avoid duplicate wrapper generation.
- Validate marshalling tests for `GList`/`GHashTable` returns and callback destroy-notify behavior.

