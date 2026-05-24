## Chunk Research Notes: `gstreamer-sharp-api.raw` (bytes 262144–524288)

### Purpose
This chunk is GIR-like raw API metadata used to generate/define C# bindings for core GStreamer runtime types. It captures object hierarchies, constructors/methods, signals, fields, ownership transfer, version gates, and deprecations.

### Important symbols and configuration
- Core object APIs: `GstPipeline`, `GstPlugin`, `GstPluginFeature`, `GstRegistry`, `GstTask`, `GstTaskPool`, `GstSharedTaskPool`, `GstStream`, `GstStreamCollection`, `GstSystemClock`, `GstProxyPad`, `GstPadTemplate`.
- Core data/miniobject APIs: `GstBuffer`, `GstBufferList`, `GstMemory`, `GstCaps`, `GstCapsFeatures`, `GstEvent`, `GstMessage`, `GstQuery`, `GstContext`, `GstPromise`, `GstIterator`, `GstMiniObject`.
- Metadata/control APIs: `GstMeta`, `GstMetaInfo`, `GstCustomMeta`, `GstParentBufferMeta`, `GstProtectionMeta`, `GstMapInfo`, `GstAllocationParams`, `GstBufferPoolAcquireParams`.
- Plugin/registry discovery surface includes list/filter/find/load/register methods and new status APIs (`AddStatus*`, `GetStatus*`, v1.24).
- Version annotations are pervasive (`version="1.2" ... "1.28"`), including new 1.26/1.28 APIs (`GstIdStr`, writable details, `PadProbeInfo` getters/setters, `MapInfo` helpers).
- Binding annotations of note: `owned="true"`, `allow-none="1"`, `pass_as="out/ref"`, callback scopes (`call`, `async`, `notified`), and `deprecated/deprecated-version`.
- Repeated `<warning>missing glib:type-name</warning>` markers indicate incomplete type metadata in raw input.
- Name collision handling is explicit: `PadCreatedEvent` signal renamed because a method with same name exists.
- ABI stability pattern appears via `_gst_reserved` and `union ABI` fields.

### Dependencies
- Depends heavily on GStreamer core C ABI types and GLib/GObject (`GType`, `GError`, `GValue`, `GList`, `GMutex`, `GRecMutex`, `GDestroyNotify`, `GThreadPool`, etc.).
- Depends on many cross-referenced GStreamer structs (`GstStructure`, `GstTagList`, `GstClock`, `GstBufferPool`, `GstAllocator`, `GstToc`, `GstSegment`), showing dense internal coupling.

### Integration role
- This chunk defines the managed interop contract for the “runtime plane” of GStreamer:
- Control plane: pipeline lifecycle, plugins/registry, tasks, clocks, contexts, tracing.
- Data plane: buffers/memory/caps/events/messages/queries/meta exchanged between pads/elements.
- It likely feeds code generation for P/Invoke signatures, marshaling rules, and public managed API shape.

### Risks and edge cases
- Ownership/marshaling risk is high: many methods transfer ownership or use `**` out/ref patterns; incorrect wrapper behavior can leak or double-free.
- `missing glib:type-name` warnings may reduce generation fidelity for some types or require manual overrides.
- Version-gated APIs can break builds/runtime on older GStreamer; wrappers need feature gating.
- Deprecated paths (`*_id` vs `*_id_str`, etc.) require compatibility strategy.
- Direct field exposure of low-level structs (`GstMiniObject`, `GstBuffer`, `GstMessage`) can tempt unsafe mutation bypassing API invariants.
- Concurrency-sensitive APIs (`Task`, `TaskPool`, `Poll`, map/unmap, promise wait/interrupt) require strict lifetime and thread-safety handling.

### Study notes
- Read this chunk as API taxonomy: plugin/registry discovery, scheduling/tasking, stream model, and media payload primitives.
- For binding audits, prioritize methods with `owned="true"` + out/ref parameters and callback destroy notifiers.
- Track API evolution hotspots: 1.24+ status/details/meta serialization; 1.26 `IdStr`/details APIs; 1.28 probe/log/map/context/task-pool additions.
- The chunk is partial and ends mid-`GstQuery` declarations, so final query coverage must be completed from later chunks.
