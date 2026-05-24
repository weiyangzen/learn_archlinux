# Research: sources/multimedia/wireplumber/src/scripts/device/autoswitch-bluetooth-profile.lua

Source group: `group-026377-604b105d22db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/wireplumber/src/scripts/device/README.rst`
- **Purpose:** Defines the device profile/route orchestration model: hooks, execution order, and event contracts.
- **Important symbols/configuration:** `select-profile` and `select-routes` events; event props `profile.changed`, `profile.name`, `profile.active-device-ids`; exchanged data `selected-profile`, `selected-routes`.
- **Dependencies:** Conceptual dependency map across `select-*`, `find-*`, `state-*`, `apply-*` scripts.
- **Integration role:** Acts as the contract/spec for hook ordering and data passing between scripts.
- **Risks:** Doc/runtime drift risk (event data types in docs vs Lua objects used in scripts).
- **Study notes:** Use this file as the canonical pipeline map before debugging behavior in individual hooks.

### `sources/multimedia/wireplumber/src/scripts/device/apply-profile.lua`
- **Purpose:** Final `select-profile` stage; applies `selected-profile` to `WpDevice`.
- **Important symbols/configuration:** `AsyncEventHook "device/apply-profile"`; depends on prior find hooks; `event:get_data("selected-profile")`; `device:set_param("Profile", Pod.Object{...})`; `Core.sync`.
- **Dependencies:** `common-utils` (`parseParam`), WirePlumber event system, SPA Pod APIs.
- **Integration role:** Commit point for profile selection decisions.
- **Risks:** No cancellation during async sync; if event data format changes, this is sensitive.
- **Study notes:** Good breakpoint for “why profile actually changed/didn’t change” checks.

### `sources/multimedia/wireplumber/src/scripts/device/apply-routes.lua`
- **Purpose:** Final `select-routes` stage; materializes chosen routes with route props.
- **Important symbols/configuration:** `AsyncEventHook "device/apply-routes"`; `selected-routes` JSON parsing; defaults from `device.routes.default-{source,sink}-volume`; `save=false`.
- **Dependencies:** `device-info-cache`, `Settings`, `Json`, `Pod`.
- **Integration role:** Converts abstract route decisions into actual `Route` param updates.
- **Risks:** Missing route metadata silently skips route (`goto skip_route`); no cancellation while waiting on `Core.sync`.
- **Study notes:** Verify prop array typing (`Spa:Float`, `Spa:Enum:*`) when debugging malformed route props.

### `sources/multimedia/wireplumber/src/scripts/device/automute-alsa-routes.lua`
- **Purpose:** Auto-mutes eligible ALSA output routes when active playback path disappears.
- **Important symbols/configuration:** Settings keys `device.routes.mute-on-alsa-playback-removed` and `device.routes.mute-on-bluetooth-playback-removed`; hooks for node state changes, node removal, and `EnumRoute` changes; custom event `mute-alsa-devices`.
- **Dependencies:** `common-utils`, `notifications-api` plugin (optional), event/object manager APIs.
- **Integration role:** Safety/UX behavior layered on top of route lifecycle events.
- **Risks:** Global mutable `nodes_info`; broad route muting logic may affect multiple ALSA devices; event storms possible on frequent node/route churn.
- **Study notes:** Trace `card.profile.device` and `bound-id` matching carefully; this is key to avoiding wrong-device mutes.

### `sources/multimedia/wireplumber/src/scripts/device/autoswitch-bluetooth-profile.lua`
- **Purpose:** Auto-switches Bluetooth device profiles between headset (HFP/HSP-like) and non-headset (A2DP-like) based on live capture-link topology.
- **Important symbols/configuration:** Settings `bluetooth.autoswitch-to-headset-profile`, `bluetooth.use-persistent-storage`, `bluetooth.profile-preference`; timers `PROFILE_SWITCH_TIMEOUT_MSEC`/`PROFILE_RESTORE_TIMEOUT_MSEC`; events `autoswitch-bluez-headset-profile`, `autoswitch-bluez-a2dp-profile`.
- **Dependencies:** `common-utils`, graph traversal via node/link object managers, optional persistent `State("bluetooth-autoswitch")`.
- **Integration role:** Dynamic policy engine reacting to links, node states, and loopback graph structure.
- **Risks:** Complex recursive graph walk (`getLinkedBluetoothLoopbackSourceNodeForStream`) can be expensive or fragile on unusual link-group graphs; races mitigated by timeout cancellation but still possible under rapid churn.
- **Study notes:** Validate profile method usage (`set_params` vs other scripts’ `set_param`) and timing behavior under rapid connect/disconnect.

### `sources/multimedia/wireplumber/src/scripts/device/find-best-profile.lua`
- **Purpose:** Fallback profile selector based on availability/priority.
- **Important symbols/configuration:** Honors `device.profile` override first; excludes `"pro-audio"`; fallback order: best available > best unknown > `"off"`.
- **Dependencies:** `common-utils`, `EnumProfile` parsing.
- **Integration role:** Final selector before apply when no stored/preferred/call profile picked.
- **Risks:** `profile` variable is not declared `local` inside loop (global leakage possibility in Lua); policy hardcodes `"pro-audio"` exclusion.
- **Study notes:** Confirm whether environment intentionally relies on implicit globals or this should be localized.

### `sources/multimedia/wireplumber/src/scripts/device/find-best-routes.lua`
- **Purpose:** Chooses best route per active device-id by availability/priority.
- **Important symbols/configuration:** Requires `profile.active-device-ids`; uses `dev_info.route_infos`; special-case: if output availability changed, immediately prefer that route and mark `save=true`.
- **Dependencies:** `common-utils`, `device-info-cache`, JSON parsing.
- **Integration role:** Primary automatic route chooser when stored choice is absent/inapplicable.
- **Risks:** Selection behavior depends on route iteration order when availability changed and `break` path is taken.
- **Study notes:** Test scenarios where multiple eligible routes flip availability simultaneously.

### `sources/multimedia/wireplumber/src/scripts/device/find-preferred-profile.lua`
- **Purpose:** Applies user-configured profile priority lists before generic best-profile logic.
- **Important symbols/configuration:** Config section `device.profile.priority.rules`; Bluetooth fallback via `bluetooth.profile-preference` (`latency` or `quality`).
- **Dependencies:** `JsonUtils.match_rules_update_properties`, `Conf`, `Settings`, `common-utils`.
- **Integration role:** Policy injection point for explicit preference ordering.
- **Risks:** Match by name only; no explicit availability check in this script, so downstream behavior relies on device/profile acceptance.
- **Study notes:** Review config-rule schema and ensure returned `priorities` JSON format matches expected array of profile names.

### `sources/multimedia/wireplumber/src/scripts/device/find-voice-call-profile.lua`
- **Purpose:** During active modem voice calls, prioritizes “Voice Call*” ALSA profiles.
- **Important symbols/configuration:** `Plugin.find("modem-manager")` signals `voice-call-start`/`voice-call-stop`; `started` gate; profile name pattern `^Voice Call`.
- **Dependencies:** modem-manager plugin availability, ALSA device object manager, `common-utils`.
- **Integration role:** Highest-precedence selector in profile pipeline (`before find-stored-profile`).
- **Risks:** If modem-manager plugin is unavailable/unexpected, this path may fail silently or not activate.
- **Study notes:** Validate call-state transitions trigger `select-profile` re-evaluation for all ALSA devices as expected.

### `sources/multimedia/wireplumber/src/scripts/device/select-profile.lua`
- **Purpose:** Emits `select-profile` on device arrival or profile enumeration changes.
- **Important symbols/configuration:** Hook `device/select-profile`; listens for `device-added`, `device-params-changed` with `EnumProfile`; subscription to `bluetooth.profile-preference` triggers full-device reevaluation.
- **Dependencies:** `common-utils`, standard event source plugin.
- **Integration role:** Entry-point trigger for the profile selection pipeline.
- **Risks:** Global reevaluation on preference changes can be noisy in large device sets.
- **Study notes:** This is the right place to trace “why profile selection re-ran.”

### `sources/multimedia/wireplumber/src/scripts/device/select-routes.lua`
- **Purpose:** Maintains route cache from `EnumRoute` and triggers `select-routes` when profile/availability changes matter.
- **Important symbols/configuration:** Hook `device/select-route` (`after device/select-profile`); compares `prev_available`; sets event props including JSON `profile.active-device-ids`; helper `findActiveDeviceIDs(profile.classes)`.
- **Dependencies:** `common-utils`, `device-info-cache`, JSON/Pod structure assumptions.
- **Integration role:** Entry-point trigger for route selection pipeline and cache refresh.
- **Risks:** Relies on complex `profile.classes` Pod layout; malformed/unexpected classes can yield incomplete active device IDs.
- **Study notes:** `findActiveDeviceIDs` is a key parser for profile-to-subdevice mapping; verify against real profile pod dumps.

### `sources/multimedia/wireplumber/src/scripts/device/state-profile.lua`
- **Purpose:** Persists user-selected profiles and restores them during profile selection.
- **Important symbols/configuration:** `StateMetadata("default-profile")`; setting `device.restore-profile`; opt-out `session.dont-restore-off-profile`; hooks for find/store/metadata-change reevaluate.
- **Dependencies:** `common-utils`, metadata/state APIs, global device object manager for reevaluation.
- **Integration role:** Adds persistence layer into `select-profile` pipeline.
- **Risks:** `toggleState` disable branch checks `state` instead of `state_meta` (`elseif not enable and state then`), likely preventing proper teardown.
- **Study notes:** Confirm teardown bug impact (duplicate hooks/leaks) when toggling `device.restore-profile` at runtime.

### `sources/multimedia/wireplumber/src/scripts/device/state-routes.lua`
- **Purpose:** Persists selected routes and route props, restores them per profile, and reapplies props.
- **Important symbols/configuration:** `State("default-routes")`; setting `device.restore-routes`; hooks `find-stored-routes`, `apply-route-props`, async `store-or-restore-routes`; keys built from `device:direction:route-name` and `device:profile:profile-name`.
- **Dependencies:** `common-utils`, `device-info-cache`, state storage, async enum of `EnumRoute`.
- **Integration role:** Persistence and reconciliation layer for route decisions/properties.
- **Risks:** High complexity and mutable shared cache/state; frequent `Route` changes can cause heavy async processing and event feedback loops if not controlled.
- **Study notes:** Focus on the `store-or-restore-routes` flow when debugging route “flapping” or unexpected property resets.

