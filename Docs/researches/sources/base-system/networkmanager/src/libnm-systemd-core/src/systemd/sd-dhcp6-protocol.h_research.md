# Research: sources/base-system/networkmanager/src/libnm-systemd-core/src/systemd/sd-dhcp6-protocol.h

Source group: `group-004058-b71e5f6572ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/systemd/_sd-common.h`
- **Purpose**: Internal foundational header for libsystemd-style APIs; centralizes compiler attributes, declaration wrappers, enum ABI helpers, and cleanup-function macros.
- **Important symbols/configuration**:
  - Include guard plus hard error preventing direct include at top level.
  - Attribute macros: `_sd_printf_`, `_sd_sentinel_`, `_sd_packed_`, `_sd_pure_`, `_sd_const_`, `_sd_deprecated_`.
  - C/C++ linkage wrappers: `_SD_BEGIN_DECLARATIONS`, `_SD_END_DECLARATIONS`.
  - ABI-related enum helpers: `_SD_ENUM_FORCE_S64`, `_SD_ENUM_TYPE_S64`.
  - RAII helper generator: `_SD_DEFINE_POINTER_CLEANUP_FUNC(type, func)`.
- **Dependencies**: Assumes GCC/clang-style attributes and `INT64_MIN/MAX`, `int64_t` from transitive includes.
- **Integration role**: Cross-cutting base used by all public headers here; enforces consistent API annotations and forward-compat enum sizing.
- **Risks**:
  - Toolchain-version-conditional behavior (`__GNUC__`, C23 detection) can change type behavior across builds.
  - Misuse of private header include policy can break external consumers.
- **Study notes**: Treat this as ABI contract infrastructure; any change here has broad API/ABI blast radius.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/systemd/sd-device.h`
- **Purpose**: Public device/udev object API: lookup, introspection, enumeration, monitoring, and event integration.
- **Important symbols/configuration**:
  - Opaque types: `sd_device`, `sd_device_enumerator`, `sd_device_monitor`.
  - `sd_device_action_t` uses forced 64-bit enum ABI pattern and includes invalid sentinel `-EINVAL`.
  - Rich constructors (`*_new_from_*`) from syspath/devnum/ifname/path/etc.
  - Iterator-style accessors (`*_first`/`*_next`) for tags, links, properties, sysattrs, children.
  - Enumerator match filters and monitor filters.
  - Monitor/event-loop hooks: attach/detach `sd_event`, receive callbacks, FD/events/timeouts.
- **Dependencies**: `_sd-common.h`, `sd-event.h`, `sd-id128.h`, plus Linux device/stat headers.
- **Integration role**: Bridges device database/events into higher network stack logic (e.g., NM), both sync queries and async monitor stream.
- **Risks**:
  - Iterator APIs imply internal cursor state; concurrent/recursive iteration misuse is easy.
  - Many APIs return borrowed pointers (`const char **`): lifetime assumptions are critical.
  - Filter update/remove sequencing on monitor can lead to missed or extra events.
- **Study notes**: Map each call to ownership semantics (`ref/unref`) and return-code conventions before using in stateful code.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/systemd/sd-dhcp-duid.h`
- **Purpose**: DHCP DUID construction, parsing, mutation, and formatting API.
- **Important symbols/configuration**:
  - DUID type constants: `LLT`, `EN`, `LL`, `UUID`.
  - Opaque `sd_dhcp_duid`.
  - Set/get APIs in structured and raw forms; convenience constructors (`set_llt`, `set_ll`, `set_en`, `set_uuid`).
  - `sd_dhcp_duid_to_string` for textual representation.
- **Dependencies**: `_sd-common.h`, basic integer/sys types.
- **Integration role**: Provides stable client identity inputs for DHCPv6 client behavior.
- **Risks**:
  - Raw setters can bypass validation expectations if caller passes malformed payloads.
  - Type/data-size coupling must match RFC expectations.
- **Study notes**: Compare `set_raw` vs typed setters and confirm when generated DUID is persistent vs ephemeral in caller flow.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/systemd/sd-dhcp6-client.h`
- **Purpose**: DHCPv6 client control plane API: configure identity/options, start/stop protocol engine, receive lease events.
- **Important symbols/configuration**:
  - Event codes (`STOP`, retransmit expiries, `IP_ACQUIRE`, `INFORMATION_REQUEST`).
  - Opaque `sd_dhcp6_client` and callback signature.
  - Interface identity setters: ifindex/ifname/local addr/mac.
  - DUID/IAID controls and retrieval.
  - Option request controls: ORO, MUD URL, user/vendor class, vendor options.
  - Feature toggles: prefix delegation, address request, rapid commit, send release, information request mode.
  - Event-loop integration via `sd_event`; attach device via `sd_device`.
- **Dependencies**: `_sd-common.h`, `sd-device.h`, `sd-dhcp-duid.h`, `sd-dhcp6-lease.h`, `sd-dhcp6-option.h`, `sd-event.h`.
- **Integration role**: Main DHCPv6 runtime component feeding lease data into network configuration orchestration.
- **Risks**:
  - Large mutable configuration surface; ordering (setters before `start`) matters.
  - Callback-driven lifecycle can race with stop/detach if ownership handling is weak.
  - Option APIs allow custom payloads; malformed options can impact interoperability.
- **Study notes**: Build a lifecycle sequence diagram: `new -> configure -> attach event/device -> start -> callback/lease -> stop/unref`.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/systemd/sd-dhcp6-lease.h`
- **Purpose**: Read-only(ish) DHCPv6 lease inspection API for timers, addresses/prefixes, and ancillary config (DNS/NTP/domains/etc.).
- **Important symbols/configuration**:
  - Opaque `sd_dhcp6_lease`, forward-declared `sd_dns_resolver`.
  - Timestamp and lifetime getters (T1/T2/valid lifetime) with clock-aware variants.
  - Iterators for IA address set and prefix-delegation set.
  - Accessors for DNS, DNR, domains, NTP, FQDN, captive portal, vendor options.
  - Refcount API and cleanup macro.
- **Dependencies**: `_sd-common.h`, `sd-dhcp6-option.h`, IPv6/time-related types.
- **Integration role**: Data handoff object from DHCPv6 client to policy/application layers.
- **Risks**:
  - Iterator APIs again imply internal cursor state and call ordering requirements.
  - Timestamp APIs depend on chosen `clockid_t`; mixed clocks can cause subtle bugs.
  - Returned arrays/pointers likely tied to lease lifetime.
- **Study notes**: Verify which getters allocate vs return internal storage; document expected free/ownership behavior from implementation/docs.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/systemd/sd-dhcp6-option.h`
- **Purpose**: Generic DHCPv6 option object creation and lifetime management.
- **Important symbols/configuration**:
  - Opaque `sd_dhcp6_option`.
  - `sd_dhcp6_option_new(option, data, length, enterprise_identifier, ret)` supports both standard and vendor-context use.
  - `ref/unref` plus cleanup macro.
- **Dependencies**: `_sd-common.h`, `sd-dhcp6-protocol.h`.
- **Integration role**: Shared option container injected into DHCPv6 client request/vendor-option paths and returned from lease vendor-option queries.
- **Risks**:
  - Caller must supply correct wire-format payload and lengths.
  - Enterprise ID semantics matter for vendor options.
- **Study notes**: Cross-check where `enterprise_identifier` is required/ignored based on option code.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/systemd/sd-dhcp6-protocol.h`
- **Purpose**: DHCPv6 protocol constant table for option codes, aligned to IANA/RFC references.
- **Important symbols/configuration**:
  - Large enum `SD_DHCP6_OPTION_*` spanning core and extended options (up to `V6_DNR = 144` in this snapshot).
  - Inline comments annotate RFC provenance and unassigned gaps.
- **Dependencies**: `_sd-common.h`.
- **Integration role**: Canonical numeric registry for option handling across parser, builder, client config, and lease decoding.
- **Risks**:
  - Registry drift if upstream IANA evolves and header is not synced.
  - Consumers may assume completeness; unknown options still need robust handling.
- **Study notes**: Treat as constants only; behavior is implemented elsewhere. Keep parity checks against upstream systemd/IANA in long-lived forks.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/systemd/sd-event.h`
- **Purpose**: General event loop abstraction (beyond plain epoll) with prioritized sources and multiple source types.
- **Important symbols/configuration**:
  - Opaque `sd_event`, `sd_event_source`; sentinel `SD_EVENT_DEFAULT`.
  - Source states, enable modes (`OFF/ON/ONESHOT`), priorities (`IMPORTANT/NORMAL/IDLE`).
  - Add source APIs: IO, time, signal, child, inotify, defer/post/exit, memory pressure.
  - Loop control APIs: `prepare/wait/dispatch/run/loop/exit`.
  - Extensive per-source get/set APIs (priority, enablement, fd ownership, timing, ratelimit, floating, destroy callback, etc.).
  - Cleanup helpers for event and source refs.
- **Dependencies**: `_sd-common.h` and Linux signal/epoll/inotify/wait/time headers.
- **Integration role**: Core async substrate used by device monitor, DHCPv6 client, NDISC, and likely other networking components.
- **Risks**:
  - Ownership flags (`*_own`) on FDs/processes can cause leaks or double-close if misused.
  - Priority/ratelimit tuning can starve or delay critical handlers.
  - Signal/child APIs vary by feature macros (`_GNU_SOURCE`, `_POSIX_C_SOURCE`), affecting portability/ABI signatures.
- **Study notes**: Focus on lifecycle contract of `sd_event_source` and callback return semantics for error propagation.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/systemd/sd-id128.h`
- **Purpose**: 128-bit identifier type and utilities (formatting/parsing/generation/set membership).
- **Important symbols/configuration**:
  - `sd_id128_t` union (`bytes[16]`, `qwords[2]`).
  - String helpers and fixed buffer sizes (`SD_ID128_STRING_MAX`, UUID variant size).
  - Macros for literal construction (`SD_ID128_MAKE`) and formatting (`SD_ID128_FORMAT_*`, `SD_ID128_CONST_STR`).
  - ID sources: machine/boot/invocation and app-specific derivations.
  - Inline predicates: `equal`, `is_null`, `is_allf`, and vararg set membership.
- **Dependencies**: `_sd-common.h`, stdarg/string/inttypes.
- **Integration role**: Shared ID primitive used across APIs needing stable machine/session/trigger identifiers (e.g., device trigger UUID paths).
- **Risks**:
  - Macro-heavy API has evaluation caveats (`SD_ID128_FORMAT_VAL` evaluates argument repeatedly).
  - Endianness/UUID interpretation comments indicate subtle representation expectations.
- **Study notes**: Prefer function helpers over complex macros when side effects are possible in expressions.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/systemd/sd-ndisc.h`
- **Purpose**: IPv6 Neighbor Discovery client API (router/neighbor/redirect event handling).
- **Important symbols/configuration**:
  - Opaque `sd_ndisc`.
  - `sd_ndisc_event_t` with forced 64-bit enum ABI and invalid sentinel.
  - Callback signature provides event type plus message pointer payload.
  - Controls: create/ref/unref, start/stop/running, attach/detach `sd_event`, bind interface identity/link-local/mac.
- **Dependencies**: `_sd-common.h`, `sd-event.h`, and NDISC-specific message headers (`sd-ndisc-neighbor.h`, `sd-ndisc-protocol.h`, `sd-ndisc-redirect.h`, `sd-ndisc-router.h`).
- **Integration role**: Complements DHCPv6 by handling RA/ND ecosystem data for IPv6 network configuration.
- **Risks**:
  - `void *message` payload is event-dependent; incorrect casting/dispatch can break at runtime.
  - Interface/address/mac must be configured coherently before start.
- **Study notes**: Next step is to inspect the per-message headers to map event type to concrete message struct and ownership rules.

