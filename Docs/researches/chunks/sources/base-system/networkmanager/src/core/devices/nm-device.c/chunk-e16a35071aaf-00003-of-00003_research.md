## `nm-device.c` (chunk `e16a35071aaf-00003-of-00003`) — Research Notes

**Purpose**
- This chunk contains core runtime control paths for `NMDevice`: live reapply of active connection settings, managed/unmanaged policy handling, activation/deactivation state transitions, carrier/ping gating, hardware/MAC address management, and D-Bus API/property wiring.
- It is a central orchestration layer between connection profiles, kernel link/IP state, dispatcher hooks, firewall, routing/L3 config, and user-facing D-Bus operations.

**Important symbols and configuration**
- Reapply flow:
  - `check_and_reapply_connection()`, `can_reapply_change()`, `reapply_cb()`, `impl_device_reapply()`, `nm_device_reapply()`.
  - Whitelisted mutable settings include parts of `connection`, `ip4`, `ip6`, `proxy`, `link`, selected `wired`, `bridge-port`, `sriov`.
  - Version guard via `version_id` (`NM_DEVICE_ERROR_VERSION_ID_MISMATCH`).
- Managed/unmanaged:
  - `set_managed()`, `impl_device_set_managed()`, `get_managed_match_by_mac()`.
  - Flag engine: `_set_unmanaged_flags()`, `_get_managed_by_flags()`, `nm_device_set_unmanaged_by_*`.
  - Persistent managed state integration with config (`NM_DEVICE_MANAGED_FLAGS_PERMANENT`, matching by MAC/name).
- Activation/deactivation/state machine:
  - `_set_state_full()` is the major transition handler.
  - Queued transitions: `nm_device_queue_state()`, `queued_state_set()`, `queued_state_clear()`.
  - Cancellation/cleanup chain: `_cancel_activation()`, `_cleanup_generic_pre/post()`, `nm_device_cleanup()`.
- Carrier/ping/pre-up gating:
  - Carrier wait: `carrier_detect_wait()`, `carrier_wait_timeout()`, `_carrier_wait_check_*`.
  - IP ping checks: `nm_device_start_ip_check()`, `ping_operation_start()`, `ip_check_ping_timeout_cb()`, `ip_check_pre_up()`.
  - Dispatcher delay support via `wait-activation-delay`.
- Availability and profile selection:
  - `_nm_device_check_connection_available()`, `check_connection_available()`.
  - Cache maintenance: `nm_device_recheck_available_connections()`, `cp_connection_added/updated/removed()`.
  - Selection heuristic: `nm_device_get_best_connection()` by latest timestamp.
- Hardware address lifecycle:
  - Read/update: `nm_device_update_hw_address()`, `nm_device_update_initial_hw_address()`, `nm_device_update_permanent_hw_address()`.
  - Apply/reset: `_hw_addr_set()`, `nm_device_hw_addr_set_cloned()`, `nm_device_hw_addr_reset()`.
  - Clone modes: preserve/permanent/random/stable/stable-ssid/explicit via `_hw_addr_get_cloned()`.
- D-Bus/API surface:
  - Methods: `Reapply`, `GetAppliedConnection`, `SetManaged`, `Disconnect`, `Delete`.
  - Properties include `State`, `Managed`, `AvailableConnections`, `Metered`, `Ports`, statistics, connectivity.
  - Class wiring in `nm_device_class_init()` with virtual hooks (`can_reapply_change`, `reapply_connection`, availability checks, etc.).
- Config defaults touched:
  - Carrier wait timeout from device config.
  - Connection defaults for auth retries / 802.1x auth timeout.
  - Plugin-exposed no-op defaults (`NM_CON_DEFAULT_NOP(...)` tail entries).

**Dependencies and collaborators**
- Core NM subsystems: `NMSettings`, `NMSettingsConnection`, `NMActiveConnection`, `NMManager`, `NML3Cfg`, dispatcher, audit manager, firewalld manager, pacrunner manager.
- Platform/kernel abstraction: `nm_platform_*` for link flags, carrier, addresses, SR-IOV, routes, tc.
- GLib/GObject/GDBus: async callbacks, cancellables, properties, signals, variants.

**Integration role**
- Acts as the device-level policy executor: converts high-level profile/user actions into ordered low-level operations while preserving state-machine invariants.
- Exposes and enforces contract boundaries between:
  - D-Bus requests and authorization/audit.
  - Profile semantics and runtime mutability (reapply guardrails).
  - Device lifecycle transitions and kernel/network side effects.
- Serves as base-class behavior that subclasses override through virtual methods.

**Risks and edge cases**
- High complexity in `_set_state_full()` and cleanup paths increases regression risk (ordering-sensitive side effects, reentrancy hazards).
- Reapply mutates applied connection in place (explicit FIXME about immutability), which can complicate correctness and concurrency assumptions.
- Managed flag precedence is subtle; conflicting permanent/runtime/user flags can produce hard-to-debug behavior.
- MAC change path includes retries, polling, and driver quirks; tolerant fallback for global special defaults may mask real capability issues.
- Async deactivation and queued state changes rely on careful pending-action bookkeeping; leaks/missed clears can stall transitions.
- Carrier/ping wait logic can delay activation and has timeout-driven behavior that may be environment-sensitive.

**Study notes**
- Treat `_set_state_full()` as the primary map; trace each state’s pre/post actions and deferred transitions.
- For reapply analysis, follow: diff creation → `can_reapply_change` gate → version check → applied-connection mutation → stage3/IP/rules/proxy updates.
- For managed behavior, model `unmanaged_flags` + `unmanaged_mask` transformations in `_get_managed_by_flags()` before reading callers.
- For connection availability bugs, inspect both generic checks (`_nm_device_check_connection_available`) and device-specific `klass->check_connection_available`.
- For MAC-related issues, study interactions among initial/permanent/current addresses and when `force_freeze` is used.
