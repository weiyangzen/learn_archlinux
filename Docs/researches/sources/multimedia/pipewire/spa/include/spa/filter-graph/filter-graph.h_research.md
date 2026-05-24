# Research: sources/multimedia/pipewire/spa/include/spa/filter-graph/filter-graph.h

Source group: `group-025551-1636075f87bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/spa/include/spa/filter-graph/filter-graph.h`

### Purpose
Defines the SPA public interface contract for a **FilterGraph**: a reusable graph-of-filters processing unit with lifecycle control, property negotiation, event callbacks, and audio/sample processing entrypoints.

### Important symbols / configuration
- `SPA_TYPE_INTERFACE_FilterGraph`: type string for interface discovery.
- `SPA_VERSION_FILTER_GRAPH` and version constants for events/methods:
  - `SPA_VERSION_FILTER_GRAPH_EVENTS`
  - `SPA_VERSION_FILTER_GRAPH_METHODS`
- `struct spa_filter_graph`: interface holder (`struct spa_interface iface`).
- `struct spa_filter_graph_info`:
  - topology hints: `n_inputs`, `n_outputs`
  - change tracking: `change_mask` with:
    - `SPA_FILTER_GRAPH_CHANGE_MASK_FLAGS`
    - `SPA_FILTER_GRAPH_CHANGE_MASK_PROPS`
  - runtime metadata: `flags`, `props` (`spa_dict`).
- `struct spa_filter_graph_events` callbacks:
  - `info(...)`
  - `apply_props(direction, props)`
  - `props_changed(direction)`
- `struct spa_filter_graph_methods` vtable:
  - listener/property API: `add_listener`, `enum_prop_info`, `get_props`, `set_props`
  - lifecycle: `activate`, `deactivate`, `reset`
  - processing: `process(in, out, n_samples)`

### Dependencies
- System: `<sys/types.h>`
- SPA core/utilities:
  - `<spa/utils/defs.h>` (API/export and method helper macros)
  - `<spa/utils/hook.h>` (listener/hook mechanism)
  - `<spa/pod/builder.h>` (POD parameter building/serialization)
- Uses SPA types not defined here but expected from included headers/context:
  - `spa_interface`, `spa_hook`, `spa_dict`, `spa_pod`, `spa_pod_builder`, `spa_direction`

### Integration role
- This is an ABI-style interface header: implementations provide the vtable; users call thin wrappers like `spa_filter_graph_process(...)`.
- Wrappers route through `spa_api_method_r(...)` and default to `-ENOTSUP` when method is absent, allowing feature-optional implementations.
- Establishes a standard contract between PipeWire/SPA components for filter graph control and real-time processing dispatch.

### Risks / edge cases
- Caller must handle `-ENOTSUP` for optional/unimplemented methods.
- Direction-sensitive property paths (`set_props`, `apply_props`, `props_changed`) can be misused if input/output semantics are not consistently enforced by implementation.
- `process` takes raw pointer arrays (`const void *in[]`, `void *out[]`) with no format/stride info here; correctness depends on external agreement.
- Version fields exist but no in-header compatibility helper checks; integrators must ensure version alignment manually.

### Study notes
- Read with SPA interface pattern: compare with other SPA interface headers to understand expected `spa_api_method_r` dispatch behavior.
- Trace an implementation file that fills `spa_filter_graph_methods` to learn real property POD schemas and lifecycle ordering.
- Follow listener flow (`add_listener` + `spa_filter_graph_events`) to see when `info` vs `props_changed` is emitted in practice.

