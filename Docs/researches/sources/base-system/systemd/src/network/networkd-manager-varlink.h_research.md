# Research: sources/base-system/systemd/src/network/networkd-manager-varlink.h

Source group: `group-008740-b97ad4b713fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/network/networkd-link.c`
- **Purpose:** Core per-interface orchestration in `systemd-networkd`: link discovery, state transitions, (re)configuration, runtime updates from rtnetlink/udev, dynamic protocol engine lifecycle (DHCP/RA/LLDP/etc.), and cleanup/drop paths.
- **Important symbols/config:**
  - State machine and transitions: `link_set_state()`, `link_check_ready()`, `link_enter_failed()`, `link_reconfigure_impl()`.
  - Readiness/online policy: `link_required_operstate_for_online()`, `link_required_family_for_online()`, `link_update_operstate()`.
  - Dynamic engine control: `link_acquire_dynamic_conf()`, `link_stop_engines()`, `link_free_engines()`.
  - Carrier/admin events: `link_carrier_gained()`, `link_carrier_lost()`, `link_admin_state_up/down()`.
  - Netlink update pipeline: `link_update_*()` helpers + `manager_rtnl_process_link()`.
  - Config-sensitive behavior: `KeepConfiguration=`, `ConfigureWithoutCarrier=`, `BindCarrier=`, `IgnoreCarrierLoss=`, `RequiredForOnline=`, DHCP/RA/PD toggles.
- **Dependencies:** Heavy use of `sd-netlink`, `sd-device`, `sd-event`, DHCPv4/v6, NDisc, RADV, LLDP, address/route/nexthop/rule modules, and manager request queue/state-file machinery.
- **Integration role:** Bridge between kernel link events and higher-level network profile application; it is the execution hub that applies `.network` intent to kernel objects and keeps bus/varlink-visible state current.
- **Risks:** High complexity and async interleavings (udev vs rtnl vs queued requests), many conditional fast paths (CAN, bond/bridge, Wi‑Fi SSID changes, PD uplink self-case), and partial-reconfigure semantics that can regress if flags/configured-bits drift.
- **Study notes:** Trace these critical flows first: `RTM_NEWLINK -> link_update() -> link_reconfigure_impl() -> link_configure()`, and `carrier gained/lost` handling; then map every `*_configured` bit to where it is set/reset.

### `sources/base-system/systemd/src/network/networkd-link.h`
- **Purpose:** Declares `Link` data model, link states/reconfigure flags, and public per-link APIs used across networkd.
- **Important symbols/config:**
  - `LinkState`, `LinkReconfigurationFlag`.
  - `struct Link` fields for identity, flags, protocol engines, per-feature completion bits, DNS/NTP runtime settings, carrier bindings, and tracking queues.
  - API surface for lookup, readiness, reconfiguration, netlink handlers, state/operstate updates.
- **Dependencies:** Forward declarations from manager/network/netdev subsystems and shared enums/types from network/resolve/ratelimit helpers.
- **Integration role:** Contract boundary for all link-oriented modules (`dhcp*`, `ndisc`, `radv`, `lldp`, bus/varlink, manager core).
- **Risks:** Large mutable struct increases coupling; correctness depends on disciplined updates of many booleans/counters.
- **Study notes:** Use this header as a field map while reading `networkd-link.c`; focus on which functions own each field.

### `sources/base-system/systemd/src/network/networkd-lldp-rx.c`
- **Purpose:** LLDP receive-side configuration and event handling per link.
- **Important symbols/config:**
  - `LLDPMode` parsing/string table (`no`, `yes`, `routers-only`).
  - `link_lldp_rx_enabled()` gating by interface type/state/profile.
  - `link_lldp_rx_configure()` creation + event attachment + capability filters.
  - `lldp_rx_handler()` restarts LLDP TX “fast” mode on newly discovered neighbor.
- **Dependencies:** `sd-lldp-rx`, link/network manager state, string/config parser utilities.
- **Integration role:** Supplies neighbor discovery data and feeds LLDP TX behavior feedback loop.
- **Risks:** Strict Ethernet-only and non-bridge/bond-master gating may surprise users; `-EBUSY` on double-configure must be handled by callers.
- **Study notes:** Cross-check with varlink LLDP neighbor export path in `networkd-manager-varlink.c`.

### `sources/base-system/systemd/src/network/networkd-lldp-rx.h`
- **Purpose:** Public LLDP RX enum/API declarations.
- **Important symbols/config:** `LLDPMode`, `link_lldp_rx_configure()`, parser prototype, string lookup macro.
- **Dependencies:** Forward link types/config parser infra.
- **Integration role:** Shared LLDP RX interface for parser and link configuration code.
- **Risks:** Enum values are config ABI for `.network` parsing; changes require careful compatibility review.
- **Study notes:** Keep aligned with `lldp_mode_table` in `.c`.

### `sources/base-system/systemd/src/network/networkd-lldp-tx.c`
- **Purpose:** LLDP transmit-side setup, capability advertisement updates, and multicast mode parsing.
- **Important symbols/config:**
  - `link_lldp_tx_enabled()` gating conditions.
  - `link_lldp_tx_configure()` sets ifindex/MAC/multicast mode/capabilities/description/MUD URL/VLAN TLV.
  - `link_lldp_tx_update_capabilities()` recalculates router vs station capability from IP forwarding and restarts TX if running.
  - `config_parse_lldp_multicast_mode()` accepts bool aliases and named modes.
- **Dependencies:** `sd-lldp-tx`, link/sysctl forwarding state, VLAN helpers, parse/string utils.
- **Integration role:** Advertises local interface/system identity and forwarding role on L2.
- **Risks:** Capability restarts can cause transient churn; mode parsing treats boolean `true` as nearest-bridge, which is subtle legacy behavior.
- **Study notes:** Verify forwarding-related updates call `link_lldp_tx_update_capabilities()` in surrounding code paths.

### `sources/base-system/systemd/src/network/networkd-lldp-tx.h`
- **Purpose:** LLDP TX function and parser declarations.
- **Important symbols/config:** `link_lldp_tx_configure()`, `link_lldp_tx_update_capabilities()`, `config_parse_lldp_multicast_mode`.
- **Dependencies:** Forward link type.
- **Integration role:** Narrow API consumed by link configuration and config parser tables.
- **Risks:** None notable beyond interface stability.
- **Study notes:** Keep in sync with parser behavior in `.c`.

### `sources/base-system/systemd/src/network/networkd-manager-bus.c`
- **Purpose:** D-Bus API implementation for `org.freedesktop.network1.Manager`.
- **Important symbols/config:**
  - Link query methods: `ListLinks`, `GetLinkByName`, `GetLinkByIndex`.
  - Per-link control delegation via `call_link_method()` to link bus handlers (DNS/NTP/reconfigure/renew/etc.).
  - Global methods: `Reload`, `Describe`, `DescribeLink`.
  - Properties: manager operational/address/carrier/online state and namespace identifiers.
  - Polkit gating for reload.
- **Dependencies:** `sd-bus`, bus/polkit helpers, link/network/dhcp bus modules, JSON builder.
- **Integration role:** Primary privileged/desktop-facing control plane for networkd.
- **Risks:** Async reload reply semantics depend on `manager->reloading` coordination; method signatures are API contracts.
- **Study notes:** Compare with varlink equivalents for parity and behavior differences.

### `sources/base-system/systemd/src/network/networkd-manager-bus.h`
- **Purpose:** Exposes manager bus object and property-change emitter.
- **Important symbols/config:** `manager_object`, `manager_send_changed_strv()`.
- **Dependencies:** Forward manager types.
- **Integration role:** Small header used where manager state changes must emit D-Bus property updates.
- **Risks:** Low.
- **Study notes:** Track all callers of `manager_send_changed_strv()` for state propagation behavior.

### `sources/base-system/systemd/src/network/networkd-manager-varlink.c`
- **Purpose:** Varlink API server for networkd manager and link operations.
- **Important symbols/config:**
  - Methods: `Describe`, `GetStates`, `GetNamespaceId`, `GetLLDPNeighbors`, `SetPersistentStorage`, `Reload`.
  - Link-level varlink methods are bound from `networkd-link-varlink`.
  - `vl_method_set_persistent_storage()` validates passed directory FD and enforces polkit.
- **Dependencies:** `sd-varlink`, JSON utilities, LLDP neighbor JSON builder, polkit via bus bridge, manager/link modules.
- **Integration role:** Modern RPC surface complementing D-Bus; also handles fd-passing workflows.
- **Risks:** FD validation and permission checks are security-sensitive; async reload reply coupling mirrors D-Bus complexity.
- **Study notes:** Follow `dispatch_link()` semantics and LLDP neighbor aggregation behavior (single link vs all links).

### `sources/base-system/systemd/src/network/networkd-manager-varlink.h`
- **Purpose:** Declares varlink server initialization entrypoint.
- **Important symbols/config:** `manager_varlink_init(Manager *m, int fd)`.
- **Dependencies:** Forward manager type.
- **Integration role:** Hook from manager setup into varlink infrastructure.
- **Risks:** Low.
- **Study notes:** Socket-activation fd path is handled in manager setup; read together with `manager_listen_fds()`.

### `sources/base-system/systemd/src/network/networkd-manager.c`
- **Purpose:** Global networkd manager lifecycle: setup, sockets/events, enumeration, reload/stop behavior, bus/udev/netlink integration.
- **Important symbols/config:**
  - Setup pipeline: `manager_setup()` wires event loop, rtnl/genl/nfnl, varlink, D-Bus, udev, resolver, defaults.
  - Enumeration pipeline: `manager_enumerate_*()` + `manager_enumerate_internal()`.
  - Runtime loop tail: `manager_post_handler()` processes queues and shutdown serialization.
  - Signal handling: terminate/restart/reload callbacks.
  - Reload path: `manager_reload()` -> per-link `link_reconfigure_full()`.
  - Startup defaults: `manager_set_keep_configuration()` (initrd/network-root heuristics).
- **Dependencies:** Extensive: sd-event/bus/netlink/resolve/varlink, link/qdisc/route/rule/nexthop/wifi modules, serialization/state hooks.
- **Integration role:** Top-level coordinator across all subsystems and external control channels.
- **Risks:** Ordering-sensitive initialization/shutdown; many optional kernel features (`EOPNOTSUPP`) and socket-activation paths; queue draining correctness affects lease cleanup and graceful restart.
- **Study notes:** Build a sequence diagram for `manager_setup() -> manager_enumerate() -> manager_start()`; then inspect shutdown path (`manager_stop()` + post handler).

### `sources/base-system/systemd/src/network/networkd-manager.h`
- **Purpose:** Defines `Manager` state container and manager API.
- **Important symbols/config:**
  - `ManagerState` lifecycle enum.
  - `struct Manager` fields for sockets, event loop, global policies, indices/maps, protocol defaults, queues, reload count, persistence fds, and sysctl/BPF tracking.
  - Public lifecycle/API declarations (`manager_new/setup/start/load_config/enumerate/reload`).
- **Dependencies:** Network config types, forward declarations, TLV helper for DHCP relay options.
- **Integration role:** Central shared state accessed by most networkd modules.
- **Risks:** High shared mutability and many ownership edges; teardown ordering in `manager_free()` must remain strict.
- **Study notes:** Treat as ownership map; pair with `manager_free()` to understand lifetime and cleanup discipline.

