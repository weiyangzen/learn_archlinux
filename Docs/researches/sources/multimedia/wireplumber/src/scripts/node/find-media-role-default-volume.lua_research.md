# Research: sources/multimedia/wireplumber/src/scripts/node/find-media-role-default-volume.lua

Source group: `group-026383-76d6edc51e5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/wireplumber/src/scripts/node/audio-group.lua`
- **Purpose**: Auto-groups related audio stream nodes (same `pw-audio-namespace` ancestor process) and creates one PipeWire loopback module per group/direction to treat them as a unit.
- **Important symbols/config**:
  - `PW_AUDIO_NAMESPACE = "pw-audio-namespace"`: grouping anchor in process argv.
  - `node_directions`: runtime map `node.id -> input|output`.
  - `group_loopback_modules[direction][group]`: tracks created loopback `LocalModule`s.
  - `GetNodeDirection()`, `GetNodeAudioGroup()`, `CreateStreamLoopback()`.
  - Hooks: `create-audio-group-loopback` on `node-added`, `destroy-audio-group-loopback` on `node-removed`.
- **Dependencies**:
  - `audio-group-utils` (`agutils`) for storing/querying session audio-group metadata.
  - `ProcUtils` process-tree inspection.
  - PipeWire/WirePlumber APIs: `LocalModule`, `SimpleEventHook`, `EventInterest`, `Constraint`, `Json`.
- **Integration role**: Sits in node lifecycle path; tags nodes with `session.audio-group` and materializes/drops loopback infrastructure as group membership appears/disappears.
- **Risks**:
  - Group identity depends on parent process argv shape; launcher changes can break grouping.
  - `target-object` parsing only before `--`; unusual CLI layout may be missed.
  - Cleanup removes module reference; assumes module teardown follows GC/reference semantics.
- **Study notes**:
  - Verify how `agutils.contains_audio_group()` scopes across directions.
  - Check whether simultaneous input/output groups with same name intentionally produce two loopbacks.

### `sources/multimedia/wireplumber/src/scripts/node/create-item.lua`
- **Purpose**: Converts eligible PipeWire nodes into WirePlumber session items (`si-audio-adapter` or `si-node`), manages activation/registration, and supports dynamic reconfiguration when audio feature settings change.
- **Important symbols/config**:
  - `configProperties(node)`: enriches node props (`item.node.*`, feature flags, inferred `media.type`, default `media.role`, `node.id`).
  - `items[id]`: node-id to session-item map.
  - `AsyncEventHook "node/create-item"`: create/configure/activate/register pipeline.
  - `SimpleEventHook "node/destroy-item"`: remove on node removal.
  - `reconfigureAudioAdapters()` + `Settings.subscribe("node.features.audio.*", ...)`.
- **Dependencies**:
  - `common-utils` (`cutils.mediaClassToDirection`).
  - `Settings`, `GLib`, `SessionItem`, async transition API.
- **Integration role**: Core bridge from raw nodes to linkable session-item graph used by policy/linking scripts.
- **Risks**:
  - Reconfigure path temporarily removes adapters; can cause short unlink/relink churn.
  - `item:configure()` failures are logged but item may remain removed in reconfigure flow.
  - `media.type` inference is string-match based and may fail on nonstandard media classes.
- **Study notes**:
  - Confirm ordering with scripts that expect `session-item-added` events (e.g., format forwarding).
  - Inspect settings defaults for feature toggles (`no-dsp`, monitor, control-port, mono).

### `sources/multimedia/wireplumber/src/scripts/node/filter-forward-format.lua`
- **Purpose**: For filter-paired nodes (stream + virtual device in same `node.link-group`), forwards stream port format changes to the associated virtual device node.
- **Important symbols/config**:
  - `findAssociatedLinkGroupNode(si)`: match by same `node.link-group` + computed opposite media class.
  - `onLinkGroupPortsStateChanged(...)`: on `"configured"` state, remove device, set new ports format, re-register.
  - Guard setting: `node.filter.forward-format`.
  - Uses per-item flags (`lutils:get_flags(si.id).ports_state_signal`) to avoid duplicate signal hookups.
- **Dependencies**:
  - `linking-utils` (`lutils`), `cutils.getTargetDirection` (implicitly required from shared scope), session-item object manager.
- **Integration role**: Post-creation behavior on linkables; keeps filter virtual device format synchronized with stream side.
- **Risks**:
  - Explicit remove/re-register during format update can cause transient routing disruption.
  - Implicit reliance on `cutils` being globally available; fragile if load order/scope changes.
  - Marked with FIXME; likely known edge cases not handled.
- **Study notes**:
  - Audit whether repeated rapid format changes can interleave and race.
  - Check how this interacts with `si-audio-adapter` lifecycle and pending links.

### `sources/multimedia/wireplumber/src/scripts/node/filter-graph.lua`
- **Purpose**: Applies `audioconvert.filter-graph.N` node properties to audioconvert SPA nodes using rule-driven matching.
- **Important symbols/config**:
  - `config.rules = Conf.get_section_as_json("node.filter-graph.rules", ...)`.
  - `setNodeFilterGraphParams(node, graph_params)` builds `Props` pod and calls `node:set_params`.
  - Hook `node/create-filter-graph` on `node-added` with `library.name = audioconvert/libspa-audioconvert`.
  - Rule action expected: `"create-filter-graph"` with list of graph definitions.
- **Dependencies**:
  - `Conf`, `JsonUtils.match_rules`, `Pod`, WirePlumber event/hook system.
- **Integration role**: Declarative policy entry point to inject filter graph config into audioconvert nodes at creation time.
- **Risks**:
  - Assumes parsed `graphs` is ordered and indexable; malformed config silently limits behavior.
  - Applies at node-add time only; runtime config changes likely need node recreation.
- **Study notes**:
  - Validate expected value schema in `node.filter-graph.rules` docs.
  - Check if multiple matching rules compose or overwrite.

### `sources/multimedia/wireplumber/src/scripts/node/find-media-role-default-volume.lua`
- **Purpose**: Selects which role-loopback sink should own role-based volume control metadata, prioritizing running sinks and policy priority.
- **Important symbols/config**:
  - `findHighestPriorityRoleNode(node_om)` scans `Audio/Sink` nodes named `input.loopback.sink.role.*`.
  - Uses `policy.role-based.priority`, `device.intended-roles`, running state, and fallback `node.stream.default-media-role`.
  - Writes metadata key `current.role-based.volume.control` as JSON `{name=...}`.
  - Hooks: explicit rescan event + node add/state-change triggers scheduling rescan.
- **Dependencies**:
  - `common-utils` for default metadata object.
  - `Settings`, node object manager, schedule-rescan mechanism.
- **Integration role**: Maintains global metadata consumed by role-based volume control logic/UI.
- **Risks**:
  - If no candidate found, metadata may be set with `name = nil`.
  - Priority parse (`tonumber`) may yield nil if unset/non-numeric; comparison assumptions can break ranking quality.
- **Study notes**:
  - Confirm consumer behavior when metadata `name` is missing.
  - Review rescan debounce semantics to avoid excessive rescans on flapping states.

### `sources/multimedia/wireplumber/src/scripts/node/software-dsp.lua`
- **Purpose**: Applies rule-based software DSP by loading `libpipewire-module-filter-chain` for matching nodes; optionally hides parent nodes from non-daemon clients.
- **Important symbols/config**:
  - `config.rules = Conf.get_section_as_json("node.software-dsp.rules", ...)`.
  - `filter_nodes[node.id]`: tracks loaded filter modules.
  - `hidden_nodes[bound-id]`: nodes whose permissions are masked.
  - Rule actions via `JsonUtils.match_rules`: `"create-filter"` with `filter-graph` inline or `filter-path` file.
  - `clients_om` tracks clients; new clients inherit hidden-node deny permissions.
- **Dependencies**:
  - `ObjectManager` for clients, `LocalModule`, `Conf` loader, permission update API.
- **Integration role**: Dynamic DSP insertion/policy hook plus visibility control for transformed nodes.
- **Risks**:
  - Broad `node-added` hook; rule precision is critical to avoid unintended DSP loads.
  - Permission hiding relies on per-client updates; failures may leak visibility.
  - TODO notes legacy object-manager approach, suggesting future refactor risk.
- **Study notes**:
  - Check module lifetime semantics when `filter_nodes` entry is nilled.
  - Inspect expected JSON schema for `node.software-dsp.rules` and filter-chain args.

### `sources/multimedia/wireplumber/src/scripts/node/state-stream.lua`
- **Purpose**: Persistent stream/device state manager for volume/mute/channel map/target restore and save, including compatibility path for route-settings metadata (`Notification` role).
- **Important symbols/config**:
  - Config rules: `stream.rules` transform properties before keying.
  - State backend: `State("stream-properties")` + `state_table`.
  - Hooks:
    - `restore-stream` on node-added.
    - `store-stream-props` on `Props` param changes.
    - `store-stream-target-metadata-changed` on default metadata target changes.
    - `route-settings-metadata-changed` bridge for pulse-style metadata key.
  - Key helpers: `formKey()`, `getStoredStreamProps()`, `saveStreamProps()`, `buildDefaultChannelVolumes()`.
  - Feature toggles: `node.stream.restore-props`, `node.stream.restore-target`.
- **Dependencies**:
  - `common-utils` (`parseParam`, `mediaClassToDirection`), `JsonUtils`, `Pod`, `State`, `ImplMetadata`, object managers for node/metadata.
- **Integration role**: Central persistence layer for per-stream behavior continuity across node restarts/sessions.
- **Risks**:
  - Key derivation depends on first available identifier field; identity drift can split state history.
  - Target restore uses node name lookup; renamed devices break mapping.
  - Concurrent metadata/param churn could cause stale overwrites due to last-write-wins state table.
- **Study notes**:
  - Validate precedence between explicit `target.object` props and restored targets (script intentionally skips restore when explicit set).
  - Check channel count extraction fallback behavior for non-fixed formats.

### `sources/multimedia/wireplumber/src/scripts/node/suspend-node.lua`
- **Purpose**: Auto-suspends idle/error audio/video nodes after timeout to save resources.
- **Important symbols/config**:
  - `sources[bound-id]`: active timeout handles per node.
  - Hook on `node-state-changed` for `Audio/*` and `Video/*`.
  - Timeout source set when state becomes `idle` or `error`; defaults to 5s or `session.suspend-timeout-seconds`.
  - Sends `node:send_command("Suspend")` if node is still bound.
- **Dependencies**:
  - `Core.timeout_add`, feature flag check `Feature.Proxy.BOUND`, standard node command interface.
- **Integration role**: Lightweight power/resource policy reacting to runtime node state transitions.
- **Risks**:
  - Aggressive timeout may impact UX for bursty workloads (frequent suspend/resume churn).
  - `error` state treated like idle; may mask underlying fault patterns by suspending quickly.
- **Study notes**:
  - Confirm backend-specific resume behavior and latency after suspend.
  - Audit per-node timeout overrides in real deployments to tune churn vs savings.

