# Research: sources/base-system/iwd/src/knownnetworks.h

Source group: `group-003462-45195e811c0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/src/ie.c`
- **Purpose:** Core 802.11 Information Element (IE) parsing/building utilities: generic TLV iteration, RSN/WPA/OSEN parsing, FT/FILS helpers, vendor IE extraction/encapsulation, and validation helpers.
- **Important symbols/config:** `ie_tlv_iter_*`, `ie_tlv_builder_*`, `ie_parse_rsne/wpa/osen`, `ie_build_rsne/wpa/osen`, OUI constants (`ieee_oui`, `microsoft_oui`, `wifi_alliance_oui`), RSN cipher/AKM conversions, `ie_validate_he_capabilities`.
- **Dependencies:** `ell` helpers (`l_get_le16`, `l_malloc`, queues/bit ops), `src/crypto.h` constants, `src/util.h` IP/subnet helpers, enums/structs from `ie.h`.
- **Integration role:** Central codec layer used by scan, association/auth flows, AP profile emission, FT roaming, Hotspot 2.0, OWE transition handling, and FILS IP-assignment IE exchange.
- **Risks:**
  - API mismatch risk: `ie_parse_network_cost` parameter order in `.c` is `(level, flags)` while header declares `(flags, level)`.
  - `ie_parse_hs20_indication*` uses `uint8_t *domain_id` but assigns `l_get_u16(...)` (possible truncation/spec-width mismatch).
  - Many parser paths return generic `-EBADMSG`; diagnosing malformed frames may be hard.
  - `ie_tlv_vendor_ie_encapsulate` does pointer arithmetic on `const void *data` (compiler extension reliance).
- **Study notes:** Start with `ie_tlv_iter_next` + `RSNE_ADVANCE` macro flow, then `parse_ciphers()` shared RSN/OSEN logic, then WPA-specific branch; these are the main control hubs.

## `sources/base-system/iwd/src/ie.h`
- **Purpose:** Public IE API and canonical constants/types for 802.11 element IDs, RSN cipher/AKM bitmasks, and parse/build data structures.
- **Important symbols/config:** `enum ie_type` (includes extension IDs via `256 + n`), `ie_rsn_info`, `ie_ft_info`, FILS request/response structs, helpers like `IE_AKM_IS_*`, `IE_GROUP_CIPHERS`, `MAX_BUILDER_SIZE`.
- **Dependencies:** `src/defs.h` (e.g., `SSID_MAX_SIZE`), libc types, implementation in `ie.c`.
- **Integration role:** Shared contract across station, AP, roaming, security, and protocol-specific modules.
- **Risks:** Header/API drift already visible (`ie_parse_network_cost` arg order vs implementation); many bitmask enums must stay synchronized with parser/build switch statements in `ie.c`.
- **Study notes:** Treat this as the schema; cross-check every exported function’s signature against `ie.c`.

## `sources/base-system/iwd/src/ip-pool.c`
- **Purpose:** Runtime IPv4 AP subnet/address allocator that avoids collisions with addresses already used on the host.
- **Important symbols/config:** `ip_pool_select_addr4`, `ip_pool_get_addr4`, `ip_pool_append_range`, `used_addr4_list`, RTNL callback `ip_pool_addr_notify`.
- **Dependencies:** RTNL (`l_netlink`, `l_rtnl_ifaddr4_dump`, address objects), `netconfig_enabled()`, `iwd_get_rtnl()`, `util_ip_prefix_tohl`.
- **Integration role:** Backing logic for AP-mode built-in DHCP/network config when selecting local subnet/gateway address.
- **Risks:**
  - Integer shift assumptions (`1 << (32 - prefix)`); relies on valid prefix bounds.
  - Dynamic system state races: address dump + notifications may transiently lag.
  - On parse/selection failures, error path is `-EINVAL`/`-EEXIST`; caller must differentiate user config vs exhaustion.
- **Study notes:** The key algorithm is “build used subnet ranges, subtract from allowed pool, pick random free subnet”.

## `sources/base-system/iwd/src/ip-pool.h`
- **Purpose:** Public API for IPv4 pool selection and querying selected AP address per interface.
- **Important symbols/config:** `ip_pool_select_addr4`, `ip_pool_get_addr4`.
- **Dependencies:** `struct l_rtnl_address` type from ELL RTNL.
- **Integration role:** Minimal header used by AP/network-config code paths.
- **Risks:** No local include for `l_rtnl_address` declaration in this header snippet; include-order assumptions apply.
- **Study notes:** Keep callers strict on ownership/freeing of returned `l_rtnl_address*`.

## `sources/base-system/iwd/src/iwd-dbus.conf`
- **Purpose:** D-Bus system bus policy for `net.connman.iwd`.
- **Important symbols/config:** Root can own/send and use agent interfaces; `wheel`/`netdev` can send to destination; default context denies destination.
- **Dependencies:** System D-Bus daemon policy loading.
- **Integration role:** Security gate controlling who can call iwd on system bus.
- **Risks:** Group-based access (`wheel`, `netdev`) broadens control surface; distro group membership policy matters.
- **Study notes:** This file assumes baseline deny in system.conf and punches explicit holes.

## `sources/base-system/iwd/src/iwd.ap.rst`
- **Purpose:** Manpage for AP provisioning files (`$STATE_DIRECTORY/ap`).
- **Important symbols/config:** `[General]` channel/rekey/DisableHT, `[Security]` passphrase/PSK/ciphers, `[IPv4]` AP DHCP subnet options, `[WSC]` DeviceName/PrimaryDeviceType/AuthorizedMACs.
- **Dependencies:** Refers to `iwd.config(5)` and `iwd.network(5)` semantics.
- **Integration role:** User/admin-facing contract for AP mode behavior and defaults.
- **Risks:** Misconfigured country/channel can silently block 5GHz AP operation; incorrect IPv4 pool/netmask combos can exhaust subnets.
- **Study notes:** `[IPv4]` section directly maps to `ip-pool.c` behavior for subnet selection logic.

## `sources/base-system/iwd/src/iwd.config.rst`
- **Purpose:** Manpage for global `main.conf`.
- **Important symbols/config:** `[General]` network config enablement, randomization, roaming thresholds, MFP, OCV, country, SystemdEncrypt; `[Network]` IPv6/DNS integration; `[IPv4] APAddressPool`; driver quirks.
- **Dependencies:** Many runtime modules consult these values (`manager`, `netconfig`, storage encryption, roaming logic).
- **Integration role:** Central operator control plane for daemon-wide policy.
- **Risks:** Some settings can reduce compatibility (`ManagementFrameProtection=2`, `SaeDisable`, etc.); `SystemdEncrypt` misconfiguration can break profile handling.
- **Study notes:** For runtime mapping, pair this file with `main.c` config-load and module-specific parsers.

## `sources/base-system/iwd/src/iwd.debug.rst`
- **Purpose:** Debugging env-var reference.
- **Important symbols/config:** `IWD_RTNL_DEBUG`, `IWD_GENL_DEBUG`, `IWD_DHCP_DEBUG` (including severity strings), `IWD_TLS_DEBUG`, `IWD_WSC_DEBUG_KEYS`.
- **Dependencies:** Logging hooks in relevant subsystems and ELL debug plumbing.
- **Integration role:** Operational troubleshooting knobs without code changes.
- **Risks:** Sensitive output exposure (e.g., WSC keys) if used in production logs.
- **Study notes:** `main.c` explicitly checks some of these env vars (`IWD_GENL_DEBUG`, `IWD_RTNL_DEBUG`).

## `sources/base-system/iwd/src/iwd.h`
- **Purpose:** Core global accessors/constants for daemon-wide singletons and notices.
- **Important symbols/config:** `IWD_MAX_PASSWORD_LEN`, `iwd_get_config/genl/rtnl`, interface/phy filter getters, developer mode getter, `iwd_notice(...)`.
- **Dependencies:** Implemented in `main.c`; consumed across modules.
- **Integration role:** Lightweight glue API for modules to access shared process state.
- **Risks:** Global singleton coupling can complicate testability and lifecycle ordering.
- **Study notes:** Notice key strings define structured log event taxonomy.

## `sources/base-system/iwd/src/iwd.network.rst`
- **Purpose:** Manpage for per-network profile files (`.open/.psk/.8021x`) and keyfile/embedded-PEM syntax.
- **Important symbols/config:** `[Settings]` autoconnect/hidden/randomization/transition disable; `[Security]` PSK + extensive EAP options; `[Network]` mDNS; `[IPv4]/[IPv6]` static config.
- **Dependencies:** Parsed via storage/settings logic; security settings feed EAP/TLS stack.
- **Integration role:** Persistent network identity + auth + per-network policy.
- **Risks:** Manual edits to encrypted `[Security]` blocks can make networks unusable; weak cert validation settings can reduce security.
- **Study notes:** Extension group syntax (`[@pem@name]`) is a key parsing special case.

## `sources/base-system/iwd/src/iwd.rst`
- **Purpose:** Top-level daemon manpage (`iwd(8)`).
- **Important symbols/config:** CLI synopsis/options pointer, environment dirs (`STATE_DIRECTORY`, `CONFIGURATION_DIRECTORY`), cross-references.
- **Dependencies:** Aligns with `main.c` argument handling and directory defaults.
- **Integration role:** Entry documentation for operators.
- **Risks:** Minimal by itself; drift risk if CLI options evolve without doc update.
- **Study notes:** Use as index; detailed behavior lives in other manpages.

## `sources/base-system/iwd/src/iwd.service.in`
- **Purpose:** systemd service unit template for iwd.
- **Important symbols/config:** `Type=dbus`, `BusName=net.connman.iwd`, capability bounding (`NET_ADMIN`, `NET_RAW`, `NET_BIND_SERVICE`), hardening flags, `ConfigurationDirectory=iwd`, `StateDirectory=iwd`.
- **Dependencies:** systemd runtime + installed `iwd-dbus.conf`.
- **Integration role:** Defines startup ordering, restart policy, sandboxing posture.
- **Risks:** Capability or sandbox tightening can break features; `LimitNPROC=1` constrains thread/process model assumptions.
- **Study notes:** `SystemdEncrypt` support in `main.c` depends on credentials wiring in service deployment.

## `sources/base-system/iwd/src/json.c`
- **Purpose:** Thin JSON parsing/iteration wrapper around strict `jsmn` with parent links.
- **Important symbols/config:** `json_contents_new/free`, `json_iter_init/parse/next`, primitive getters (`get_int/uint/boolean/null`), container/string extraction.
- **Dependencies:** bundled `shared/jsmn.h`, ELL memory/queue utilities.
- **Integration role:** Utility parser for modules needing small strict JSON handling without heavyweight deps.
- **Risks:**
  - Fixed token limit (`JSON_DEFAULT_TOKENS=60`) can reject larger JSON silently as parse failure.
  - `json_iter_parse` is object-key lookup oriented; misuse on array iterators fails.
- **Study notes:** Iterator semantics depend on token parent indexes; `json_iter_next` container skipping is subtle and worth unit tests.

## `sources/base-system/iwd/src/json.h`
- **Purpose:** Public API/types/macros for JSON iterator wrapper.
- **Important symbols/config:** `enum json_type`, `JSON_MANDATORY/OPTIONAL` vararg helpers, `json_iter_is_valid`.
- **Dependencies:** `json.c` implementation and JSMN type mapping assumptions.
- **Integration role:** Shared lightweight contract for parsing structured responses.
- **Risks:** Varargs API is easy to misuse (type/order sensitive, no compile-time checking).
- **Study notes:** Optional primitive/object retrieval pattern relies on iterator validity check, not NULL pointers.

## `sources/base-system/iwd/src/knownnetworks.c`
- **Purpose:** Persistent known-network registry: load/update/remove profiles, expose D-Bus KnownNetwork objects, track recency/frequencies.
- **Important symbols/config:** `known_networks` queue, `__network_config_parse`, `known_networks_watch_cb`, D-Bus properties/method `Forget`, frequency persistence via UUID + settings file.
- **Dependencies:** storage module, dbus module, scan frequency helpers, watchlist, band validation, module framework.
- **Integration role:** Central source of truth for remembered networks and ranking hints (hidden networks, recent frequencies, last-connected ordering).
- **Risks:**
  - Heavy reliance on filesystem watch coherence; malformed/permission-flapping files can churn add/remove.
  - UUID generation ties to file path + mtime; “forget/recreate” intentionally changes identity, which may impact consumers caching UUIDs.
  - Multiple behavior branches for hotspot vs normal profiles increase edge-case surface.
- **Study notes:** Key flows: startup directory scan -> D-Bus object registration -> live fs event reconciliation -> watchlist notifications.

## `sources/base-system/iwd/src/knownnetworks.h`
- **Purpose:** Types and APIs for known network state/config/watchers.
- **Important symbols/config:** `network_info`, `network_config`, ops vtable `network_info_ops`, transition-disable setting keys/macros, ECC-group policy enum, watch APIs.
- **Dependencies:** shared defs/security enums/scan types, implementation in `knownnetworks.c`.
- **Integration role:** Interface boundary for modules that consult or mutate known-network metadata.
- **Risks:** Vtable extensibility requires all providers (including hotspot-like variants) to keep contracts consistent.
- **Study notes:** `network_info_ops` is the abstraction seam enabling non-standard “known network” backends.

## `sources/base-system/iwd/src/main.c`
- **Purpose:** Daemon entrypoint: CLI parsing, logging/debug setup, config load, crypto capability checks, netlink/dbus/bootstrap, module lifecycle, shutdown.
- **Important symbols/config:** globals for `genl`, `rtnl`, `iwd_config`; `check_crypto`, `setup_system_key`, `dbus_ready`, signal-triggered `iwd_shutdown`.
- **Dependencies:** ELL mainloop/dbus/netlink/genl/settings, storage, module system, EAP/EAPOL config hooks.
- **Integration role:** Orchestrator for process startup ordering and clean teardown.
- **Risks:**
  - Startup fails hard on missing required kernel crypto capabilities.
  - `setup_system_key` depends on systemd credential env and correct secret provisioning.
  - Module init failure after partial startup can leave reduced functionality (though teardown paths exist).
- **Study notes:** Boot sequence is linear and explicit; good anchor file for tracing daemon lifecycle.

## `sources/base-system/iwd/src/manager.c`
- **Purpose:** nl80211 manager for discovering wiphys/interfaces, applying interface creation policy, handling async config events, and country/randomization setup.
- **Important symbols/config:** `wiphy_setup_state`, pending queue, callbacks for `NEW/DEL_WIPHY`, `NEW/DEL_INTERFACE`, default-interface fallback logic, whitelist/blacklist filters.
- **Dependencies:** nl80211 genl family, `wiphy`, `netdev`, `p2p`, config from `iwd_get_config`.
- **Integration role:** Bridges kernel wireless objects to iwd-managed netdev/p2p objects and enforces ownership strategy.
- **Risks:**
  - Complex async state machine (`pending_cmd_count`, `retry`, `aborted`) is prone to race/ordering bugs.
  - Driver quirks around interface manipulation trigger fallback behavior; mixed environments may behave inconsistently.
  - Reliance on specific kernel notification completeness (includes workaround note for dropped large events).
- **Study notes:** Understand in phases: initial dump, per-wiphy setup decision (`use_default` vs create), then ongoing event reconciliation.

## `sources/base-system/iwd/src/missing.h`
- **Purpose:** Compatibility shims for libc APIs that may be absent (`explicit_bzero`, `rawmemchr`, `reallocarray`).
- **Important symbols/config:** macro-guarded inline replacements.
- **Dependencies:** compile-time feature checks (`HAVE_*` macros).
- **Integration role:** Portability layer for older libc/toolchains.
- **Risks:** `reallocarray` fallback lacks overflow check (`nmemb * size`) unlike hardened implementations.
- **Study notes:** Security-sensitive consumers should not assume overflow-safe `reallocarray` when this fallback is active.

## `sources/base-system/iwd/src/module.c`
- **Purpose:** Runtime module framework: resolve declared dependencies, topologically sort, init in order, exit in reverse order.
- **Important symbols/config:** linker section boundaries (`__start/__stop___iwd_module*`), `module_topological_order`, `iwd_modules_init/exit`.
- **Dependencies:** descriptors emitted by `IWD_MODULE` / `IWD_MODULE_DEPENDS` macros.
- **Integration role:** Core plugin-style composition mechanism for daemon subsystems.
- **Risks:** Any bad dependency name or cycle aborts startup; errors are fatal during initialization.
- **Study notes:** This is static-link-time discovery plus runtime ordering, not dynamic loading.

## `sources/base-system/iwd/src/module.h`
- **Purpose:** Module descriptor structs and registration macros.
- **Important symbols/config:** `struct iwd_module_desc`, `struct iwd_module_depends`, `IWD_MODULE`, `IWD_MODULE_DEPENDS`.
- **Dependencies:** GCC section attributes; consumed by `module.c`.
- **Integration role:** Declarative subsystem registration interface used throughout source tree.
- **Risks:** Compiler/linker attribute behavior is platform/toolchain-sensitive; macros suppress attribute warnings.
- **Study notes:** Keep names stable: dependency matching is string-based (`self`/`target`).

