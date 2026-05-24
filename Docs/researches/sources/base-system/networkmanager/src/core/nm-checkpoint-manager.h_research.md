# Research: sources/base-system/networkmanager/src/core/nm-checkpoint-manager.h

Source group: `group-003935-96d39b155206`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/core/nm-active-connection.h`
- **Purpose:** Public/internal interface for `NMActiveConnection`, the core runtime object representing an activation instance and its D-Bus-visible state.
- **Important symbols/config:** D-Bus property keys (`NM_ACTIVE_CONNECTION_*`), internal property keys (`*_INT_*`), signals (`state-changed`, internal device/controller signals), version tracking (`nm_active_connection_version_id_get/bump`), state/state-flags APIs, controller/parent relationships, auth entrypoint (`nm_active_connection_authorize`).
- **Dependencies:** `NMDBusObject` base class, `NMConnection`/`NMSettingsConnection`, `NMDevice`, `NMAuthSubject`, `CList`.
- **Integration role:** Central contract used by manager/devices/checkpoint logic to read/write activation state and metadata consistently, and to expose it on D-Bus.
- **Risks:** Mixed public/internal properties can be misused; state flag mutations need strict mask discipline; controller/parent linkage can create ordering hazards; version ID correctness is critical for rollback/reapply detection.
- **Study notes:** Track where `version_id_bump()` is called and where `state_flags` transitions happen; these are key invariants across activation, reapply, and checkpoint rollback.

## `sources/base-system/networkmanager/src/core/nm-audit-manager.c`
- **Purpose:** Implements audit event emission to two backends: NetworkManager logs and optional `auditd` (`libaudit`).
- **Important symbols/config:** `AuditBackend`, `AuditField`, `build_message()`, `_audit_log_helper()`, typed operation loggers (`_log_connection_op`, `_log_generic_op`, `_log_device_op`), runtime gate `nm_audit_manager_audit_enabled()`, config key `logging.audit`.
- **Dependencies:** `NMConfig` (live reload), `NMAuthSubject` + D-Bus invocation-to-subject conversion, `NMSettingsConnection`, `NMDevice`, optional `libaudit`.
- **Integration role:** Uniform audit formatting/enrichment (op/pid/uid/result/reason) for control, connection, and device operations across daemon code.
- **Risks:** Backend-specific encoding differences (`audit_encode_nv_string` vs quoted log output); `reason` only goes to log backend; repeated auditd open/close depends on config-change timing.
- **Study notes:** Compare emitted fields between BACKEND_LOG and BACKEND_AUDITD when debugging audit discrepancies.

## `sources/base-system/networkmanager/src/core/nm-audit-manager.h`
- **Purpose:** Public/internal API surface and macros for audit operations.
- **Important symbols/config:** Operation string constants (`NM_AUDIT_OP_*`), singleton access (`nm_audit_manager_get`), enabled check, macro wrappers (`nm_audit_log_*`) that capture file/line/function.
- **Dependencies:** `NMSettingsConnection`, `NMDevice`, `nm-types`.
- **Integration role:** Call-site-friendly macros standardize audit emission without duplicating boilerplate or source-location metadata.
- **Risks:** Macro arguments with side effects can be risky if not simple expressions; callers rely on `audit_enabled` gate for cheap no-op behavior.
- **Study notes:** Search for `nm_audit_log_*` usage to map security-sensitive operations.

## `sources/base-system/networkmanager/src/core/nm-auth-manager.c`
- **Purpose:** Asynchronous authorization manager around polkit `CheckAuthorization`, with fallback modes (`root-only`, `allow-all`, `use-polkit`).
- **Important symbols/config:** `NMAuthManagerCallId` lifecycle, cancellation ID protocol (`cancellation-id-*` + `CancelCheckAuthorization`), `nm_auth_manager_check_authorization()`, shutdown path `nm_auth_manager_force_shutdown()`, polkit owner/signal tracking (`Changed`, name-owner).
- **Dependencies:** D-Bus (`GDBusConnection`), polkit authority service, `NMAuthSubject`, `nm-dbus-manager` helpers, core logging.
- **Integration role:** Global auth decision service for permission checks, including changed-signal propagation when polkit restarts/changes state.
- **Risks:** Cancellation/shutdown ordering is subtle; callback contract (“exactly once, never sync”) must hold; force-shutdown comments indicate known coordination complexity.
- **Study notes:** Focus on state transitions when `dbus_cancellable` is cleared and when cancel fallback call is issued.

## `sources/base-system/networkmanager/src/core/nm-auth-manager.h`
- **Purpose:** API definitions for auth manager and auth result interpretation helpers.
- **Important symbols/config:** `NMAuthCallResult`, `nm_auth_call_result_eval()`, singleton setup/get, async check/cancel API, `"changed"` signal constant.
- **Dependencies:** `NMAuthSubject`, config enum types (`NMAuthPolkitMode` via included headers).
- **Integration role:** Stable contract for components needing authorization checks and normalized result mapping.
- **Risks:** `UNKNOWN` result conflates transport errors with transient auth uncertainty; consumers must handle this explicitly.
- **Study notes:** Audit caller behavior for `UNKNOWN` handling and retry policy.

## `sources/base-system/networkmanager/src/core/nm-auth-utils.c`
- **Purpose:** Higher-level auth orchestration (`NMAuthChain`) for batching multiple permission checks plus ACL helpers based on connection permissions.
- **Important symbols/config:** `NMAuthChain`, `AuthCall`, data attachment APIs (`set_data_unsafe`, `steal_data`), async completion path (`done_func`), cancellable idle cancel flow, ACL functions (`nm_auth_is_subject_in_acl*`).
- **Dependencies:** `NMAuthManager`, `NMAuthSubject`, D-Bus invocation context helpers, connection settings permissions.
- **Integration role:** Simplifies multi-permission D-Bus method authorization and centralizes ACL checks by UID/internal subject.
- **Risks:** “unsafe” APIs require caller-managed string lifetime; duplicate permission requests are assertions; cancellation behavior intentionally returns unknown and can surprise callers.
- **Study notes:** Verify each chain consumer only reads results inside `done_func` and stores stable permission tag strings.

## `sources/base-system/networkmanager/src/core/nm-auth-utils.h`
- **Purpose:** Declarations/macros for `NMAuthChain` and ACL utilities.
- **Important symbols/config:** constructor variants (`new_context`, `new_subject`), cancellable/data/result APIs, convenience macros (`nm_auth_chain_set_data`, `nm_auth_chain_add_call`), parent-list cast helpers.
- **Dependencies:** `nm-auth-manager.h`, `NMConnection`, `GDBusMethodInvocation`.
- **Integration role:** Defines the expected usage pattern for auth chains from manager/device/control code.
- **Risks:** Macro-wrapped unsafe APIs still depend on caller honoring lifetime and one-time-add constraints.
- **Study notes:** Parent-list helper indicates chains are embeddable in external `CList` ownership structures; useful for batch operation tracking.

## `sources/base-system/networkmanager/src/core/nm-bond-manager.c`
- **Purpose:** Manages MLAG-related nftables programming for specific bond mode (`balance-xor` + `vlan+srcmac`) and sends ARP/RARP announcements.
- **Important symbols/config:** `RegistrationState` state machine (`NONE/UPPING/UP/DOWNING`), `_reconfigure_check()` discovery of active members, `_nft_call()` async nft update/deconfigure, `previous_members` cleanup tracking, `nm_bond_manager_send_arp()`.
- **Dependencies:** `NMPlatform` link events/cache, firewall nft helper APIs, Linux raw socket APIs, bond link metadata.
- **Integration role:** Keeps dataplane steering rules synced with changing bond membership and link events; exposes health/state callback.
- **Risks:** Complex async state transitions with cancellation/restart; repeated nft failures can retain stale tracking state; raw-socket ARP path is privilege- and environment-sensitive.
- **Study notes:** When debugging, correlate `reg_state`, `nft_in_progress`, and `reconfigure_check` flags; invariant checker `_nm_assert_self_()` is key.

## `sources/base-system/networkmanager/src/core/nm-bond-manager.h`
- **Purpose:** Public interface for bond manager lifecycle, reapply trigger, ARP utility, and state accessors.
- **Important symbols/config:** constructor with `platform/ifindex/connection_uuid/callback`, event enum (`NM_BOND_MANAGER_EVENT_TYPE_STATE`), `NMOptionBool` state getter.
- **Dependencies:** forward-declared `NMPlatform`, networking types (`in_addr_t`).
- **Integration role:** Thin contract consumed by higher-level device/bond handling code.
- **Risks:** Callers must respect async destruction semantics (destroy may defer final cleanup while downing).
- **Study notes:** Treat `get_state()` as tri-state health (`DEFAULT` while pending).

## `sources/base-system/networkmanager/src/core/nm-checkpoint-manager.c`
- **Purpose:** Owns checkpoint objects, exposes create/destroy/rollback/timeout-adjust operations, and keeps manager property notifications in sync.
- **Important symbols/config:** checkpoint list (`checkpoints_lst_head`), overlap policy checks (`ALLOW_OVERLAPPING`, `DESTROY_ALL`), rollback behavior that removes younger overlapping checkpoints first.
- **Dependencies:** `NMManager`, `NMCheckpoint`, device lookup/iteration, D-Bus object manager lookup/export state.
- **Integration role:** Operational control layer behind checkpoint D-Bus API on manager side.
- **Risks:** Lifetime assumption: manager must outlive checkpoint manager (no weak ref); overlap handling can invalidate newer checkpoints by design.
- **Study notes:** Review flag combinations in create path; `DISCONNECT_NEW_DEVICES` is rejected with explicit device list.

## `sources/base-system/networkmanager/src/core/nm-checkpoint-manager.h`
- **Purpose:** API declaration for checkpoint manager operations.
- **Important symbols/config:** create/lookup/destroy/rollback/adjust-timeout/get-paths.
- **Dependencies:** `nm-checkpoint.h`, D-Bus interface types.
- **Integration role:** Interface boundary between `NMManager` logic and checkpoint implementation.
- **Risks:** Path-based APIs expect valid object paths; callers must propagate `GError` correctly.
- **Study notes:** `get_checkpoint_paths()` returns allocated `strv`-style data; caller ownership conventions matter in callers.

## `sources/base-system/networkmanager/src/core/nm-checkpoint.c`
- **Purpose:** Implements checkpoint snapshot and rollback of device state, active/applied/settings connection state, and optional global DNS tracking.
- **Important symbols/config:** `DeviceCheckpoint` snapshot payload; rollback pipeline (`nm_checkpoint_rollback`, `restore_and_activate_connection`, `find_settings_connection`); timeout callback/adjustment; flags for deleting new connections, disconnecting new devices, tracking internal DNS.
- **Dependencies:** `NMActiveConnection` version IDs, `NMActRequest`, `NMSettings`/`NMSettingsConnection`/storage shadow files, `NMManager`, `NMConfig`, device state APIs, D-Bus object export lifecycle.
- **Integration role:** Core safety mechanism for transactional-ish network changes and rollback semantics exposed via checkpoints.
- **Risks:** Rollback is best-effort and can be partial; shadowed file parsing/update can fail; software-device recreation and activation ordering is fragile; permanent managed-state restoration may fail but continues.
- **Study notes:** Version-id comparison (`nm_active_connection_version_id_get`) is central to deciding reactivation; read rollback result map (`a{su}`) handling in callers for per-device failure visibility.

## `sources/base-system/networkmanager/src/core/nm-checkpoint.h`
- **Purpose:** Type/API declarations for checkpoint object and rollback-related helpers.
- **Important symbols/config:** D-Bus properties (`devices`, `created`, `rollback-timeout`), timeout callback registration, includes-devices helpers.
- **Dependencies:** `NMDBusObject`, `NMManager`, `NMDevice`, checkpoint create flags.
- **Integration role:** Public contract used by checkpoint manager and other core components.
- **Risks:** External users must not bypass manager-level lifecycle assumptions (export/unexport/list membership handled elsewhere).
- **Study notes:** `includes_devices*_` helpers are used for overlap logic; useful entry points when tracing checkpoint conflict behavior.

