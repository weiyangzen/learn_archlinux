# Research: sources/multimedia/wireplumber/tests/scripts/scripts/lib/test-utils.lua

Source group: `group-026397-798950a577bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/wireplumber/tests/scripts/scripts/lib/test-utils.lua`

### Purpose
Test helper Lua module for WirePlumber script tests. It creates test nodes/streams, tracks corresponding `linkable` session-items asynchronously, manipulates metadata defaults/targets, and exposes readiness checks used by test scripts.

### Important symbols and configuration
- `u.nodes`: map of created device nodes by `node.name`.
- `u.lnkbls`: map of resolved linkables by `node.name` (or `"stream-node"` placeholder).
- `u.lnkbl_count`: expected number of linkables to wait for.
- `u.createDeviceNode(name, media_class, props)`:
  - Builds adapter node properties (`node.name`, `media.class`, `factory.name`).
  - Uses `support.null-audio-sink` for `Audio/Sink`, otherwise `audiotestsrc`.
  - Activates node and increments expected linkable count.
- `SimpleEventHook "linkable-added@test-utils-linking"`:
  - Listens for `session-item-added` where interface is `linkable` and factory contains `si-audio-adapter` or `si-node`.
  - Populates `u.lnkbls[name]`.
  - If `name == "default-device-node"`, writes `default.configured.audio.sink/source` in default metadata.
- `u.script_tester_plugin = Plugin.find("script-tester")`.
- `u.createStreamNode(stream_type, props)`:
  - Calls plugin `create-stream`; tracks placeholder `"stream-node"` and expected count.
- `u.restartPlugin(name)`: calls plugin `restart-plugin`.
- Metadata lookups (asserted non-nil):
  - `u.default_metadata` (`metadata.name = "default"`).
  - `u.settings_metadata` (`metadata.name = "sm-settings"`).
- `u.setTargetInMetadata(prop, target_node_name, target_property)`:
  - Sets stream-node target on `default_metadata` using stream node id and target node property.
- `u.linkablesReady()`:
  - Returns true when populated linkables count matches `u.lnkbl_count`.

### Dependencies
- `common-utils` module (`require("common-utils")`), especially object-manager access.
- WirePlumber Lua runtime objects/APIs: `Node`, `Features`, `Log`, `SimpleEventHook`, `EventInterest`, `Constraint`, `Plugin`, `Json`, metadata `set`.
- Relies on `script-tester` plugin-provided RPC calls (`create-stream`, `restart-plugin`).

### Integration role
Acts as shared test infrastructure for higher-level Lua test scripts: orchestrates synthetic node/stream creation, waits for async session-item materialization, and configures routing/default behavior through metadata to drive deterministic test scenarios.

### Risks / caveats
- `node = Node(...)` is assigned without `local`; this leaks/overwrites a global.
- `setTargetInMetadata` assumes `u.lnkbls["stream-node"]` and target linkable already exist; ordering races can cause nil indexing.
- `linkablesReady()` only checks count equality; stale/incorrect entries are not validated semantically.
- Default-device metadata logic is name-sensitive (`"default-device-node"` hardcoded).
- Event hook handles only `session-item-added`; removals are not tracked despite comment mentioning add/remove.

### Study notes
- Understand WirePlumber’s async activation + event model: node activation callback and session-item-added hook are both required before linkables are usable.
- Metadata keys here are central to default-device and stream-target behavior in tests.
- For debugging flaky tests, inspect timing between `create*` calls, hook execution, and `linkablesReady()` polling.

