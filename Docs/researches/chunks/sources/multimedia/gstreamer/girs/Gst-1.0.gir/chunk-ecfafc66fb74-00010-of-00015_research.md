## CHUNK Notes — `sources/multimedia/gstreamer/girs/Gst-1.0.gir` (`chunk-ecfafc66fb74-00010-of-00015`)

### Purpose
This chunk documents core GStreamer API metadata in GIR form for:
- Preset management (`GstPreset`)
- Async result handling (`GstPromise`)
- Query model (`GstQuery`, `GstQueryType`, flags, constructors/parsers/setters)
- Plugin discovery/metadata registry (`GstRegistry`)
- Supporting enums/macros/metadata types (`ProgressType`, `QOSType`, `Rank`, `ResourceError`, timestamp/protection meta, state/query utility macros)

It is primarily introspection/schema data used by bindings and tooling, not implementation code.

### Important symbols / configuration
- `GstPresetInterface`: vfunc contract for preset CRUD + metadata (`get/set_meta`, `get_property`, alternatives).
- `GstPromise` + `GstPromiseResult`: one-shot state machine (`PENDING -> INTERRUPTED/REPLIED/EXPIRED`), thread-aware semantics, optional change callback.
- `GstQuery`:
  - Large constructor surface (`new_duration`, `new_caps`, `new_allocation`, `new_context`, `new_selectable`, etc.).
  - Paired parse/set APIs for each query family.
  - Mutability model: `is_writable`, `make_writable`, `writable_structure`.
  - Atomic pointer helpers: `replace`, `take`, `steal` (notably `steal` is `since 1.28`).
- `GstQueryType` + `GstQueryTypeFlags`: routing semantics (`UPSTREAM`, `DOWNSTREAM`, `SERIALIZED`) and numeric type encoding (`QUERY_NUM_SHIFT`, `QUERY_MAKE_TYPE`).
- `GstRegistry`:
  - Plugin search/cache behavior docs (env vars, cache location, helper child process).
  - Feature/plugin filter and lookup APIs.
  - Signals: `feature-added`, `plugin-added`.
- Versioned API markers appear throughout (`1.2`, `1.4`, `1.6`, `1.14`, `1.16`, `1.22`, `1.24`, `1.28`), important for compatibility gating.

### Dependencies and ownership patterns
- Heavy dependency on GLib/GObject/GType (`GTypeInterface`, `GDestroyNotify`, `GQuark`, `GList`).
- Uses GStreamer base object model (`GstMiniObject`, `GstObject`, `GstStructure`, `GstCaps`, `GstBufferPool`, etc.).
- Transfer semantics are explicit and critical:
  - Many returns are borrowed (`transfer-ownership="none"`).
  - Some arrays/strings are owned by caller and require `g_strfreev()` / `g_free()`.
  - Refcount-sensitive types (`GstQuery`, `GstPromise`, registry objects) require `ref/unref` discipline.
- Many macros are `introspectable="0"`; bindings relying only on GIR won’t expose all C macro utilities.

### Integration role
- Defines the contract consumed by language bindings (PyGObject, Rust GIR-based generators, etc.).
- Encodes runtime negotiation/control pathways:
  - `GstQuery` is central to caps negotiation, allocation strategy, latency/position/duration, seeking, URI redirection, scheduling.
  - `GstRegistry` is central to plugin availability and autoplugging decisions.
  - `GstPreset` supports persistent element parameter sets.
  - `GstPromise` supports asynchronous API handoffs and bus/message-loop integration.

### Risks / pitfalls
- Ownership misuse is the biggest risk (borrowed vs full transfer, ref leaks, double-unref).
- `GstPromise` concurrency misuse: calling reply/interrupt/expire in invalid order or assuming callback thread affinity.
- Query misuse by type mismatch (calling set/parse APIs on wrong query type) can produce silent logic errors.
- Scheduling checks can be incomplete if only mode is checked without `GstSchedulingFlags` compatibility.
- Registry behavior can vary by environment (`GST_PLUGIN_PATH`, `GST_PLUGIN_SYSTEM_PATH`, `GST_REGISTRY`) and helper-fork settings; reproducibility risk in CI/container setups.
- Version drift: newer APIs (`selectable`, `steal`, `ReferenceTimestampMeta.info`) require runtime feature checks.

### Study notes
- Treat `GstQuery` as a typed message object with strict constructor/set/parse pairing.
- Build a quick reference matrix per query type: constructor → set_* → parse_* → ownership expectations.
- For async flows, model `GstPromise` transitions explicitly in tests.
- For plugin issues, inspect registry env/config first before debugging element lookup failures.
