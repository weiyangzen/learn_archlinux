# Research: sources/multimedia/wireplumber/src/scripts/session-services.lua

Source group: `group-026374-44fb408f4c39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `fallback-sink.lua`
- **Purpose**: Ensures an always-available audio sink by creating a dummy fallback sink (`auto_null`) when no real `Audio/Sink` nodes exist, and removing it when real sinks appear.
- **Important symbols/config**:
  - `sink_ids`: tracks current non-fallback sink object IDs.
  - `fallback_node`: current fallback `LocalNode` handle.
  - `node_om`: `ObjectManager` filtered to `media.class=Audio/Sink`, excluding `wireplumber.is-virtual=true` and `wireplumber.is-fallback=true`.
  - Fallback properties: `factory.name="support.null-audio-sink"`, `node.virtual=true`, `wireplumber.is-fallback=true`, `priority.session=500`, stereo @ 48kHz.
  - `checkSinksAfterTimeout()`: 1s debounce via `Core.timeout_add`.
- **Dependencies**: WirePlumber Lua API (`ObjectManager`, `Interest`, `Constraint`, `LocalNode`, `Feature.Proxy.BOUND`, `Core.timeout_add`, `Log`).
- **Integration role**: Session resilience component; reacts to node add/remove events and keeps graph usable for clients expecting a sink.
- **Risks**:
  - Globals (`sink_ids`, `fallback_node`, `timeout_source`) are not `local`; possible accidental cross-script pollution.
  - Delay window (1s debounce) may briefly expose no sink.
  - Removal via `fallback_node = nil` assumes lifecycle cleanup by object ownership/GC semantics.
- **Study notes**:
  - Verify teardown semantics of `LocalNode` when Lua reference is dropped.
  - Check whether `priority.session=500` can unexpectedly affect default-node policy in mixed setups.

## `metadata.lua`
- **Purpose**: Creates and activates a default metadata object named from script args.
- **Important symbols/config**:
  - `Script.async_activation = true`: activation is completed asynchronously.
  - `args = (...):parse(1)`; expects `metadata.name`.
  - `impl_metadata = ImplMetadata(metadata_name)` then `activate(Features.ALL, cb)`.
  - On failure: `Script:finish_activation_with_error(...)`; on success: `Script:finish_activation()`.
- **Dependencies**: WirePlumber script runtime (`Script`, `WpSpaJson` parsing), `ImplMetadata`, `Features.ALL`, `Log`.
- **Integration role**: Generic metadata provider script used by configuration-driven metadata instantiation.
- **Risks**:
  - No explicit guard if `metadata.name` is missing before concatenation/logging.
- **Study notes**:
  - Check caller-side config guaranteeing `metadata.name`.
  - Compare with other metadata scripts for error-handling consistency.

## `session-services.lua`
- **Purpose**: Publishes `session.services` property based on enabled WirePlumber features.
- **Important symbols/config**:
  - `features_to_services`: map from feature flags (e.g., `monitor.alsa`, `policy.default-nodes`) to service tags.
  - `Core.test_feature(k)`: gates inclusion.
  - Dedup via map `services[s]=s`, then flatten to `services_array`.
  - `Core.update_properties{["session.services"]="[...]"}`.
- **Dependencies**: `Core.test_feature`, `Core.update_properties`.
- **Integration role**: Exposes active service capabilities for downstream policy/components via a single session property.
- **Risks**:
  - String formatting is manual (`"[a, b]"`), not structured JSON; consumers must match this representation.
  - Iteration with `pairs` yields non-deterministic ordering, so output order may vary.
- **Study notes**:
  - Confirm expected parser/consumer for `session.services`.
  - If stable output matters, sort `services_array` before concatenation.

## `sm-objects.lua`
- **Purpose**: Implements on-demand object loading via `sm-objects` metadata entries; supports runtime creation/replacement/removal of specific object types.
- **Important symbols/config**:
  - `on_demand_objects`: registry keyed by `"<key>@<subject>"`.
  - `object_constructors`:
    - `"pw-module"` → `LocalModule`
    - `"metadata"` → custom constructor creating `ImplMetadata(name, args)` and activating it.
  - `handle_metadata_changed(...)`:
    - `key == nil` clears all objects.
    - Existing object with same key/subject is dropped before reload.
    - `value` must be JSON object with required `type` and `name`.
    - Unknown type / malformed payload logs warnings and aborts.
  - Activates `objects_metadata = ImplMetadata("sm-objects")`; on success connects `"changed"` signal.
- **Dependencies**: `ImplMetadata`, `LocalModule`, `Json.Raw`, `Features.ALL`, `Log`.
- **Integration role**: Dynamic extension point allowing clients to inject modules/metadata into daemon lifecycle through metadata protocol.
- **Risks**:
  - Powerful loading surface; policy/permission boundaries are critical (script comments imply subject-based control intent but enforcement is external).
  - Clearing metadata (`key=nil`) drops all tracked objects at once.
  - Constructor failures for `"pw-module"` are not explicitly handled here.
- **Study notes**:
  - Trace where metadata write permissions are enforced.
  - Validate object destruction semantics when table entries are nulled (module unload/metadata teardown behavior).

