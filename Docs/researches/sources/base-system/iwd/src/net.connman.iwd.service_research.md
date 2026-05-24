# Research: sources/base-system/iwd/src/net.connman.iwd.service

Source group: `group-003463-a3e29eb2ddf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/src/mpdu.c`
- **Purpose:** Validates incoming 802.11 management MPDUs and sorts outbound management IEs by spec-defined order for selected subtypes.
- **Important symbols/config:** Large static IE order tables (`association_*`, `reassociation_*`, `probe_request_*`, `beacon` etc.); `mpdu_validate()`, `validate_mgmt_mpdu()`, per-subtype validators, `validate_mgmt_ies()`, `mpdu_sort_ies()`.
- **Dependencies:** ELL (`ie_tlv_iter_*`, `L_ARRAY_SIZE`, logging/util macros), local IE/MPDU type definitions from `ie.h` and `mpdu.h`.
- **Integration role:** Front-door parser/sanity gate for management frames before higher-layer handling; helper for consistent IE ordering when constructing frames.
- **Risks:** Validation is intentionally permissive in places (unknown IEs accepted, probe response IE ordering not checked, duplicate identical IEs tolerated), which improves interoperability but can reduce strictness/security hardening. Uses global `sortinfo` for `qsort` comparator (safe only because iwd is single-threaded by design). Potentially suspicious double endian conversion in auth status check (`L_LE16_TO_CPU(L_LE16_TO_CPU(body->status))`).
- **Study notes:** Good map of iwd’s practical 802.11 compliance strategy: strict on frame shape/length, selective on IE semantics, and explicitly pragmatic where real-world AP behavior is messy.

## `sources/base-system/iwd/src/mpdu.h`
- **Purpose:** Defines wire-level 802.11 management frame structs/enums and mpdu utility APIs used by parser/builder logic.
- **Important symbols/config:** `enum mpdu_management_subtype`, auth algorithms, reason/status code enums, packed structs (`mpdu_fc`, `mmpdu_header`, per-frame bodies), `MPDU_SEQUENCE_NUMBER`, exported APIs (`mpdu_validate`, `mmpdu_body`, `mpdu_sort_ies`).
- **Dependencies:** Linux/UAPI byte order and type headers (`asm/byteorder.h`, `linux/types.h`), endian-conditional bitfields.
- **Integration role:** Shared contract between frame processing modules; ensures consistent layout assumptions for parsing/building management frames.
- **Risks:** Bitfield layout depends on endianness macros and compiler packing behavior; any ABI/compiler mismatch can break parsing. Header declares many status/reason codes, so spec drift requires periodic sync.
- **Study notes:** This file is the canonical structure dictionary for management-plane frame internals in iwd.

## `sources/base-system/iwd/src/mschaputil.c`
- **Purpose:** Implements MS-CHAPv1/v2 crypto utility primitives used in EAP/MSCHAP authentication flows.
- **Important symbols/config:** `mschap_des_encrypt()` (56-bit key expansion/parity for DES API), `mschap_nt_password_hash()` (UTF-8 -> UCS-2LE -> MD4), `mschapv2_generate_nt_response()`, `mschapv2_hash_nt_password_hash()`, `mschapv2_generate_authenticator_response()`, username domain stripping helper.
- **Dependencies:** ELL crypto/checksum utilities (`l_cipher_*`, `l_checksum_*`, `l_util_hexstring_upper`), `explicit_bzero` from `missing.h`.
- **Integration role:** Provides deterministic RFC2759-style response generation for authentication exchanges; low-level helper used by higher EAP/state-machine code.
- **Risks:** Legacy cryptography (DES/MD4/SHA1 combo) is protocol-mandated but weak by modern standards; must be tightly scoped to compatibility use. Assumes valid UTF-8 password input. Typo in helper name (`mschapv2_exlude_domain_name`) is harmless but signals maintainability rough edge.
- **Study notes:** Sensitive buffers are actively zeroed, which is a notable defensive implementation detail.

## `sources/base-system/iwd/src/mschaputil.h`
- **Purpose:** Public interface for MS-CHAP utility routines.
- **Important symbols/config:** `NT_CHALLENGE_RESPONSE_LEN`, function declarations for NT hash/response and authenticator response generation.
- **Dependencies:** Requires fixed-size byte arrays expected by caller; implementation in `mschaputil.c`.
- **Integration role:** Boundary between auth protocol logic and crypto helper logic.
- **Risks:** API relies on caller-provided buffers of exact lengths; misuse causes memory safety issues outside this module.
- **Study notes:** Small, stable API; easiest point to mock for higher-level authentication tests.

## `sources/base-system/iwd/src/net.connman.iwd.service`
- **Purpose:** D-Bus service activation descriptor for `net.connman.iwd`.
- **Important symbols/config:** `Name=net.connman.iwd`, `SystemdService=iwd.service`, `Exec=/bin/false`, `User=root`.
- **Dependencies:** D-Bus daemon and systemd activation path.
- **Integration role:** Ensures D-Bus name requests route to systemd-managed `iwd.service` instead of directly executing daemon via D-Bus.
- **Risks:** If `iwd.service` is missing/misnamed, D-Bus activation fails; `Exec=/bin/false` is intentional and can confuse unfamiliar operators.
- **Study notes:** This is a classic “systemd owns lifecycle” D-Bus service file pattern.

## `sources/base-system/iwd/src/netconfig-commit.c`
- **Purpose:** Commits `l_netconfig` state to system networking via backend abstraction (default rtnetlink backend or external D-Bus netconfig agent backend).
- **Important symbols/config:** `struct netconfig_commit_ops`, backend switch (`netconfig_switch_backend`), lifecycle (`netconfig_commit_init/free`), commit completion (`netconfig_commit_done`), ARP/FILS neighbor optimizations (`netconfig_dhcp_gateway_to_arp`, `netconfig_commit_fils_macs`), agent registration/unregistration and D-Bus marshaling helpers.
- **Dependencies:** ELL netlink/netconfig/dbus/time/queue APIs; iwd `netdev`, `resolve`, FILS IE types.
- **Integration role:** Bridge layer between logical IP config events and actual OS/network-manager application path; also handles resolver updates and connected/failed notifications.
- **Risks:** Backend-global switching affects all active `netconfig` objects; agent failure/disconnect paths must be robust. D-Bus payload builder correctness is critical for external agent interoperability. Likely bug: route MTU is emitted under `"Priority"` key instead of an MTU key in `netconfig_agent_append_route()`.
- **Study notes:** Clean separation of “compute config” (`netconfig.c`) vs “apply config” (`netconfig-commit.c`), plus overridable backend design for integration with external managers.

## `sources/base-system/iwd/src/netconfig.c`
- **Purpose:** Owns per-interface IP configuration policy/lifecycle (static vs DHCP/SLAAC, IPv4/IPv6 enablement, DNS/gateway overrides, FILS-provided IP info, runtime start/stop/reconfigure).
- **Important symbols/config:** Global settings (`ROUTE_PRIORITY_OFFSET`, `ipv6_enabled`, `mdns_global`), `netconfig_load_settings()`, `netconfig_configure()/reset()/reconfigure()`, FILS helpers (`netconfig_get_fils_ip_req`, `netconfig_handle_fils_ip_resp`, `netconfig_load_fils_settings`), event handler bridging to commit layer.
- **Dependencies:** ELL `l_netconfig`, DHCPv4/v6 and ICMPv6 clients, iwd config/settings/module infra, `resolve`, `netdev`, FILS IE structs.
- **Integration role:** Main orchestrator for network-layer behavior after Wi-Fi association; feeds events/config to `netconfig_commit()` and emits higher-level connected/failed notifications.
- **Risks:** Complex mixed-source config merging (profile settings, global settings, runtime FILS, DHCP) can create precedence edge cases. Potential logic defect: `netconfig_get_fils_ip_req()` DNS condition checks IPv4 override in both branches (second likely intended IPv6 override index). Config parsing is resilient but permissive defaults can mask operator misconfiguration.
- **Study notes:** Good file to trace full L3 flow: settings parse -> `l_netconfig` setup -> event callback -> commit backend -> resolver/notification side effects.

## `sources/base-system/iwd/src/netconfig.h`
- **Purpose:** Declares `netconfig` state object and public APIs for netconfig lifecycle, FILS integration, commit backend interaction, and status notification.
- **Important symbols/config:** `struct netconfig`, `enum netconfig_event`, `INDEX_FOR_AF(af)` macro, function prototypes for load/configure/reset/commit/register-agent.
- **Dependencies:** Forward declarations for `netdev`, `resolve`, FILS structs, and ELL netconfig event types.
- **Integration role:** Central interface contract consumed by station/network components and commit backend implementation.
- **Risks:** `INDEX_FOR_AF` maps any non-`AF_INET` family to index `1`; callers must only pass `AF_INET`/`AF_INET6` to avoid silent misuse.
- **Study notes:** Captures the full mutable state machine fields (`started`, `connected`, overrides, `commit_data`) needed to understand behavior across both `netconfig.c` and `netconfig-commit.c`.

