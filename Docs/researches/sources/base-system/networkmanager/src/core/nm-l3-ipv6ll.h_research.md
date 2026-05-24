# Research: sources/base-system/networkmanager/src/core/nm-l3-ipv6ll.h

Source group: `group-003941-62a6f4e53049`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/core/nm-l3-ipv4ll.c`

- **Purpose**: Implements IPv4 link-local (RFC3927-style) lifecycle for one interface: enable/disable arbitration, address generation, ACD-driven state transitions, and L3 config installation/removal through `NML3Cfg`.
- **Important symbols/config**:
  - `NML3IPv4LL` runtime object with state, current `addr`, MAC/seed data, registration list, timers, and cached `l3cd`.
  - Registration API plumbing via `_registration_update()` and `NML3IPv4LLRegistration`; effective timeout is the minimum of active registrations, with `0` acting as a global disable.
  - State machine in `_ipv4ll_state_change()` with states: `DISABLED`, `WAIT_FOR_LINK`, `EXTERNAL`, `PROBING`, `READY`, `DEFENDING`.
  - Timeout logic in `_ipv4ll_set_timed_out_update()` using `TIMED_OUT_TIME_FACTOR` (5x registration timeout) and `timed_out_source`.
  - Address generation in `_ipv4ll_addrgen()` using SipHash keys over MAC-derived seed plus generation counter; skips first/last `/24` in `169.254/16`.
  - L3 config creation `_l3cd_config_create()` adds IPv4LL host address and `224.0.0.0/4` route entry, then commits through `nm_l3cfg_*`.
- **Dependencies**:
  - `NML3Cfg`/`NML3ConfigData`/commit APIs, `NMPlatform` object cache/lookups, ACD info (`NML3AcdAddrInfo`), GLib `GSource`, `c-list`, SipHash helpers, Ethernet/link helpers.
- **Integration role**:
  - Subscribes to `NM_L3CFG_SIGNAL_NOTIFY`; reacts to `PLATFORM_CHANGE_ON_IDLE` and `ACD_EVENT`.
  - Publishes config with `NM_L3CFG_CONFIG_FLAGS_ONLY_FOR_ACD` (IPv4 ACD without fully owning address lifecycle in kernel).
  - Emits IPv4LL notify events via `_nm_l3cfg_emit_signal_notify`.
- **Risks / edge cases**:
  - Timeout semantics are subtle: “timed out” means expiry set **and** no active timer; easy to misread.
  - `timeout_msec == 0` from any registration disables module behavior for all users (intentional but high-impact arbitration rule).
  - Address seed currently MAC-only (explicit FIXME about host-id mixing), so predictability/collision behavior may differ from other stacks.
  - External address adoption depends on platform/ACD view coherence; stale cache or delayed events can transiently flip states.
- **Study notes**:
  - Read `_ipv4ll_state_change()` first; it is the control center.
  - Then trace `_l3cfg_notify_cb()` to understand event-driven re-entry.
  - Compare `_l3cd_config_add/remove()` with IPv6LL implementation to see the different ACD/DAD ownership model.

## FILE: `sources/base-system/networkmanager/src/core/nm-l3-ipv4ll.h`

- **Purpose**: Public API and state model for IPv4LL manager object and registration-based enablement.
- **Important symbols/config**:
  - `NML3IPv4LLState` enum and `nm_l3_ipv4ll_state_is_good()` (`EXTERNAL/READY/DEFENDING` considered good).
  - Opaque `NML3IPv4LL` and `NML3IPv4LLRegistration`.
  - Registration APIs: `register_new/update/remove`; contract documents “zero timeout disables IPv4LL”.
  - Accessors: state, timed-out flag, selected address, emitted `l3cd`, platform/l3cfg/ifindex access.
- **Dependencies**:
  - `nm-l3cfg.h` types and NM assert/cast macros.
- **Integration role**:
  - Defines the multiparty arbitration surface used by higher-level components (e.g., DHCP + IPv4LL coexistence policy).
- **Risks / edge cases**:
  - Inline `NM_IS_L3_IPV4LL()` relies on struct layout assumptions (`l3cfg*` first, `ref_count` next), so ABI/layout drift would be dangerous.
- **Study notes**:
  - Header comments explain intended policy behavior (shared ownership, zero-timeout override) better than call sites.

## FILE: `sources/base-system/networkmanager/src/core/nm-l3-ipv6ll.c`

- **Purpose**: Manages IPv6 link-local address acquisition and maintenance using kernel DAD results, with either token IID or stable-privacy generation.
- **Important symbols/config**:
  - `NML3IPv6LL` object stores state, current LL address/object cache, generation settings, route table, notify callback, and idle/timeout sources.
  - Core loop in `_check()`:
    - discover suitable LL (`_pladdr_find_ll()`),
    - classify tentative vs ready vs failed,
    - generate new LL (`_generate_new_address()`),
    - manage retry/backoff timers (2s expect-address window; 10s backoff after DAD retry exhaustion).
  - Address generation modes:
    - token-based (`NM_UTILS_STABLE_TYPE_NONE`, one-shot IID with DAD retries capped by caller flow),
    - stable privacy (`nm_utils_ipv6_addr_set_stable_privacy`, RFC7217-style with extended retry budget).
  - Config sync `_lladdr_handle_changed()` adds/removes `l3cd` and schedules L3 commit + changed notification callback.
- **Dependencies**:
  - `NML3Cfg` config/commit/signal APIs, `NMPlatform` IP6 address cache iteration/lookup, kernel IPv6 flags (`IFA_F_TENTATIVE`, `IFA_F_DADFAILED`, `IFA_F_DEPRECATED`), GLib sources, stable address helpers in `nm-core-utils`.
- **Integration role**:
  - Subscribes to `PLATFORM_CHANGE_ON_IDLE` and re-evaluates on IP6-address cache changes.
  - Exposes state+address through callback (`NML3IPv6LLNotifyFcn`) and getter APIs.
  - Unlike IPv4LL path, actually installs/removes address config in kernel-facing L3 config to drive DAD.
- **Risks / edge cases**:
  - Explicit FIXME: compatibility with previous stable-privacy behavior is not guaranteed.
  - Fixed 2s wait window may classify slow configuration paths as failure/retry.
  - In `assume` mode it may adopt existing LL addresses, which can shift ownership expectations.
  - Retry/backoff tuning impacts convergence under repeated DAD conflicts.
- **Study notes**:
  - Start with `_check()` and `_pladdr_find_ll()` together; they encode nearly all behavior.
  - Compare `assume=true/false` branches to understand “reuse existing LL” vs “force self-generated LL”.

## FILE: `sources/base-system/networkmanager/src/core/nm-l3-ipv6ll.h`

- **Purpose**: Declares IPv6LL manager API, state enum, constructors for token/stable-privacy modes, and notify callback contract.
- **Important symbols/config**:
  - `NML3IPv6LLState` includes active internal states (`STARTING`, `DAD_IN_PROGRESS`, `READY`, `DAD_FAILED`) plus convenience external states (`NONE`, `DEFUNCT`) not used by core engine.
  - Constructors:
    - `nm_l3_ipv6ll_new_stable_privacy(...)`
    - `nm_l3_ipv6ll_new_token(...)`
    - both route through `_nm_l3_ipv6ll_new(...)`.
  - Accessors for state/address and derived `l3cd`.
- **Dependencies**:
  - `nm-l3cfg.h`, `nm-core-utils.h`, IPv6 address/IID utility types.
- **Integration role**:
  - Provides the interface consumed by higher-level device logic to run IPv6LL and receive asynchronous state transitions.
- **Risks / edge cases**:
  - Consumers must interpret pseudo-states (`NONE/DEFUNCT`) as policy-layer values, not engine output.
- **Study notes**:
  - Constructor argument constraints (token vs stable-privacy mutual exclusivity) are enforced in `_nm_l3_ipv6ll_new()` implementation.

