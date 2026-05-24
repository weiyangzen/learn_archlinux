# Research: sources/base-system/networkmanager/src/core/settings/nm-settings-connection.h

Source group: `group-003976-50d36701103a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/core/settings/nm-agent-manager.c`
- **Purpose**: Central coordinator for secret agents in NetworkManager settings core. Handles agent registration/unregistration over D-Bus, permission checks, and multi-agent request orchestration for `GetSecrets`, `SaveSecrets`, and `DeleteSecrets`.
- **Important symbols/config**:
  - `NMAgentManagerPrivate`: holds `agent_lst_head`, `request_lst_head`, `agent_version_id`, auth/session helpers.
  - `RequestType` + `struct _NMAgentManagerCallId` (`Request`): per-operation state machine with current/pending agent, auth-chain, callbacks, flags/hints.
  - D-Bus methods: `Register`, `RegisterWithCapabilities`, `Unregister`.
  - Signal: `NM_AGENT_MANAGER_AGENT_REGISTERED`; monotonic `agent_version_id` increments on full registration.
- **Dependencies**:
  - `nm-secret-agent` (agent object + async calls), `nm-auth-manager`/`nm-auth-chain` (polkit/permission flow), `nm-session-monitor` (active-session preference), `nm-dbus-manager`, `nm-simple-connection`, `NMConnection` secret serialization/update helpers.
- **Integration role**:
  - Supplies async API consumed by settings layer (`nm_settings_connection_get_secrets/save/delete`).
  - Enforces visibility/ACL and UID filtering before querying agents.
  - Chooses agent order (`agent_compare_func`: same PID requester first, then active-session users, then newer processes).
  - Prevents system-secret leakage by checking modify permissions and filtering what is sent to agents.
- **Risks / edge cases**:
  - Complex async lifecycle: request cancellation, immediate callback semantics, disposal-time synchronous completion.
  - Race-sensitive behavior around agent disconnects and auth-chain replacement.
  - Identifier validation is partial (`FIXME: do complete validation`).
  - Behavior depends on correct flag semantics (`ONLY_SYSTEM`, `NO_ERRORS`, `REQUEST_NEW`) and existing-secrets shape assumptions.
- **Study notes**:
  - Follow call path: `nm_settings_connection_get_secrets()` -> `nm_agent_manager_get_secrets()` -> `_con_get_try_complete_early()` / `request_next_agent()` -> `_con_get_request_done()`.
  - Track how `agent_version_id` is used by settings layer to detect newly registered agents after a request start.
  - Review permission split between `modify.own` vs `modify.system` when deciding system-secret exposure.

---

### `sources/base-system/networkmanager/src/core/settings/nm-agent-manager.h`
- **Purpose**: Public/internal interface for the agent manager singleton and its secret request APIs.
- **Important symbols**:
  - Opaque request handle: `NMAgentManagerCallId`.
  - Callback type: `NMAgentSecretsResultFunc` with agent identity, permission result (`agent_has_modify`), flags, secrets, error.
  - APIs: `nm_agent_manager_get_secrets`, `nm_agent_manager_cancel_secrets`, `save/delete`, permission/capability queries.
- **Dependencies**: `nm-dbus-object`, `nm-secret-agent`, `NMConnection`, `NMAuthSubject`, `GVariant`.
- **Integration role**: Contract between settings connection logic and secret-agent orchestration.
- **Risks**:
  - Cancellation and callback-once guarantees must be honored by all callers.
  - Callers must interpret “no agent fulfilled request” via `agent_dbus_owner == NULL`.
- **Study notes**:
  - Compare callback contract with implementation (`req_complete_release`) to verify exact completion semantics.

---

### `sources/base-system/networkmanager/src/core/settings/nm-secret-agent.c`
- **Purpose**: Represents one registered external secret agent (D-Bus peer), wraps async D-Bus calls (`GetSecrets`, `SaveSecrets`, `DeleteSecrets`, `CancelGetSecrets`) and tracks per-agent permissions/liveness.
- **Important symbols/config**:
  - `NMSecretAgentPrivate`: D-Bus connection/owner/subject/identifier/capabilities, permission list, pending request list.
  - `NMSecretAgentCallId`: per-call state (`method_name`, path, setting, cancellable, callback).
  - Signals: `NM_SECRET_AGENT_DISCONNECTED`.
  - Timeouts: 120s for get, 60s for save/delete, short timeout for cancel RPC.
- **Dependencies**:
  - GLib/GDBus async APIs, `NMAuthSubject`, connection serialization helpers, shutdown wait registration.
- **Integration role**:
  - Low-level transport used by `NMAgentManager`.
  - Converts `NMConnection` to D-Bus payloads; strips private flags before forwarding to agent.
  - Detects owner disappearance (`NameOwnerChanged` / get-name-owner) and emits disconnect.
- **Risks / edge cases**:
  - Cancel path is subtle: callback is invoked synchronously as cancelled, while best-effort `CancelGetSecrets` RPC runs asynchronously.
  - Assertions enforce strict call-id validity; misuse by caller can crash in debug/assert builds.
  - Depends on D-Bus owner stability; owner changes trigger removal upstream.
- **Study notes**:
  - Verify `_call_id_invoke_callback` invariants (unlink-before-callback, free policy) when auditing reentrancy.
  - Map how permission cache (`nm_secret_agent_add_permission`) gets refreshed from auth-manager change events.

---

### `sources/base-system/networkmanager/src/core/settings/nm-secret-agent.h`
- **Purpose**: API/ABI surface for `NMSecretAgent` objects and async call handles.
- **Important symbols**:
  - Struct exposes manager-facing fields (`agent_lst`, `auth_chain`, `fully_registered`) for tight integration.
  - Capability/identity/subject getters.
  - Async APIs + `NMSecretAgentCallback`.
  - `nm_secret_agent_cancel_call` contract.
- **Dependencies**: `NMConnection`, `NMAuthSubject`, secret flags/capabilities enums.
- **Integration role**: Boundary between agent manager orchestration and D-Bus call execution.
- **Risks**:
  - Partial struct exposure increases coupling; internal field changes impact manager logic.
- **Study notes**:
  - Cross-check exposed fields usage in `nm-agent-manager.c` (`fully_registered`, `auth_chain`, list membership assumptions).

---

### `sources/base-system/networkmanager/src/core/settings/nm-settings-connection.c`
- **Purpose**: Core settings profile object (D-Bus exported). Manages profile state, persistence updates, permission checks, secret retrieval/update flow, autoconnect metadata, timestamp/BSSID caches.
- **Important symbols/config**:
  - `NMSettingsConnectionPrivate`: `connection`, `storage`, `agent_mgr`, `agent_secrets`, `last_secret_agent_version_id`, flags/version/timestamp, seen-bssid structures, in-flight auth and secrets call lists.
  - Secrets call wrapper: `NMSettingsConnectionCallId` (`CALL_ID_TYPE_REQ` vs `CALL_ID_TYPE_IDLE`).
  - D-Bus methods: `GetSettings`, `GetSecrets`, `Update`, `Update2`, `UpdateUnsaved`, `Save`, `Delete`, `ClearSecrets`.
  - Update flags/persist-mode mapping (especially `Update2` flag validation and persist mode resolution).
- **Dependencies**:
  - `NMAgentManager` (secrets pipeline), `NMAuthManager`/polkit checks, `NMSettings`/`NMManager`, `NMSettingsStorage`, keyfile DB helpers, audit manager, session monitor.
- **Integration role**:
  - Orchestrates profile lifecycle and plugin persistence via `nm_settings_connection_update`.
  - Requests secrets from agent manager, filters returned secrets by ownership/flags/permission, merges into both stored and applied connection objects.
  - Uses `last_secret_agent_version_id` snapshot to track agent-set changes relative to request start.
- **Risks / edge cases**:
  - Secret filtering is security-sensitive: must drop unauthorized system-owned secrets and forbidden unsaved/not-required secrets in non-interactive flows.
  - Multiple async layers (auth + agent request + idle fallback) require strict callback/cancellation ordering.
  - Applied connection weak-pointer checks guard against stale activation state; mismatch paths can reject late secrets.
  - Update behavior differs by persist mode and may intentionally ignore persist failures for secrets paths.
- **Study notes**:
  - Key flow to trace: `nm_settings_connection_get_secrets()` -> `get_secrets_done_cb()` -> `validate_secret_flags()` -> `nm_settings_connection_update(...)`.
  - Review autoconnect unblock logic when new secrets arrive.
  - Compare `GetSecrets` D-Bus path (user requested + no-errors flags) with internal activation path semantics.

---

### `sources/base-system/networkmanager/src/core/settings/nm-settings-connection.h`
- **Purpose**: Public/internal declarations for settings-connection object, update reasons, persist modes, flags, and secrets APIs.
- **Important symbols/config**:
  - `NMSettingsConnectionUpdateReason` bitmask (notably secret reset/clear, partial reapply, block autoconnect, ignore persist failure).
  - `NMSettingsConnectionPersistMode` enum (`KEEP`, `TO_DISK`, `IN_MEMORY*`, `NO_PERSIST`).
  - Internal flags enum `NMSettingsConnectionIntFlags` and exported mask mapping.
  - Secret callback API + cancel API.
- **Dependencies**: `NMConnection`, `NMSettingsStorage`, `NMAuthSubject`, `NMSessionMonitor`, base DBus object.
- **Integration role**: Defines state transitions and API contracts consumed by settings core and plugins.
- **Risks**:
  - Typo in declaration parameter name `compare_flage` (header) suggests minor API hygiene issue (not functional alone).
  - Bitmask-heavy API requires consistent flag composition across callers.
- **Study notes**:
  - Keep a reference table of update reasons vs expected side effects (persist, reapply, secret cache behavior).

---

### `sources/base-system/networkmanager/src/core/settings/nm-settings-plugin.c`
- **Purpose**: Base class helpers for settings plugins (load/reload/add/update/delete connections, unmanaged/unrecognized specs, priority comparison).
- **Important symbols**:
  - `nm_settings_plugin_cmp_by_priority()` uses plugin order in provided GSList.
  - Optional virtual dispatch wrappers for all plugin operations.
  - Signals: `unmanaged-specs-changed`, `unrecognized-specs-changed`.
  - Utility to build `NMSettingsPluginConnectionLoadEntry[]` from filenames.
- **Dependencies**: `NMSettingsConnection`, `NMSettingsStorage`, plugin subclass vtable.
- **Integration role**:
  - Common abstraction layer used by concrete plugins (e.g., keyfile, ifcfg variants).
  - Enforces unsupported-operation errors when vfuncs absent.
- **Risks**:
  - Priority compare assumes both plugins exist in the passed list (asserts otherwise).
  - Behavior depends on subclass correctness for ownership/lifetime of returned specs and load callbacks.
- **Study notes**:
  - Pair with concrete plugin implementations to see how load/reload callbacks populate settings storage and emit change signals.

---

### `sources/base-system/networkmanager/src/core/settings/nm-settings-plugin.h`
- **Purpose**: Interface definition for settings plugin class and callbacks.
- **Important symbols/config**:
  - `NMSettingsPluginClass` vfuncs: spec queries, load/reload lifecycle, CRUD operations.
  - `NMSettingsPluginConnectionLoadEntry` (`filename`, `error`, `handled`).
  - Helper macro for storage logging and `nm_settings_plugin_get_plugin_name()`.
  - Forward declarations for `nm_settings_get()` and UUID->DBus path helper.
- **Dependencies**: `NMConnection`, `NMSettingsStorage`, GObject type system.
- **Integration role**: Contract that backend plugins must implement for the settings subsystem.
- **Risks**:
  - Memory ownership expectations for spec lists are documented but easy to violate in subclasses.
- **Study notes**:
  - Validate plugin subclass `plugin_name` initialization; helper asserts non-empty name.

---

### `sources/base-system/networkmanager/src/core/settings/nm-settings-storage.c`
- **Purpose**: Base storage object representing one persisted/in-memory profile instance tied to a plugin and UUID/filename metadata.
- **Important symbols/config**:
  - `nm_settings_storage_cmp()`: ordering by in-memory keyfile preference, plugin priority, optional class-specific comparator.
  - GObject construct-only properties: `plugin`, `uuid`, `filename`.
  - Internal list hooks `_storage_lst`, `_storage_by_uuid_lst`.
- **Dependencies**:
  - `NMSettingsPlugin` (priority), UUID normalization helpers, keyfile storage helpers.
- **Integration role**:
  - Used by settings layer to reconcile multiple storage backends representing same UUID.
  - Comparator is foundational for selecting effective storage among candidates.
- **Risks**:
  - Assumes same UUID for compared storages (asserted); caller misuse can violate invariants.
  - If same plugin returns mixed storage classes, comparator asserts (`cmp_fcn` ambiguity).
- **Study notes**:
  - Inspect concrete subclasses’ `cmp_fcn` for tie-break behavior and filename precedence rules.

