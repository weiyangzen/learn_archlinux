# Research: sources/multimedia/wireplumber/src/scripts/monitors/v4l2/enumerate-device.lua

Source group: `group-026382-b87e79b1ab80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/wireplumber/src/scripts/monitors/v4l2/create-device.lua`
- **Purpose**: Materializes a V4L2 `SpaDevice` after a `create-v4l2-device` event and registers child camera nodes when the device emits `create-object`.
- **Important symbols/config**
  - `config.rules = Conf.get_section_as_json("monitor.v4l2.rules", Json.Array {})`
  - Hook: `monitor/v4l2/create-device` (`after = "monitor/v4l2/name-device"`)
  - `createV4l2camNode(...) -> mutils:register_cam_node(...)`
  - Disable gate: `properties["device.disabled"]` via `cutils.parseBool`
- **Dependencies**
  - `common-utils` (`parseBool`)
  - `monitor-utils` (`register_cam_node`)
  - WirePlumber APIs: `SimpleEventHook`, `EventInterest`, `JsonUtils.match_rules_update_properties`, `SpaDevice`, `Feature.*`
- **Integration role**
  - Consumes normalized properties from `name-device.lua`, applies rule overrides, creates/binds device, and stores it under parent via `store_managed_object`.
  - Bridges device-level discovery to node-level creation through `create-object` callback.
- **Risks**
  - `device.name` may be missing during disabled logging (`.. properties["device.name"]`) if upstream naming fails.
  - Behavior depends heavily on external rule JSON; invalid/overbroad rules can silently alter creation.
- **Study notes**
  - Inspect `monitor-utils.register_cam_node` to confirm exact node-event emission and id lifecycle.
  - Check rule schema for `monitor.v4l2.rules` precedence/merge semantics.

### `sources/multimedia/wireplumber/src/scripts/monitors/v4l2/create-node.lua`
- **Purpose**: Creates a PipeWire node proxy for `create-v4l2-device-node` events after node naming/normalization.
- **Important symbols/config**
  - Hook: `monitor/v4l2/create-node` (`after = "monitor/v4l2/name-node"`)
  - Rule application: `JsonUtils.match_rules_update_properties(config.rules, properties)`
  - Disable gate: `properties["node.disabled"]`
  - Node creation: `Node("spa-node-factory", properties)` then `activate(Feature.Proxy.BOUND)`
- **Dependencies**
  - `common-utils`, `monitor-utils` (required though `mutils` not used directly here)
  - WirePlumber event/hook + node APIs
- **Integration role**
  - Final node instantiation step in V4L2 path; persists node under parent with `node-sub-id`.
- **Risks**
  - `factory` is read from event but not directly used in `Node(...)`; assumes `name-node.lua` already injected correct `properties["factory.name"]`.
  - Disabled log string lacks a space (`"V4L2 node" .. node.name`).
- **Study notes**
  - Verify that all producer paths set `factory.name` before this hook.
  - Confirm whether failures in `Node(...)` are surfaced/logged elsewhere (no explicit nil-check here).

### `sources/multimedia/wireplumber/src/scripts/monitors/v4l2/enumerate-device.lua`
- **Purpose**: Starts V4L2 udev enumeration and converts discovered objects into internal `create-v4l2-device` events.
- **Important symbols/config**
  - `config.properties = Conf.get_section_as_properties("monitor.v4l2.properties")`
  - Enumerator: `SpaDevice("api.v4l2.enum.udev", config.properties)`
  - Callback `createCamDevice(...)` builds event, sets `device-properties`, `factory`, `device-sub-id`, pushes via `EventDispatcher`.
- **Dependencies**
  - `common-utils` (required but unused in this file)
  - WirePlumber plugins/events (`Plugin.find("standard-event-source")`, `EventDispatcher`)
  - V4L2 SPA plugin (`api.v4l2.enum.udev`)
- **Integration role**
  - Entry point for the whole V4L2 monitor chain; no enumerate-device means no downstream naming/creation hooks.
- **Risks**
  - `source` is assigned without `local` (global leakage/shared mutable state across scripts).
  - If `standard-event-source` plugin lookup fails, event creation path likely breaks at runtime.
  - Missing/broken SPA plugin degrades camera support (explicitly logged).
- **Study notes**
  - Validate expected keys in `monitor.v4l2.properties`.
  - Check whether global `source` is intentional cache pattern in surrounding scripts.

### `sources/multimedia/wireplumber/src/scripts/monitors/v4l2/name-device.lua`
- **Purpose**: Canonicalizes device identity/metadata before actual device creation.
- **Important symbols/config**
  - Hook: `monitor/v4l2/name-device` on `create-v4l2-device`
  - Name synthesis: `v4l2_device.<device.name|bus-id|bus-path|id>` + sanitization `gsub("([^%w_%-%.])","_")`
  - Dedup loop uses `mutils.find_duplicate(...)` with suffix `.2`..`.99`
  - Description fallback chain ending in `"Unknown device"`
- **Dependencies**
  - `monitor-utils` (`find_duplicate`)
  - WirePlumber event mutation (`event:set_data`)
- **Integration role**
  - Establishes stable `device.name` and `device.description` consumed by later creation and node naming.
- **Risks**
  - Dedup bounded to 99 attempts; pathological collisions beyond that are not handled.
  - Assumes duplicate search scope in `find_duplicate` matches desired parent namespace.
- **Study notes**
  - Confirm `find_duplicate` semantics (managed objects only? includes pending objects?).
  - Check consistency with other monitor families (ALSA/BlueZ) for naming strategy parity.

### `sources/multimedia/wireplumber/src/scripts/monitors/v4l2/name-node.lua`
- **Purpose**: Enriches raw node properties (identity, descriptions, priorities, required keys) before node creation.
- **Important symbols/config**
  - Hook: `monitor/v4l2/name-node` on `create-v4l2-device-node`
  - Required fields set:
    - `properties["device.id"] = parent["bound-id"]`
    - `properties["factory.name"] = factory`
  - Defaults:
    - `node.pause-on-idle = false`
    - `node.description` from device description + `" (V4L2)"`
    - `priority.session = 1000 - (videoN * 10)` from `api.v4l2.path`
  - Deduplication via `mutils.find_duplicate` similarly to device naming.
- **Dependencies**
  - `monitor-utils`
  - Parent device properties (`parent.properties`) from prior stages
- **Integration role**
  - Last normalization pass before `create-node.lua`; critical for routing, user-visible labels, and session priority.
- **Risks**
  - **Potential name-construction precedence issue**: Lua `or` vs `..` precedence may yield bare `"v4l2_output"` for sink factories without `.<device>` suffix.
  - `node.nick` calculation calls `nick:gsub(...)`; if all nick fallback sources are nil, this can error.
  - Priority heuristic assumes `/dev/videoN` format; unusual device paths may produce unexpected priority.
- **Study notes**
  - Re-check Lua operator precedence in this expression and test sink/source factory cases.
  - Verify if upstream always guarantees at least one non-nil nick source.
  - Compare priority strategy with policy expectations in session manager config.

