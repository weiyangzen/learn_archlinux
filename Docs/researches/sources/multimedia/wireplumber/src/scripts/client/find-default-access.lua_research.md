# Research: sources/multimedia/wireplumber/src/scripts/client/find-default-access.lua

Source group: `group-026375-e8da33065c2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/wireplumber/src/scripts/client/apply-access.lua`

- **Purpose:** Finalizer for `select-access` flow; applies resolved `effective-access`, `default-permissions`, or attaches a `PermissionManager` to the client.
- **Important symbols/config:**
  - `AsyncEventHook "client/apply-access"` with `after = { "client/find-config-access", "client/find-default-access" }`.
  - Reads event data keys: `effective-access`, `default-permissions`, `permission-manager`.
  - Writes client properties/permissions via `client:update_properties`, `client:update_permissions`, `client:attach_permission_manager`.
- **Dependencies:** WirePlumber event system, `PermissionManager:activate(Features.ALL, cb)`, prior hooks populating event data.
- **Integration role:** Terminal step in access-selection pipeline; converts decision data into runtime ACL state.
- **Risks:**
  - Async activation path can fail and abort transition (`return_error`).
  - Precedence is implicit: `default-permissions` wins over `permission-manager`.
- **Study notes:** This is the enforcement point; upstream hooks only classify/select.

---

## `sources/multimedia/wireplumber/src/scripts/client/find-config-access.lua`

- **Purpose:** Applies config-driven access policy from `access.rules` and `access.permission-managers`.
- **Important symbols/config:**
  - `Conf.get_section_as_json("access.rules")`, `Conf.get_section_as_json("access.permission-managers")`.
  - Builds named PMs in `permission_managers[...]` with optional `default_permissions`, `core_permissions`, `rules`.
  - Rule evaluation via `JsonUtils.match_rules_update_properties`.
  - Back-compat shim: sets temporary `client_properties["access"] = cutils.get_client_access(...)`.
- **Dependencies:** `common-utils`, `Conf`, `Json/JsonUtils`, `PermissionManager`.
- **Integration role:** Earliest policy source; can set event data before default/sandbox-specific hooks.
- **Risks:**
  - If both `default_permissions` and `permission_manager_name` are set, PM name is ignored (warning only).
  - Misnamed PM references degrade to warning and fallback behavior.
- **Study notes:** This file defines the configurable policy layer; other files are mostly fixed heuristics/fallbacks.

---

## `sources/multimedia/wireplumber/src/scripts/client/find-default-access.lua`

- **Purpose:** Fallback classifier when no stronger source chose access/PM.
- **Important symbols/config:**
  - `default_pm` => `Perm.ALL`; `default_restricted_pm` => `Perm.RX`.
  - Hook order: after config, before apply.
  - Uses `cutils.get_client_access(client.properties)` when `effective_access` is unset.
- **Dependencies:** `common-utils`, `PermissionManager`, event data from previous hooks.
- **Integration role:** Baseline/default selection so all clients end with some PM if none selected earlier.
- **Risks:**
  - **Likely logic bug:** `access` is declared `local` inside `if effective_access == nil` but later used in PM selection block (`if access == "restricted"`). If `effective_access` already set, `access` is undefined there; even when set in block, scope may not reach second block in Lua.
- **Study notes:** Verify variable scope and restricted-path correctness; this affects fallback security posture.

---

## `sources/multimedia/wireplumber/src/scripts/client/find-flatpak-access.lua`

- **Purpose:** Special handling for Flatpak clients and Flatpak “Manager” category clients.
- **Important symbols/config:**
  - PMs: `flatpack_manager_pm` (`Perm.ALL`) and `flatpack_pm` (`Perm.RX`).
  - Detects via `access = cutils.get_client_access(...)` and `media.category`.
  - Sets `effective-access` to `flatpak-manager` or `flatpak`.
- **Dependencies:** `common-utils`, hook ordering before default access.
- **Integration role:** Sandbox-specific policy layer that should override generic default path when applicable.
- **Risks:**
  - Naming typo inconsistency (`flatpack` vs `flatpak`) may confuse maintainers/log search.
  - Depends on accurate `media.category` and access property population upstream.
- **Study notes:** Functional intent is clear: manager gets broader rights, regular flatpak gets restricted defaults.

---

## `sources/multimedia/wireplumber/src/scripts/client/find-portal-access.lua`

- **Purpose:** Portal-specific permission manager with dynamic camera authorization via permission store plugin.
- **Important symbols/config:**
  - `pps_plugin = Plugin.find("portal-permissionstore")`.
  - Global capability flag: `Core.update_properties["pipewire.access.portal.gate-supported"]="true"`.
  - `portal_pm` default `Perm.ALL`, plus `add_interest_match` for camera `node` objects (`media.role=Camera`, `media.class=Video/Source`).
  - Caches camera permissions (`cached_camera_permissions`) and updates on plugin `changed` signal.
  - Handles portal client gating via `client-properties-changed` and ungates by `c:update_permissions{[0]="rwx"}` when `pipewire.access.portal.gated=true`.
- **Dependencies:** Portal permission-store plugin API (`lookup`, `changed`), PipeWire portal properties on clients.
- **Integration role:** Security-sensitive sandbox path; mediates camera visibility based on portal grants and reacts to runtime permission changes.
- **Risks:**
  - Fallback behavior is permissive (`Perm.ALL`) when plugin or required portal properties are missing.
  - Cache staleness mitigated by `changed` signal, but initial lookup timing still matters.
  - Condition `if table == "devices" or id == "camera"` may over-trigger updates.
- **Study notes:** This is the most complex/critical PM; gating and live updates are key to correctness.

---

## `sources/multimedia/wireplumber/src/scripts/client/find-snap-access.lua`

- **Purpose:** Snap-specific permission manager enforcing snap-id isolation and per-capability audio permissions.
- **Important symbols/config:**
  - `snap_pm` default `Perm.ALL`.
  - Interest rules:
    - Non-snap clients denied (`Perm.NONE`) in snap PM context.
    - Snap clients can access only same `pipewire.snap.id` clients.
    - Playback access gated by `pipewire.snap.audio.playback`.
    - Record access gated by `pipewire.snap.audio.record`.
  - Selector hook attaches PM when client has `pipewire.snap.id`.
- **Dependencies:** Snap-specific client properties, `PermissionManager` interest matching.
- **Integration role:** Sandbox policy module inserted before default fallback.
- **Risks:**
  - Implicit trust in boolean properties on client object.
  - `client_snap_id`/`object_snap_id` are assigned without `local` in callback (possible global leakage in Lua).
- **Study notes:** Good example of object-type-specific rule matching (`client` vs `node`) within one PM.

---

## `sources/multimedia/wireplumber/src/scripts/client/select-access.lua`

- **Purpose:** Entry trigger: on `client-added`, enqueue `select-access` event for that client.
- **Important symbols/config:**
  - `SimpleEventHook "client/select-access-trigger"` on `event.type = client-added`.
  - `source:call("push-event", "select-access", client, nil)`.
- **Dependencies:** Event source implementing `push-event`; downstream `select-access` hooks.
- **Integration role:** Starts the whole access-resolution pipeline.
- **Risks:**
  - If `select-access` hook chain is incomplete/misordered, clients may remain with unintended defaults.
- **Study notes:** Thin dispatcher by design; all policy logic lives in other files.

