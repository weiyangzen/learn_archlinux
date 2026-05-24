# Research: sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd-network/dhcp6-client-internal.h

Source group: `group-004054-7cdfda0cd34f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd-network/dhcp-duid-internal.h`
- **Purpose:** Internal DUID wire-format definitions and validation helpers used by DHCPv6 client identity handling.
- **Important symbols/config:** `SYSTEMD_PEN=43793`; `DUIDType`; RFC8415 size limits (`MIN/MAX_DUID_*`); packed `struct duid`; wrapper `sd_dhcp_duid { size + raw/typed union }`.
- **Dependencies:** `sd-device`, `sd-id128`, endian helpers, hw address utilities.
- **Integration role:** Shared contract for DUID setters/getters/stringification and IAID generation entrypoint (`dhcp_identifier_set_iaid()`).
- **Risks:** Packed/flexible-array layout and endian assumptions must stay consistent across all producers/consumers; invalid size handling is security-critical.
- **Study notes:** Track how `sd_dhcp_duid_set_*` implementations respect these exact bounds and offsets.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd-network/dhcp6-client-internal.h`
- **Purpose:** Internal hooks for DHCPv6 client state observation.
- **Important symbols/config:** `dhcp6_client_set_state_callback()`, `dhcp6_client_get_state()`.
- **Dependencies:** `sd-dhcp6-client.h`.
- **Integration role:** Lets internal modules (and adapted NM glue) observe transitions without exposing extra public API.
- **Risks:** Callback/userdata lifetime ordering must match client object lifetime.
- **Study notes:** Compare with public callback path (`sd_dhcp6_client_set_callback`) in client implementation.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd-network/dhcp6-internal.h`
- **Purpose:** Core internal DHCPv6 client object layout and internal function/logging declarations.
- **Important symbols/config:** `DHCP6RequestIA` flags; full `struct sd_dhcp6_client` (state, timers, socket, DUID/IAID, IA_NA/IA_PD, ORO/options, callbacks); log macros with interface prefixing.
- **Dependencies:** event loop, protocol/option headers, DUID internals, ordered containers, time/network helpers.
- **Integration role:** Central schema tying send/receive/state machine/lease parsing modules together.
- **Risks:** High coupling; timer/state invariants are fragile if fields are changed without matching logic updates.
- **Study notes:** Map each timer field to its handler in `sd-dhcp6-client.c`.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd-network/dhcp6-lease-internal.h`
- **Purpose:** Internal lease data model and parser/setter API.
- **Important symbols/config:** `struct sd_dhcp6_lease` stores IDs, preference, timestamps/lifetimes, IA_NA/IA_PD, DNS/NTP/domain/FQDN/captive portal/vendor options; iterator macros `FOREACH_DHCP6_ADDRESS` / `FOREACH_DHCP6_PD_PREFIX`.
- **Dependencies:** DHCP6 option/protocol types, DNS resolver internals, sets/time utils.
- **Integration role:** Output object of message parsing and input for renewal/rebind/release message construction.
- **Risks:** Mixed ownership of heap buffers/strv/set members; iterator stateful fields (`addr_iter`, `prefix_iter`) are not thread-safe.
- **Study notes:** Verify all setters either copy data or document borrowed storage.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd-network/dhcp6-network.c`
- **Purpose:** Low-level DHCPv6 UDP socket bind/send helpers.
- **Important symbols/config:** bind on `DHCP6_PORT_CLIENT` with `sin6_scope_id=ifindex`; socket opts `IPV6_V6ONLY`, `IPV6_MULTICAST_LOOP=0`, `SO_REUSEADDR`, `SO_TIMESTAMP`; sendto `DHCP6_PORT_SERVER`.
- **Dependencies:** socket/fd utility wrappers, protocol constants.
- **Integration role:** Used by client start path and packet transmit path.
- **Risks:** Error propagation is raw `-errno`; any missing socket option semantics change affects receive timestamping and multicast behavior.
- **Study notes:** Confirm expected behavior on link-local-only interfaces and namespace/container environments.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd-network/dhcp6-option.c`
- **Purpose:** DHCPv6 option encode/decode core, including IA parsing and custom option objects.
- **Important symbols/config:** `dhcp6_option_can_request()` allowlist/denylist; generic append/parse helpers; IA/FQDN/user/vendor class appenders; IA/address/prefix/status/string/domain parsers; `sd_dhcp6_option_new/ref/unref` + hash ops.
- **Dependencies:** DHCP protocol/IA structs, DNS wire-format helpers, memory/strv/list helpers, network time conversion helpers.
- **Integration role:** Shared by client TX construction and lease RX parsing.
- **Risks:** Large switch tables can drift from IANA/RFC updates; parser intentionally ignores many suboption errors (interop-friendly but can hide peer issues); strict length checks are critical.
- **Study notes:** Pay attention to RFC-specific behaviors: omit T1/T2 when client sends IA, FQDN single-label trailing-zero handling, IAID mismatch path returns `-ENOANO`.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd-network/dhcp6-option.h`
- **Purpose:** Public-internal declarations for DHCPv6 option structures and APIs.
- **Important symbols/config:** `sd_dhcp6_option` object; packed `DHCP6Option`, `iaaddr`, `iapdprefix`, `ia_header`; `DHCP6IA` + address list shape.
- **Dependencies:** list/hash/ordered-set helpers, endian types, client type forward usage.
- **Integration role:** Type contract between option encoder/decoder, lease parser, and client state machine.
- **Risks:** Packed struct ABI changes would break wire encoding/decoding.
- **Study notes:** Keep `offsetof(DHCP6Option, data)` semantics in sync with parser bounds checks.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd-network/dhcp6-protocol.c`
- **Purpose:** String mappings and status-to-errno translation for DHCPv6 enums.
- **Important symbols/config:** state/message/status lookup tables; `dhcp6_message_status_to_errno()` maps `SUCCESS->0`, `NO_BINDING->-EADDRNOTAVAIL`, default `-EINVAL`.
- **Dependencies:** `string-table.h`, protocol enums.
- **Integration role:** Logging, diagnostics, and reply-status control flow decisions.
- **Risks:** Incomplete errno mapping compresses diverse status failures into `-EINVAL`.
- **Study notes:** If behavior branching on status expands, this mapping is a likely extension point.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd-network/dhcp6-protocol.h`
- **Purpose:** DHCPv6 protocol constants, enums, and wire message layout.
- **Important symbols/config:** `struct DHCP6Message` transaction/type overlay; multicast target `IN6_ADDR_ALL_DHCP6_RELAY_AGENTS_AND_SERVERS`; ports 546/547; retransmit constants; enums for state/message/status/NTP suboptions/FQDN flags.
- **Dependencies:** IPv6/UDP headers, endian macros, utility macros.
- **Integration role:** Canonical protocol definitions used everywhere in DHCPv6 codepath.
- **Risks:** Timer constants and enum coverage directly affect interoperability and behavior.
- **Study notes:** Message type and option codes are RFC/IANA anchored; updates require synchronized parser/encoder changes.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd-network/network-common.c`
- **Purpose:** Shared network utility functions (ifname resolution, endian-time conversions, test mode, timestamp extraction).
- **Important symbols/config:** `be{16,32}_{sec,msec}_to_usec`, inverse `usec_to_be*`, `time_span_to_stamp`, env-gated `network_test_mode_enabled()`, `triple_timestamp_from_cmsg()`.
- **Dependencies:** env/socket/unaligned helpers and time utilities.
- **Integration role:** Used by DHCP/DUID logic for lifetime conversion, reproducible test behavior, and RX timestamping.
- **Risks:** Conversion saturation choices (`UINT*_MAX-1` for finite clamp) affect protocol values; cached env parsing is process-global.
- **Study notes:** `time_span_to_stamp(0)->0` is intentional semantic for immediate expiry.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd-network/network-common.h`
- **Purpose:** Common macros/prototypes for interface-prefixed logging and time/ifname helpers.
- **Important symbols/config:** `log_interface_prefix_full_errno[_zerook]` macros perform lazy ifname fetch + standardized errno return pattern.
- **Dependencies:** link logging infra, time/endian types.
- **Integration role:** Uniform error/log behavior across DHCP modules.
- **Risks:** Macro side effects and debug-conditional logging can obscure behavior if callers pass expressions with effects.
- **Study notes:** Error macros return negative errno values; many callers rely on this for control flow.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd-network/sd-dhcp-duid.c`
- **Purpose:** DUID lifecycle operations and IAID derivation logic.
- **Important symbols/config:** DUID setters (`set`, `set_raw`, `set_llt`, `set_ll`, `set_en`), getters/stringification, `dhcp_identifier_set_iaid()` with legacy byte-order compatibility; fixed SipHash keys and test-mode deterministic machine-id.
- **Dependencies:** DUID internals, siphash, machine-id APIs, netif naming, endian helpers, test-mode helper.
- **Integration role:** Supplies client identity material used in DHCPv6 message client-id and IAID fields.
- **Risks:** `sd_dhcp_duid_set_llt()` uses `uint16_t time_from_2000y` then writes 32-bit field, which appears truncating and may reduce LLT timestamp fidelity; byte-order compatibility branch in IAID generation must remain stable for existing deployments.
- **Study notes:** NM has `DUID-UUID` path compiled out (`NM_IGNORED`), so supported operational types are LLT/LL/EN.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd-network/sd-dhcp6-client.c`
- **Purpose:** Full DHCPv6 client engine (configuration API, packet TX/RX, retransmission, state machine, timers, event-loop integration).
- **Important symbols/config:** setters for ifindex/address/MAC/DUID/IAID/options/FQDN/classes/MUD URL; transaction start/retry logic; `dhcp6_client_send_message()`; receive dispatcher; states `INFORMATION_REQUEST/SOLICIT/REQUEST/RENEW/REBIND/BOUND/STOPPING`.
- **Dependencies:** almost all internal DHCP6 modules plus event, socket, random, DNS/hostname validation, containers.
- **Integration role:** Orchestrator that consumes parsed leases and emits client events to higher layers.
- **Risks:** Complex state/timer transitions rely on assertions and strict sequencing; optional release-on-stop can fail silently by design; IAID defaults preserve historical byte-order bug (`legacy_unstable_byteorder=true`) for compatibility.
- **Study notes:** Message composition is state-specific and RFC-aware (Elapsed Time always appended; ORO augmented with SOL_MAX_RT/INF_MAX_RT/IRT where required).

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd-network/sd-dhcp6-lease.c`
- **Purpose:** Lease object implementation and reply option parsing/validation.
- **Important symbols/config:** parse pipeline `dhcp6_lease_new_from_message()` -> `dhcp6_lease_parse_message()`; IA parsing via option module; lifetime derivation (`T1/T2` normalization vs min valid lifetime); iterators/getters for addresses, prefixes, DNS/domains/NTP/FQDN/captive portal/vendor opts.
- **Dependencies:** DHCP6 internals, option parser, network-common conversions, strv/set/sort helpers.
- **Integration role:** Converts wire replies into normalized lease state used by client bound/renew/rebind logic.
- **Risks:** Mixed strict/fail-open behavior (some invalid options abort, others logged+ignored); client ID mismatch and missing server ID are hard failures; deprecated SNTP fallback behavior may mask modern NTP parsing issues.
- **Study notes:** Information-request mode has separate semantics (no IA required, `IRT` clamped to `>=600s`); DNR parsing code exists but is compiled out (`NM_IGNORED`).

