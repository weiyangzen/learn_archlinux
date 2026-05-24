# Research: sources/multimedia/wireplumber/src/scripts/lib/audio-group-utils.lua

Source group: `group-026378-feb54afb93bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [audio-group-utils.lua](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/scripts/lib/audio-group-utils.lua)
- **Purpose:** Tiny in-memory map from `stream_node.id` to an `audio_group`.
- **Important symbols/config:** `module.node_groups`, `set_audio_group`, `get_audio_group`, `contains_audio_group`.
- **Dependencies:** None beyond Lua tables and iteration.
- **Integration role:** Shared state helper likely used by linking/policy scripts to remember per-node grouping.
- **Risks:** `contains_audio_group()` compares `v == group` but parameter is `audio_group`; this is a real bug (always false unless global `group` exists).
- **Study notes:** No cleanup on node removal, so map growth depends on caller lifecycle handling.

### [common-utils.lua](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/scripts/lib/common-utils.lua)
- **Purpose:** Core helper library for parsing, direction inference, object-manager access, defaults, and access-policy normalization.
- **Important symbols/config:** `parseBool`, `parseParam`, `mediaClassToDirection`, `getTargetDirection`, `getDefaultNode`, object-manager cache (`source_plugin`, `object_managers`), `get_default_metadata_object`, `get_client_access`.
- **Dependencies:** WirePlumber globals (`Plugin`, `Core`, `Constraint`) and PipeWire param parsing.
- **Integration role:** Foundational utility consumed by multiple other libs (`filter-utils`, `linking-utils`, `node-utils`).
- **Risks:** `parseBool` expects string-like values; non-string truthy objects could error on `:lower()`. Cached plugin/object-manager handles may go stale if environment is reloaded unusually.
- **Study notes:** `get_client_access` has policy-specific precedence (flatpak override, client access override unless unrestricted/default).

### [device-info-cache.lua](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/scripts/lib/device-info-cache.lua)
- **Purpose:** Cache and lifecycle management for per-device route/profile state.
- **Important symbols/config:** `dev_infos`, cleanup `SimpleEventHook` on `device-removed`, `get_device_info`, `find_route_info`.
- **Dependencies:** Event system (`SimpleEventHook`, `EventInterest`, `Constraint`) and logging.
- **Integration role:** Shared cache for device policy scripts that repeatedly inspect routes/profiles.
- **Risks:** Keys use `object.serial`; if upstream identity semantics change, cache coherence could break.
- **Study notes:** `find_route_info(..., return_new=true)` creates a struct but does not insert it; caller must store it explicitly.

### [filter-utils.lua](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/scripts/lib/filter-utils.lua)
- **Purpose:** Discovers, classifies, and orders “smart” filters; provides lookup APIs for target selection/link chaining.
- **Important symbols/config:** Metadata/property keys `filter.smart*`, `module.filters`, `rescanFilters`, `insertFilterSorted`, public queries (`is_filter_*`, `get_filter_target`, `get_filter_from_target`).
- **Dependencies:** `common-utils`, metadata/object managers, `Json.Raw`, `SimpleEventHook` (`rescan-for-linking` before `linking/rescan`).
- **Integration role:** Feeds linking policy with ordered filter graph and target resolution behavior.
- **Risks:** Ordering is heuristic insertion, not full topological sort; cycles only warn. Multiple O(n²) scans on rescan/lookup. `get_filter_from_target` assumes `si_target:get_associated_proxy("node")` is non-nil.
- **Study notes:** Target matching intentionally excludes smart-filter nodes as destinations; supports explicit target rules and targetless mode.

### [linking-utils.lua](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/scripts/lib/linking-utils.lua)
- **Purpose:** Policy helpers for link eligibility, passthrough, role-priority arbitration, defaults, and route availability.
- **Important symbols/config:** `si_flags`, `priority_media_role_link`, `getAction`, `update/clear/getPriorityMediaRoleLink`, `canLink`, `canPassthrough`, `haveAvailableRoutes`, `sendClientError`.
- **Dependencies:** `common-utils`, multiple object managers (`session-item`, `device`, `link`, `client`), core feature flags and metadata.
- **Integration role:** Central logic layer for linking hooks and role-based routing behavior.
- **Risks:** In `clearPriorityMediaRoleLink`, loop comparison uses `getprio(link)`/`getplugged(link)` instead of candidate `l` (selection bug). `pmrl` and `setPriorityMediaRoleLink` are implicitly global (missing `local`), risking namespace collisions.
- **Study notes:** `canLinkGroupCheck` recursively validates link-group compatibility with depth cap `8` to avoid infinite traversal.

### [monitor-utils.lua](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/scripts/lib/monitor-utils.lua)
- **Purpose:** Camera-node arbitration and delayed creation across `libcamera` and `v4l2`.
- **Important symbols/config:** `cam_data` queue, `register_cam_node`, timeout via `monitor.camera-discovery-timeout`, `create_cam_nodes` arbitration buckets.
- **Dependencies:** `Plugin` (`standard-event-source`), event dispatcher, `Core.timeout_add`, `Settings`, `Json.Raw`.
- **Integration role:** Prevents duplicate camera nodes when multiple backends report overlapping hardware.
- **Risks:** Several identifiers are global (`log`, `source`, helper functions) rather than local. Arbitration often uses `dev_ids[1]`, which may under-represent multi-ID devices.
- **Study notes:** Priority behavior: `v4l2+uvc` nodes are created first; overlapping `libcamera` entries are skipped; overlapping non-uvc `v4l2` can be skipped if `libcamera` already claimed IDs.

### [node-utils.lua](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/scripts/lib/node-utils.lua)
- **Purpose:** Small priority helpers for node ranking.
- **Important symbols/config:** `get_session_priority` (`priority.session` fallback to `priority.driver`), `get_route_priority` (route lookup by `card.profile.device` + `device.id`).
- **Dependencies:** `common-utils` device object manager and route param parsing.
- **Integration role:** Likely consumed by higher-level selection policy when ranking candidate targets.
- **Risks:** `devices_om` is implicitly global (missing `local`). Route priority return is not normalized/coerced.
- **Study notes:** Defensive fallback to `0` keeps behavior stable when device/route context is absent.

