# Research: sources/base-system/networkmanager/src/libnm-base/nm-ethtool-utils-base.h

Source group: `group-003998-210f11a2f417`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/libnm-base/README.md`
- **Purpose:** Defines `libnm-base` as a low-level static helper library for NetworkManager-specific (not general-purpose) code.
- **Important symbols/config:** Architectural statement: intended below most NM-specific code; static linkage expected.
- **Dependencies:** `glib`, `libnm-std-aux`, `libnm-glib-aux`.
- **Integration role:** Shared foundational utility layer that other NM components can link without extra shared-library runtime coupling.
- **Risks:** Boundary drift with `libnm-glib-aux` could blur responsibility and duplicate helpers.
- **Study notes:** Treat this README as the contract for layering decisions.

### `sources/base-system/networkmanager/src/libnm-base/meson.build`
- **Purpose:** Builds static library `nm-base`.
- **Important symbols/config:** `static_library('nm-base')`; sources: `nm-base.c`, `nm-ethtool-base.c`, `nm-net-aux.c`, `nm-priv-helper-utils.c`; includes `src_inc`, `top_inc`; depends on `glib_dep`.
- **Dependencies:** GLib plus headers from top/src include roots.
- **Integration role:** Single build unit that packages low-level helpers for consumers.
- **Risks:** Source list is manual; adding new helper files requires explicit Meson update.
- **Study notes:** Useful checkpoint to enumerate what is considered “core base” in this submodule.

### `sources/base-system/networkmanager/src/libnm-base/nm-base.c`
- **Purpose:** Implements core small helpers: crypto error quark, DHCP IAID hex conversion, InfiniBand child interface naming.
- **Important symbols/config:** `_nm_crypto_error_quark`; `nm_dhcp_iaid_to_hexstr`; `nm_dhcp_iaid_from_hexstr`; `nm_net_devname_infiniband`.
- **Dependencies:** Endianness helpers (`htobe32/be32toh`), NM utility conversion/validation APIs, GLib assertions and string formatting.
- **Integration role:** Canonical formatting/parsing logic reused by higher-level configuration and device code.
- **Risks:** IAID parsing requires strict format assumptions; interface-name truncation intentionally mirrors kernel behavior and can hide collisions.
- **Study notes:** Validate callers handle `FALSE/NULL` returns; truncation semantics are intentional, not a bug.

### `sources/base-system/networkmanager/src/libnm-base/nm-base.h`
- **Purpose:** Central low-level constants, enums, macros, and lightweight helpers shared across NM base layers.
- **Important symbols/config:**  
  - Huge `NMEthtoolID` taxonomy and type classifiers (`nm_ethtool_id_is_*`).
  - Mirror enums for wake-on-lan, Wi-Fi capabilities/modes, VLAN/SR-IOV settings.
  - `NMIPConfigSource` priority/source mapping with RTPROT reserved range.
  - Bridge defaults/min/max constants.
  - Crypto error numeric mirror and quark declaration.
  - DHCP IAID and InfiniBand helper prototypes.
- **Dependencies:** GLib types/macros; expects consistency with libnm public enums and kernel/devlink values.
- **Integration role:** ABI-like internal schema ensuring consistent numeric semantics between modules.
- **Risks:** “Mirrors libnm/kernel” values are brittle; any divergence can break serialization, D-Bus/API interpretation, or netlink behavior.
- **Study notes:** Treat numeric values as protocol contracts; avoid reordering/changing enum values.

### `sources/base-system/networkmanager/src/libnm-base/nm-config-base.h`
- **Purpose:** Declares string constants for NetworkManager keyfile groups/keys and prefixes.
- **Important symbols/config:** Group names (`main`, `logging`, `connectivity`, `global-dns`, etc.), key names (`dns`, `plugins`, `managed`, `wifi.backend`, etc.), internal prefixes (`.intern.`, `.was.`, `.set.`), list separator `,`.
- **Dependencies:** Compile-time string macro usage by config parsing/writing logic elsewhere.
- **Integration role:** Canonical vocabulary for NM config files to avoid string duplication.
- **Risks:** Typo or mismatch here silently breaks parsing/serialization interoperability.
- **Study notes:** Any new config option should be added here first to maintain single source of truth.

### `sources/base-system/networkmanager/src/libnm-base/nm-ethtool-base.c`
- **Purpose:** Implements ethtool option metadata registry and lookup/type mapping.
- **Important symbols/config:**  
  - `nm_ethtool_data[]`: ID-indexed table of `{optname,id}`.
  - `_by_name[]`: optname-sorted ID index for binary search.
  - `_ASSERT_data()`: runtime structural/sort/integrity assertions.
  - `nm_ethtool_data_get_by_optname`, `nm_ethtool_id_to_type`, `nm_ethtool_id_get_variant_type`.
- **Dependencies:** `nm-ethtool-base.h`, `nm-ethtool-utils-base.h`, NM array/bsearch/assert helpers, GLib `GVariantType`.
- **Integration role:** Core translation layer between human-readable config keys and typed ethtool IDs.
- **Risks:** Registry maintenance is manual in multiple places (`enum`, optname macros, data table, sorted index); high risk of drift.
- **Study notes:** When adding/removing ethtool knobs, update all tables and keep sort order strict.

### `sources/base-system/networkmanager/src/libnm-base/nm-ethtool-base.h`
- **Purpose:** Public internal interface for ethtool metadata lookup and typing.
- **Important symbols/config:** `NMEthtoolData`, `nm_ethtool_data[]`, lookup APIs, inline `nm_ethtool_id_get_by_name`.
- **Dependencies:** `libnm-base/nm-base.h` for ID/type enums.
- **Integration role:** Lightweight access point for consumers that need ethtool ID/name/type conversions.
- **Risks:** Consumers may assume total coverage; unknown names map to `NM_ETHTOOL_ID_UNKNOWN`.
- **Study notes:** Prefer API lookup over hardcoded name/id assumptions in callers.

### `sources/base-system/networkmanager/src/libnm-base/nm-ethtool-utils-base.h`
- **Purpose:** Defines string constants (`NM_ETHTOOL_OPTNAME_*`) for ethtool options.
- **Important symbols/config:** Large macro set grouped by feature/coalesce/ring/pause/channels/fec/eee.
- **Dependencies:** Shared by ethtool mapping logic and likely parsers/serializers.
- **Integration role:** Canonical option-name namespace consumed by mapping tables in `nm-ethtool-base.c`.
- **Risks:** Any rename breaks backward compatibility with config interfaces expecting these exact strings.
- **Study notes:** This header is effectively part of externalized config surface; changes need compatibility review.

### `sources/base-system/networkmanager/src/libnm-base/nm-net-aux.c`
- **Purpose:** Route/netlink auxiliary conversion helpers for route type names and values.
- **Important symbols/config:**  
  - Static asserts mapping `FR_ACT_*` to `RTN_*`.
  - `nm_net_aux_rtnl_rtntype_a2n` string-to-int lookup table (with numeric fallback parse).
  - `nm_net_aux_rtnl_rtntype_n2a` int-to-string mapping.
- **Dependencies:** Linux headers (`rtnetlink.h`, `fib_rules.h`), NM string-table macros, numeric parse utility.
- **Integration role:** Normalizes route type representation across parser/output paths, aligned with iproute2 naming.
- **Risks:** Kernel constant changes or naming mismatches could desync behavior; unknown numeric values return `NULL`.
- **Study notes:** Compare against iproute2 when updating supported symbols.

### `sources/base-system/networkmanager/src/libnm-base/nm-net-aux.h`
- **Purpose:** Declares net route-type conversion APIs and helper macro for printable fallback.
- **Important symbols/config:** `nm_net_aux_rtnl_rtntype_n2a_maybe_buf(v, buf)` macro returns known name or numeric string.
- **Dependencies:** Requires caller-provided buffer and NM formatting helper (`nm_sprintf_buf`).
- **Integration role:** Convenience for logging/serialization paths that need robust printable values.
- **Risks:** Macro only initializes `buf` on fallback path; callers must not assume buffer is always touched.
- **Study notes:** Use macro comment as behavioral contract; avoid reading `buf` unless fallback occurred.

### `sources/base-system/networkmanager/src/libnm-base/nm-priv-helper-utils.c`
- **Purpose:** Opens privileged helper file descriptors, currently for OVSDB UNIX socket.
- **Important symbols/config:** `nm_priv_helper_utils_open_fd`; switch on `NMPrivHelperGetFDType`; socket path via `NM_OVSDB_SOCKET`; negative errno-style returns with `GError`.
- **Dependencies:** UNIX sockets (`sys/socket.h`, `sys/un.h`), NM I/O helpers (`nm_io_sockaddr_un_set`), GLib error APIs.
- **Integration role:** Backend utility likely used by privileged helper/D-Bus service to hand out connected FDs.
- **Risks:** Runtime dependency on Open vSwitch socket existence/permissions; failures propagate as negative errno and `GError`.
- **Study notes:** Caller must handle both return code and optional `GError`; only one FD type implemented.

### `sources/base-system/networkmanager/src/libnm-base/nm-priv-helper-utils.h`
- **Purpose:** Declares D-Bus identifiers, OVSDB socket path macro, FD type enum, and open-FD API.
- **Important symbols/config:**  
  - D-Bus names: `org.freedesktop.nm_priv_helper`.
  - `NM_OVSDB_SOCKET` = `RUNSTATEDIR "/openvswitch/db.sock"`.
  - `NMPrivHelperGetFDType` with `OVSDB_SOCKET`.
- **Dependencies:** Build-time `RUNSTATEDIR` define from build system.
- **Integration role:** Shared contract between helper service/client sides for FD acquisition intent.
- **Risks:** D-Bus/interface string changes are compatibility-sensitive; path depends on distro/runtime layout.
- **Study notes:** Verify `RUNSTATEDIR` and OVS installation conventions in target deployment.

