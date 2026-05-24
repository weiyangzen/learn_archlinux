# Research: sources/multimedia/wireplumber/src/scripts/monitors/libcamera/enumerate-device.lua

Source group: `group-026381-f6fb828e6cf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `create-device.lua`
**Purpose**
- Handles `create-libcamera-device` events and instantiates a libcamera `SpaDevice` from event data.

**Important symbols / config**
- `config.rules = Conf.get_section_as_json("monitor.libcamera.rules", Json.Array {})`: JSON rule set used to mutate properties.
- `createLibcamNode(...)`: callback wired to device `"create-object"`; delegates node registration to `mutils:register_cam_node`.
- `SimpleEventHook`:
  - `name = "monitor/libcamera/create-device"`
  - `after = "monitor/libcamera/name-device"` (depends on naming pass first)
  - interest: `event.type == "create-libcamera-device"`.

**Dependencies**
- `common-utils` (`cutils.parseBool`)
- `monitor-utils` (`register_cam_node`)
- WirePlumber globals/APIs: `Conf`, `JsonUtils`, `SpaDevice`, `Feature`, `EventInterest`, `EventDispatcher` flow context.

**Integration role**
- Sits between device enumeration/name normalization and live object activation.
- Applies policy rules, respects `device.disabled`, activates/binds the device, and stores it as managed object on parent.

**Risks**
- Rule-based property rewrite can unintentionally disable or misconfigure devices.
- If `factory` is wrong/unavailable, device creation fails with warning only.
- Dedicated node creation is indirect via callback; failures there are outside this file.

**Study notes**
- Key control points: `JsonUtils.match_rules_update_properties` and `device:connect("create-object", ...)`.
- `device.disabled` is a hard gate before any object activation.

---

## `create-node.lua`
**Purpose**
- Handles `create-libcamera-device-node` events and creates/activates local PipeWire nodes.

**Important symbols / config**
- Shared rules: `monitor.libcamera.rules` loaded as JSON.
- Hook:
  - `name = "monitor/libcamera/create-node"`
  - `after = "monitor/libcamera/name-node"`
  - interest: `event.type == "create-libcamera-device-node"`.
- Node creation: `LocalNode("spa-node-factory", properties)` then `activate(Feature.Proxy.BOUND)`.

**Dependencies**
- `common-utils` (`parseBool` for `node.disabled`)
- `monitor-utils` (required but not directly used here; likely consistency with monitor script stack)
- WirePlumber runtime: `LocalNode`, `Feature`, event APIs, `JsonUtils`.

**Integration role**
- Final node materialization stage after naming/priority metadata has been assigned.
- Stores resulting node under `node-sub-id` in parent managed objects.

**Risks**
- No explicit error check if `LocalNode(...)` returns nil before `activate`; potential runtime fault depending on API guarantees.
- `node.disabled` policy can silently suppress expected camera nodes (notice-level log only).

**Study notes**
- This is the terminal stage for node creation in the event chain; failures here surface as missing camera nodes.

---

## `enumerate-device.lua`
**Purpose**
- Starts libcamera device discovery and converts SPA monitor callbacks into WirePlumber events.

**Important symbols / config**
- `config.properties = Conf.get_section_as_properties("monitor.libcamera.properties")`: passed to enumerator SPA device.
- `monitor = SpaDevice("api.libcamera.enum.manager", config.properties)`: creates enumerator.
- `createCamDevice(...)` callback:
  - lazily resolves `source = Plugin.find("standard-event-source")`
  - emits `create-libcamera-device` event with `device-properties`, `factory`, `device-sub-id`.

**Dependencies**
- `common-utils` required (not used directly in shown code).
- `Plugin.find("standard-event-source")`, `EventDispatcher.push_event`.
- SPA plugin: `api.libcamera.enum.manager` from PipeWire/libcamera stack.

**Integration role**
- Entry point of libcamera monitor pipeline.
- Bridges low-level SPA enumeration to high-level scripted event hooks (`name-device` → `create-device` etc.).

**Risks**
- If SPA plugin missing/broken, monitoring degrades (logged notice; no fallback path).
- Event source is assumed available; if missing, event creation path breaks.
- Global `source = source or ...` implies shared mutable state across callback invocations.

**Study notes**
- Confirm this file loads early in monitor startup; without it, downstream hooks never trigger.

---

## `name-device.lua`
**Purpose**
- Normalizes and deduplicates libcamera device identity fields before device creation.

**Important symbols / config**
- Hook `monitor/libcamera/name-device`, interest `create-libcamera-device`.
- Name derivation:
  - Prefix `libcamera_device.`
  - base from `device.name` / `device.bus-id` / `device.bus-path` / `id`
  - sanitized via `gsub("([^%w_%-%.])", "_")`.
- Dedup loop `counter = 2..99` using `mutils.find_duplicate(parent, id, "device.name", ...)`.
- Description fallback chain: `device.description` → `device.product.name` → `"Unknown device"`.

**Dependencies**
- `monitor-utils` for duplicate detection.
- Event APIs for mutating event payload in-place.

**Integration role**
- Ensures downstream creation receives stable `device.name` and non-empty `device.description`.
- Runs before `create-device` via explicit `after` dependency there.

**Risks**
- Deduplication capped at `.99`; pathological collisions beyond that unresolved.
- Name sanitization may collapse distinct raw names into same sanitized value, increasing collision probability.

**Study notes**
- Device naming convention (`libcamera_device.*`) is later consumed by node naming logic in `name-node.lua`.

---

## `name-node.lua`
**Purpose**
- Populates required node metadata (IDs/factory/name/description/nick/priority) for libcamera device nodes.

**Important symbols / config**
- Hook `monitor/libcamera/name-node`, interest `create-libcamera-device-node`.
- Required fields (comment explicitly warns):  
  - `properties["device.id"] = parent["bound-id"]`  
  - `properties["factory.name"] = factory`
- Defaults:
  - `node.pause-on-idle = false`
  - `node.name` built from factory role + stripped device name; sanitized.
  - Dedup loop (2..99) via `mutils.find_duplicate`.
  - `node.description` location-aware (`front`/`back` via `I18n.gettext`), colon replaced with space.
  - `node.nick` fallback from node/device product/description/nick; colon sanitized.
  - `priority.session` default base `700`, boosted by location (`external` +150, `front` +100, `back` +50).

**Dependencies**
- `monitor-utils` duplicate check.
- Parent device properties (`parent.properties`) from earlier device lifecycle.
- `I18n.gettext` for localized descriptions.

**Integration role**
- Critical metadata preparation step before `create-node.lua` instantiates `LocalNode`.
- Encodes policy for naming and session priority selection among camera sources.

**Risks**
- Uses `nick:gsub(...)` without nil guard; if all nick fallbacks missing, this can error.
- Expression for node name has subtle precedence; role prefix logic should be tested for non-`sink`/`source` factories.
- Priority heuristics are static and may conflict with user/session policy expectations.

**Study notes**
- This file contains most policy decisions for camera node UX (names shown to users, ordering priority).

---

## Cross-file integration notes (group-level)
- Event pipeline is:
  1. `enumerate-device.lua` emits `create-libcamera-device`.
  2. `name-device.lua` enriches device properties.
  3. `create-device.lua` creates/activates device and wires node creation callback.
  4. Node creation event (`create-libcamera-device-node`) is named in `name-node.lua`.
  5. `create-node.lua` instantiates the final `LocalNode`.
- Two config surfaces drive behavior:
  - `monitor.libcamera.properties` (enumerator creation)
  - `monitor.libcamera.rules` (property mutation + enable/disable gates).
- Main failure modes are missing SPA plugin, overly broad rule mutations, and nil-sensitive string operations in node naming/nick handling.

