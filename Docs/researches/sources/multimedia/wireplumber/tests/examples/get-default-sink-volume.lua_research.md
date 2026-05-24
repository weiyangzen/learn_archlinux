# Research: sources/multimedia/wireplumber/tests/examples/get-default-sink-volume.lua

Source group: `group-026392-aba90476d5c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `bt-pinephone.lua`
- **Purpose**: Platform-specific WirePlumber policy example for PinePhone; switches ALSA platform routes when Bluetooth SCO offload nodes start/stop.
- **Important symbols/config**:
  - `devices_om`: tracks all `device` objects.
  - `nodes_om`: tracks Bluetooth put nodes (`node.name` glob `*.bluez_*put*`) with `device.id`.
  - `parseParam(param, id)`: extracts route/profile properties when pod object id matches.
  - `setPlatformRoute(route_name, direction)`: finds `alsa_card.platform-sound`, maps desired enum route name to index, sets `Route` param.
  - Route names hardcoded: `"[Out] BluetoothHeadset"`, `"[In] BluetoothHeadset"`, fallback `"[Out] Earpiece"`, `"[In] DigitalMic"`.
- **Dependencies**: WirePlumber Lua runtime (`wpexec`), `ObjectManager`, `Interest`, `Constraint`, SPA Pod APIs (`Pod.Object`), device `Route` / `EnumRoute` params.
- **Integration role**: Hooks node `state-changed` and pushes platform route changes in reaction to SCO node runtime state.
- **Risks**:
  - Assumes PinePhone route names and `alsa_card.platform-sound` exist exactly.
  - Uses non-local variables in loops (`route`, `enum_route`, `route_index`) which may leak/retain stale state in Lua.
  - `if route.index == route_index` can fail if `route`/`route_index` unset.
- **Study notes**: Good reference for event-driven device param mutation, but should be hardened with nil checks and local variable scoping.

## `bt-profile-switch.lua`
- **Purpose**: Standalone policy example that switches all BlueZ devices to HSP/HFP when Zoom VoiceEngine appears, and back to A2DP on disconnect.
- **Important symbols/config**:
  - `devices_om`: BlueZ devices (`device.api = bluez5`).
  - `clients_om`: client filter for `application.name = "ZOOM VoiceEngine"`.
  - `set_profile(profile_name)`: scans `EnumProfile`, picks matching `index`, applies `Profile` pod.
  - Target profiles: `"headset-head-unit"` and `"a2dp-sink"`.
- **Dependencies**: WirePlumber object managers/signals, BlueZ profile enumeration, SPA Pod profile param write.
- **Integration role**: Demonstrates app-presence-driven Bluetooth profile policy outside core WP policy engine.
- **Risks**:
  - Global switch for all BlueZ devices, not per active device/client route.
  - Only exact app name match; alternative Zoom process names won’t trigger.
  - No explicit handling when profile not available on a device.
- **Study notes**: Clear minimal pattern for client-triggered policy; useful base for selective device constraints.

## `filter-chain.lua`
- **Purpose**: Shows how to load a PipeWire module requiring JSON args; builds a 6-band EQ filter graph and loads `libpipewire-module-filter-chain`.
- **Important symbols/config**:
  - `args` Lua table transformed to `Json.Object` then string.
  - `filter.graph` with six builtin biquad nodes (`bq_lowshelf`, `bq_peaking`, `bq_highshelf`) and serial links.
  - `capture.props` (`media.class = "Audio/Sink"`, `node.name = effect_input.eq6`).
  - `playback.props` (`node.name = effect_output.eq6`, `node.passive = true`).
  - `LocalModule("libpipewire-module-filter-chain", args_string, properties)`.
- **Dependencies**: WirePlumber Lua `Json` helpers, local PipeWire module availability, module-filter-chain schema.
- **Integration role**: Example for dynamic module injection and complex JSON graph construction from Lua.
- **Risks**:
  - Hardcoded frequencies/Q/gain and node names may conflict with existing graph or desired tuning.
  - No error handling around module load success/failure.
- **Study notes**: Good template for building JSON incrementally in Lua before module load.

## `get-default-sink-volume.lua`
- **Purpose**: Minimal API usage sample to fetch and print default sink volume.
- **Important symbols/config**:
  - `Core.require_api("default-nodes", "mixer", cb)`.
  - `mixer.scale = "cubic"` (PulseAudio-like scale).
  - `default_nodes:call("get-default-node", "Audio/Sink")`.
  - `mixer:call("get-volume", id)` and `Debug.dump_table(volume)`.
- **Dependencies**: WirePlumber APIs `default-nodes` and `mixer`.
- **Integration role**: Demonstrates API-module loading and synchronous-style RPC calls in callback flow.
- **Risks**:
  - No nil/error checks if no default sink or API call failure.
- **Study notes**: Useful smallest example for querying node-level mixer state.

## `interactive.lua`
- **Purpose**: Interactive exploration script for PipeWire/WirePlumber state: args parsing, core info dump, and object listing by type/class.
- **Important symbols/config**:
  - `argv = ...; argv:parse()` for CLI table input.
  - `Core.get_info()` prints daemon/core properties.
  - Global `obj_mgr` (must persist for async signal lifecycle).
  - `installed` callback enumerates `client`, `device`, and filtered `node` sets via `Interest`+`Constraint`.
  - `printNode()` formats stream vs device node output by `media.class`.
- **Dependencies**: WirePlumber main loop behavior, object manager install signal timing, GObject proxy properties (`bound-id`, `global-properties`).
- **Integration role**: Diagnostic/reference script for object discovery and constraint-based iteration.
- **Risks**:
  - Assumes certain properties always exist (`application.name`, `node.description`, etc.).
  - Intended for interactive mode; `Core.quit()` behavior noted as mode-dependent.
- **Study notes**: Strong learning file for lifecycle: activate manager -> wait installed -> iterate snapshot.

## `meson.build`
- **Purpose**: Builds the C example executable `node-extra-params` for tests/examples.
- **Important symbols/config**:
  - `executable('node-extra-params', 'node-extra-params.c', install: false, dependencies: [wp_dep])`.
- **Dependencies**: Meson, `wp_dep` (WirePlumber dev dependency) defined in parent build context.
- **Integration role**: Registers sample binary in example build graph without installation.
- **Risks**:
  - None in-file; depends on external definition of `wp_dep`.
- **Study notes**: Minimal Meson pattern for non-installed example utilities.

## `node-extra-params.c`
- **Purpose**: Demonstrates correct construction of `Props` param containing nested `params` key/value POD structure, populated from CLI JSON array, then applied to a target node.
- **Important symbols/config**:
  - `Data` struct stores loop/core/object-manager and CLI args (`arg_id`, `arg_params`).
  - `construct_params_pod()`: parses JSON array alternating key/value, builds inner struct pod, wraps into outer `"Props"` object with `"params"` field.
  - `on_core_activated()`: creates object manager, constrains by node `bound-id`, requests `WP_PIPEWIRE_OBJECT_FEATURES_ALL`, installs OM.
  - `on_om_installed()`: looks up node, calls `wp_pipewire_object_set_param(... "Props" ...)`, then `wp_core_sync()` and quits in callback.
  - `main()`: initializes WP, parses args, activates core connection, runs main loop.
- **Dependencies**: `libwp`/GLib (`wp/wp.h`, `GMainLoop`, `GObject`), SPA JSON/POD APIs, async activation/sync callbacks.
- **Integration role**: Reference implementation for low-level param writing where plain property sets are insufficient.
- **Risks**:
  - Argument validation bug: checks `argc < 2` but uses `argv[2]`; should require at least 3 args.
  - No null-check on node lookup before `set_param`.
  - Type inference only covers int/float/bool/string; other JSON types not handled.
  - Odd-length key/value arrays only warn, still proceed.
- **Study notes**: Valuable for understanding SPA POD shape requirements and async WirePlumber C control flow.

