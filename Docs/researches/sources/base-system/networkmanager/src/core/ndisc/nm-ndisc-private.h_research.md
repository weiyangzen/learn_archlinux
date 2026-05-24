# Research: sources/base-system/networkmanager/src/core/ndisc/nm-ndisc-private.h

Source group: `group-003969-575436c157a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/core/ndisc/nm-fake-ndisc.c`

- **Purpose**: Test/fake `NMNDisc` backend that injects scripted Router Advertisements (RAs) via GLib timers instead of real network packets.
- **Important symbols/config**:
  - `FakeRa`, `FakePrefix`: queued RA payload model (gateways, prefixes, DNS, DHCP level, hop limit, MTU).
  - `nm_fake_ndisc_add_*()` APIs: build staged RA sequence.
  - `receive_ra()`: applies one queued RA into core cache via `nm_ndisc_add_*()` helpers, computes `changed` bitmask, calls `nm_ndisc_ra_received()`.
  - `NM_FAKE_NDISC_RS_SENT` signal emitted by `send_rs()`.
- **Dependencies**: GLib (`GArray`, `GSList`, `g_timeout_add_seconds`), IPv6 parsing (`inet_pton`), core private API (`nm-ndisc-private.h`), L3 config (`nm-l3cfg.h`).
- **Integration role**: Plugs into `NMNDiscClass` (`start/stop/send_rs`) and exercises the same state machine used by real NDP backends.
- **Risks**:
  - Heavy use of `g_assert()`/`g_assert_not_reached()` means invalid test input aborts process.
  - RA ordering is strictly queue-based; timing semantics depend on `seconds_after_previous`.
- **Study notes**: Good reference for minimal contract an `NMNDisc` implementation must satisfy.

## `sources/base-system/networkmanager/src/core/ndisc/nm-fake-ndisc.h`

- **Purpose**: Public interface for fake NDisc backend.
- **Important symbols/config**:
  - GObject type macros for `NMFakeNDisc`.
  - Constructor: `nm_fake_ndisc_new(NML3Cfg *l3cfg)`.
  - RA scripting API: `add_ra`, `add_gateway`, `add_prefix`, `add_dns_server`, `add_dns_domain`, `emit_new_ras`, `done`.
  - Signal name macro: `NM_FAKE_NDISC_RS_SENT`.
- **Dependencies**: `nm-ndisc.h` types (`NMNDisc*`, DHCP level, router preference enums).
- **Integration role**: Used by tests/simulated paths to drive core neighbor-discovery logic without libndp/socket traffic.
- **Risks**: Header exposes mutable scripting interface; misuse (bad RA IDs, bad addresses) leads to assert in `.c`.
- **Study notes**: Read alongside `.c` to see lifecycle expectations (`emit_new_ras` starts timer only if idle).

## `sources/base-system/networkmanager/src/core/ndisc/nm-lndp-ndisc.c`

- **Purpose**: Real NDP backend using `libndp` for RS/RA receive+send in host/router modes.
- **Important symbols/config**:
  - `receive_ra()`: parses RA + options (PIO, RIO, RDNSS, DNSSL, MTU, optional PREF64), normalizes into `nm_ndisc_add_*()` updates.
  - `send_rs()` and `send_ra()`: build/transmit ICMPv6 RS/RA messages via libndp.
  - `_LOG_INVALID_RA` + `NMRateLimit`: suppress log flooding on malformed/oversized input.
  - `event_ready()`: libndp eventfd pump, netns-aware.
- **Dependencies**: `libndp`, GLib sources, NetworkManager platform/netns utils, DNS wire-format helper (`nm_sd_dns_name_to_wire_format`), core private NDisc API.
- **Integration role**: Production implementation bound to `NMNDiscClass` virtuals (`start/stop/send_rs/send_ra`), feeding core cache/timers.
- **Risks**:
  - Outgoing RA option packing is size-sensitive; overflow paths omit options (logged/rate-limited).
  - Domain encoding failures in DNSSL are silently skipped (intentional robustness, but may hide bad upstream data).
  - Behavior differs by compile flag `HAVE_CLAT` (PREF64 support conditional).
- **Study notes**: Best file to study RFC-driven parsing/validation behavior and how wire data maps to `NMNDiscData`.

## `sources/base-system/networkmanager/src/core/ndisc/nm-lndp-ndisc.h`

- **Purpose**: Public type/constructor declaration for libndp-backed implementation.
- **Important symbols/config**:
  - GObject type macros for `NMLndpNDisc`.
  - `nm_lndp_ndisc_new(const NMNDiscConfig *config)`.
- **Dependencies**: `nm-ndisc.h`, `nm-core-utils.h`.
- **Integration role**: Factory entry for creating the real NDisc engine from validated `NMNDiscConfig`.
- **Risks**: Minimal in header; correctness relies on `.c` constructor preconditions (netns switch, `ndp_open` success).
- **Study notes**: Small surface; main semantics live in `.c`.

## `sources/base-system/networkmanager/src/core/ndisc/nm-ndisc-private.h`

- **Purpose**: Internal contract shared by `NMNDisc` core and backend implementations.
- **Important symbols/config**:
  - `NMNDiscDataInternal` (public snapshot + mutable `GArray` stores).
  - Core callbacks: `nm_ndisc_ra_received()`, `nm_ndisc_rs_received()`.
  - Merge helpers: `nm_ndisc_add_gateway/address/route/pref64/dns_server/dns_domain`.
  - Internal logging macros (`_LOG`, `_NMLOG`) with interface-prefixed context.
- **Dependencies**: `nm-ndisc.h` and NM logging utility macros.
- **Integration role**: Boundary layer: backends parse packets/timers, then call these helpers; core handles dedup, expiry, signaling.
- **Risks**: Private header implies tight coupling; changes affect all backends (`fake`, `lndp`, others).
- **Study notes**: Start here to understand which responsibilities belong to backend vs shared core.

## `sources/base-system/networkmanager/src/core/ndisc/nm-ndisc.c`

- **Purpose**: Core neighbor-discovery state machine: data dedup/merge, lifetime handling, RS/RA scheduling, config emission, router-mode announcements.
- **Important symbols/config**:
  - `NMNDiscPrivate` holds mutable state, timers, config, netns, and cached `NML3ConfigData`.
  - `nm_ndisc_data_to_l3cd()`: converts RA-derived cache into L3 config objects.
  - `nm_ndisc_add_*()` family: dedup/update/remove rules with expiry semantics.
  - Timer logic: `solicit_timer_cb` (RFC7559-style backoff), `check_timestamps`, `timeout_expire_cb`, RA timeout signal.
  - Router mode: `announce_router_initial/solicited`, `send_ra` virtual use.
- **Dependencies**: GLib/GObject, NM platform/netns/l3cfg/l3-config-data, IPv6 helpers, random/jitter utils.
- **Integration role**: Central orchestration layer used by specific backends (`fake`, `lndp`) and consumed by upper L3 management through `config-received`.
- **Risks**:
  - **Likely copy/paste defects in cleaners**: `clean_routes`, `clean_dns_servers`, `clean_dns_domains` call `_array_set_size_max(rdata->gateways, ...)` instead of their own arrays.
  - `clean_dns_domains()` uses `if (i != 0)` when deciding `changed`; appears to signal change whenever list non-empty, even without removals.
  - Complex timer interplay (RS retry, pre-expiry solicit, RA timeout) is easy to regress.
- **Study notes**:
  - Read in order: `nm_ndisc_start/stop` -> `nm_ndisc_ra_received` -> `check_timestamps`.
  - Compare each `nm_ndisc_add_*` with corresponding cleaner for lifecycle invariants.

## `sources/base-system/networkmanager/src/core/ndisc/nm-ndisc.h`

- **Purpose**: Public API/types/constants for IPv6 Neighbor Discovery component.
- **Important symbols/config**:
  - Data models: `NMNDiscGateway`, `NMNDiscAddress`, `NMNDiscRoute`, `NMNDiscPref64`, DNS structs, `NMNDiscData`.
  - Config/enums: `NMNDiscConfig`, `NMNDiscConfigMap`, node type, DHCP level.
  - Lifetime helpers: `_nm_ndisc_lifetime_to_expiry()` / `_nm_ndisc_lifetime_from_expiry()`.
  - API: start/stop, IID updates, DAD handling, sysctl-derived defaults, conversion to `NML3ConfigData`.
- **Dependencies**: NM setting/platform/object headers, Linux ifaddr flags, IPv6 structs.
- **Integration role**: Stable interface between NDisc core/backends and higher-level IP configuration pipeline.
- **Risks**:
  - Lifetime math assumes sane timestamp ranges (explicitly not overflow-hardened).
  - Public structs mix raw pointers (`domain`) and lifetimes; ownership rules must be followed by callers.
- **Study notes**: Treat as authoritative schema for what RA-derived state exists and which change bits can be emitted.

