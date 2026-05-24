# Research: sources/base-system/systemd/src/libsystemd/sd-network/network-util.c

Source group: `group-008715-b91051c0fb2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-network/network-util.c`

- **Purpose**: Implements higher-level network state helpers on top of `sd-network` string APIs, including online heuristics, enum↔string mappings, state-range parsing, and typed operational-state retrieval.
- **Important symbols**:
  - `network_is_online()`: Primary boolean helper; prefers `ONLINE_STATE`, falls back to carrier/address heuristics.
  - `DEFINE_STRING_TABLE_LOOKUP(...)` for `link_operstate`, `link_carrier_state`, `link_required_address_family`, `link_address_state`, `link_online_state`.
  - `parse_operational_state_range()`: Parses `"min"`, `"min:"`, `"min:max"`, `":max"` into `LinkOperationalStateRange`.
  - `network_link_get_operational_state()`: Converts link `OPER_STATE` string into typed `LinkOperationalState`.
- **Configuration / behavior details**:
  - Unknown `ONLINE_STATE` path: if either carrier/address cannot be read, function treats system as online (explicit “assume online if unknown” policy).
  - Heuristic “online” requires carrier in `{degraded-carrier, carrier}` and address in `{routable, degraded}`.
  - Default max in range parsing is `LINK_OPERSTATE_ROUTABLE`; empty min becomes `LINK_OPERSTATE_MISSING`.
- **Dependencies**:
  - Directly depends on `sd_network_get_*` and `sd_network_link_get_operational_state` from `sd-network.c`.
  - Uses shared systemd utility layers: string tables, `STR_IN_SET`, allocation helpers, assertions, `strndup`.
- **Integration role**:
  - Bridges raw runtime state strings from `/run/systemd/netif/*` (via `sd-network`) to validated enums and policy decisions used by callers that want stable typed semantics.
- **Risks / edge cases**:
  - “Unknown means online” can produce optimistic false positives during startup or state-file gaps.
  - `parse_operational_state_range()` rejects empty/invalid tokens; callers must handle `-EINVAL` robustly.
  - Enum/string mismatch across producers/consumers would surface as negative enum conversion errors.
- **Study notes**:
  - This file is the policy/normalization layer; `sd-network.c` is mostly transport/parsing.
  - String table macros are central to how systemd keeps enum conversion consistent and low-boilerplate.

---

### FILE: `sources/base-system/systemd/src/libsystemd/sd-network/network-util.h`

- **Purpose**: Declares shared network state types, conversion APIs, constants, and validation helpers for `sd-network` utilities.
- **Important symbols**:
  - `NETWORK_DIRS` / `NETWORK_DIRS_NULSTR`: canonical config search path macros for `systemd/network`.
  - Enums: `AddressFamily`, `LinkOperationalState`, `LinkCarrierState`, `LinkAddressState`, `LinkOnlineState`.
  - `AF_TO_ADDRESS_FAMILY(int af)`: maps `AF_INET`/`AF_INET6` to bitmask `AddressFamily`.
  - `DECLARE_STRING_TABLE_LOOKUP(...)` declarations for enum-string converters.
  - `LinkOperationalStateRange` + `LINK_OPERSTATE_RANGE_DEFAULT` / `..._INVALID`.
  - Inline validators: `operational_state_is_valid`, `operational_state_range_is_valid`, `operational_state_is_in_range`.
- **Configuration / semantics**:
  - `AddressFamily` is a bitmask (`IPV4|IPV6`), not a simple ordinal enum.
  - `LinkCarrierState` aliases specific `LinkOperationalState` values, preserving numeric compatibility.
  - Default operstate range spans `DEGRADED`→`ROUTABLE` (implicitly “good enough for online” thresholding).
- **Dependencies**:
  - Pulls constants/macros from `constants.h` and forward declarations from `sd-forward.h`.
  - Requires socket AF constants via `<sys/socket.h>`.
- **Integration role**:
  - Contract surface between implementation (`network-util.c`) and consumers; ensures cross-module consistency for parsing and comparisons.
- **Risks / edge cases**:
  - Numeric aliasing between enums is intentional but fragile if future enum ordering changes.
  - `_..._INVALID = -EINVAL` pattern relies on negative-space checks (`<0`) in callers.
- **Study notes**:
  - The inline range helpers are key to defensive checks before policy evaluation.
  - This header encodes state taxonomy used by both networkd-facing and client-facing logic.

---

### FILE: `sources/base-system/systemd/src/libsystemd/sd-network/sd-network.c`

- **Purpose**: Implements libsystemd `sd_network_*` and `sd_network_link_*` APIs by reading runtime state files in `/run/systemd/netif/`, plus inotify-based change monitoring.
- **Important symbols**:
  - Core readers: `network_get_string()`, `network_get_strv()`, `network_link_get_string()`, `network_link_get_boolean()`, `network_link_get_strv()`.
  - Public getters for global state (`sd_network_get_*`) and per-link state (`sd_network_link_get_*`) covering operational/admin/address/online/DNS/NTP/etc.
  - `network_link_get_ifindexes()`: parses space-separated ifindex lists into `int[]` with trailing `0`.
  - Monitor API: `sd_network_monitor_new/unref/flush/get_fd/get_events/get_timeout`.
- **Configuration / behavior details**:
  - Global state source: `/run/systemd/netif/state`.
  - Per-link source: `/run/systemd/netif/links/<ifindex>`.
  - Empty parsed values return `-ENODATA`; missing files/fields propagate parse errors.
  - `strv` outputs are deduplicated (`strv_uniq`).
  - Drop-ins use `strv_split_full(..., ":", EXTRACT_CUNESCAPE)`, so escaped separators are handled.
  - Monitor watches are added progressively (`/run/systemd/netif/links/` fallback to parent dirs if absent).
- **Dependencies**:
  - Heavy use of systemd utility layers: env parsing, word extraction, boolean parsing, realloc helpers, errno helpers, inotify iteration macros.
  - Kernel interfaces: `inotify`, `stat`, `read`, `poll` constants.
- **Integration role**:
  - Serves as the low-level data access layer for runtime networking state generated by systemd-networkd stack; consumed by higher-level helpers like `network-util.c`.
  - Provides event fd abstraction (`sd_network_monitor`) for consumers to react to link directory changes.
- **Risks / edge cases**:
  - State is file-backed and inherently race-prone; consumers must tolerate transient `-ENOENT`/`-ENODATA`.
  - The monitor-handle encoding (`FD_TO_MONITOR` pointer arithmetic) is compact but non-obvious and assumes integer/pointer round-trip behavior used in systemd.
  - `sd_network_monitor_get_events()` currently hardcodes `POLLIN`; future expansion must preserve API expectations.
  - Watch replacement logic in `flush` depends on directory-create/delete event ordering.
- **Study notes**:
  - Most APIs are thin wrappers; behavior differences are concentrated in parsing helpers and monitor setup.
  - Useful mental split: `sd-network.c` = file/parsing transport, `network-util.c` = typed/policy interpretation.

