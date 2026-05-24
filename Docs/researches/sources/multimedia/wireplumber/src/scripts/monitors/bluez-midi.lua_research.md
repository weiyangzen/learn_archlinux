# Research: sources/multimedia/wireplumber/src/scripts/monitors/bluez-midi.lua

Source group: `group-026380-3132f96abb3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/wireplumber/src/scripts/monitors/alsa-midi.lua`
- **Purpose**: Conditionally creates a single ALSA MIDI bridge node (`api.alsa.seq.bridge`) when `/dev/snd/seq` is available; optionally watches `/dev/snd` to create it later.
- **Key symbols/config**
  - `defaults.node_properties`: fallback node identity and low driver priority (`priority.driver=1`, `priority.session=100`) for fallback behavior.
  - `config.monitoring`: `monitor.alsa-midi.monitoring` feature gate.
  - `CreateMidiNode()`: builds/activates `Node("spa-node-factory", ...)`.
  - `SND_SEQ_PATH`: probe target (`/dev/snd/seq`).
- **Dependencies**
  - WirePlumber globals: `Core`, `Conf`, `Node`, `Feature`, `Plugin`, `GLib`.
  - Optional plugin: `file-monitor-api`.
- **Integration role**: Lightweight MIDI monitor path parallel to audio monitors; it does not enumerate many objects, just ensures MIDI bridge presence.
- **Risks**
  - Only reacts to `attribute-changed` for exact `SND_SEQ_PATH`; other event patterns may not trigger creation.
  - Watch is removed after creation/pre-unmount; remount timing depends on external plugin behavior.
- **Study notes**
  - Compare with runtime policy for node priority fallback rationale (`pipewire#3562` comment).
  - Confirm whether `GLib.access(...,"rw")` behavior matches target permissions model on all distros.

---

### `sources/multimedia/wireplumber/src/scripts/monitors/alsa.lua`
- **Purpose**: Full ALSA card/device monitor and node factory pipeline, including ACP handling, naming/deduplication, rule application, split-PCM support, and optional D-Bus device reservation.
- **Key symbols/config**
  - Constants: `SPLIT_PCM_PARENT_OFFSET=256`, `SPLIT_PCM_OFFSET=512` (managed-object ID namespaces).
  - `config.reserve_device`, `config.properties`, `config.rules`.
  - Name/index tables: `device_names_table`, `node_names_table`, `id_name_table`.
  - Core functions: `prepareDevice`, `createDevice`, `createNode`, `removeNode`, `createMonitor`.
  - Split PCM: `createSplitPCMHWNode`, `createSplitPCMLoopback`, `split_nodes_om` reassignment logic.
  - Reservation flow: `rd_plugin` + state callbacks (`acquired`/`available`/`busy`).
- **Dependencies**
  - WirePlumber objects: `SpaDevice`, `Node`, `LocalModule`, `ObjectManager`, `Interest`, `Constraint`, `JsonUtils`, `Settings`, `I18n`.
  - Plugins: optional `reserve-device`.
- **Integration role**: Primary ALSA backend monitor feeding WirePlumber’s managed object graph; applies policy-facing metadata (media class, priority, naming, icons).
- **Risks**
  - High complexity/statefulness: multiple ID spaces and tables can desync if unexpected object lifecycle occurs.
  - Rule mutations (`monitor.alsa.rules`) can disable or reshape devices/nodes dramatically.
  - Split-PCM path creates hidden HW nodes + loopbacks; misconfiguration can duplicate or orphan nodes.
  - Reservation D-Bus state flaps recreate monitor and may churn objects.
- **Study notes**
  - Trace `id_name_table` lifecycle during hotplug/remove for leak/collision checks.
  - Validate `priority.*` heuristics against modern profile naming patterns.
  - Inspect how downstream policy scripts depend on properties set here (`device.routes`, `node.pause-on-idle`, etc.).

---

### `sources/multimedia/wireplumber/src/scripts/monitors/bluez-midi.lua`
- **Purpose**: Monitors BlueZ MIDI devices and creates BLE MIDI server nodes; optional seat-aware activation via logind.
- **Key symbols/config**
  - `config.seat_monitoring`, `config.properties`, `config.servers`, `config.rules`.
  - Default server list: `{"bluez_midi.server"}`.
  - `createMonitor()`: `SpaDevice("api.bluez5.midi.enum", ...)` with `create-object` -> `createNode`.
  - `createServers()`: explicit local BLE MIDI server node creation (`api.bluez5.midi.node`).
  - `setLatencyOffset()`: converts `node.latency-offset-msec` to `Props.latencyOffsetNsec`.
- **Dependencies**
  - WirePlumber globals + `JsonUtils`, `Pod`.
  - Optional plugin: `logind`.
- **Integration role**: Complements classic Bluetooth audio monitor with MIDI-specific device enumeration and optional server endpoints.
- **Risks**
  - Node naming dedup is local-table based; lifecycle mismatches could block intended names until reset.
  - Seat monitoring disables monitor/servers entirely when inactive (expected, but may surprise headless/session-edge setups).
- **Study notes**
  - Check rule schema compatibility for `monitor.bluez-midi.rules` with latency tuning.
  - Verify server list semantics if multiple named servers are configured.

---

### `sources/multimedia/wireplumber/src/scripts/monitors/bluez.lua`
- **Purpose**: Main BlueZ audio monitor handling BT device creation, profile-driven node creation, optional SCO offload loopbacks, device-set combine streams, and headset autoswitch loopback source behavior.
- **Key symbols/config**
  - Constants: `COMBINE_OFFSET=64`, `LOOPBACK_SOURCE_ID=128`, `DEVICE_SOURCE_ID=0`, `DEVICE_SINK_ID=1`.
  - `config.seat_monitoring`, `config.properties`, `config.rules`; forced `api.bluez5.connection-info=true`.
  - Managers: `devices_om`, `nodes_om`, `device_set_nodes_om`.
  - Major functions: `createMonitor`, `createDevice`, `createNode`, `createSetNode`, `createOffloadScoNode`, `CreateDeviceLoopbackSource`, `checkProfiles`, `evaluateAutoswitch`.
  - Autoswitch hook: `Settings.subscribe("bluetooth.autoswitch-to-headset-profile", ...)`.
- **Dependencies**
  - WirePlumber APIs (`SpaDevice`, `LocalNode`, `LocalModule`, `ObjectManager`, `Pod`, `Json`).
  - Optional `logind` for seat-aware monitor lifecycle.
- **Integration role**: Central Bluetooth audio orchestration layer between BlueZ SPA enumeration and policy-facing nodes/modules; manages dynamic profile/connection transitions.
- **Risks**
  - Complex branching across factory/profile/offload/set-leader paths increases regression surface.
  - Managed-object indirection (`monitor` -> `spa_device` lookup by `spa.object.id`) is sensitive to ID/string mismatches.
  - Autoswitch loopback creation/destruction depends on timely profile param events.
  - Device-set combine logic relies on JSON member/channel correctness.
- **Study notes**
  - Map all factory strings observed at runtime (`a2dp`, `sco`, `media.*`) to verify branch coverage.
  - Validate offload and autoswitch interactions (possible duplicate/competing loopback semantics).
  - Check how policy scripts expect `bluez5.profile="off"` initialization and subsequent profile activation timing.

