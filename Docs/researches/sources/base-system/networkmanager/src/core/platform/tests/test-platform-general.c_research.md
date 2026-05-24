# Research: sources/base-system/networkmanager/src/core/platform/tests/test-platform-general.c

Source group: `group-003973-91b83b46f64f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/core/platform/tests/test-link.c`

- **Purpose**: End-to-end and unit-style validation of `NMPlatform` link behavior on Linux, including link lifecycle, controller/port semantics, VLAN QoS maps, tunnel/wireguard detection, netns/sysctl handling, ethtool feature interactions, and regressions tied to known kernel/netlink bugs.
- **Important symbols/configuration**:
  - Constants: `LO_*`, `DEVICE_NAME` (from test harness), `PARENT_NAME`, `PORT_NAME`, VLAN/MTU defaults.
  - Helper macros/functions: `_ADD_DUMMY`, `_sysctl_assert_eq`, `_assert_*qos_mappings`, `_assert_vlan_flags`.
  - Core test helpers: `software_add()`, `test_software()`, `test_port()`, `test_software_detect()`, `_test_wireguard_change()`.
  - Registration in `_nmtstp_setup_tests()` splits non-root vs root-only coverage; many cases gated by `nmtstp_is_root_test()`, sysfs writability, kernel module availability.
- **Dependencies**:
  - NetworkManager platform internals: `nm_platform_link_*`, `nm_linux_platform_*`, netns (`nmp_netns`), ethtool ioctl helpers.
  - GLib/GObject test runtime and signal system.
  - External system tooling and kernel features: `ip`, `bridge`, `wg`, `ethtool`, `modprobe`, `/proc` and `/sys` paths, netlink behavior.
- **Integration role**:
  - Acts as the high-coverage behavioral contract for NM’s Linux platform backend.
  - Validates parity between links created via platform API vs external commands.
  - Protects against historical regressions (spurious NEWLINK/DELLINK, veth peer handling, team/bond quirks, netns/sysctl edge behavior).
- **Risks / fragility points**:
  - Environment-sensitive: root privileges, kernel version/features, module availability, sysfs/proc writability.
  - Timing/event-order sensitivity: signal count ranges, waits, occasional settle loops, race-prone paths.
  - Some tests accept kernel/version-dependent variance, which can hide subtle regressions if assumptions drift.
- **Study notes**:
  - Read this file as grouped domains: basic link ops, software link families, VLAN QoS/flags, netns/sysctl, kernel bug regressions, performance (`create-many-links`), ethtool.
  - Cross-reference `nm_platform_link_change()` and per-link-type `nm_platform_link_get_lnk_*()` APIs while reading.
  - Pay attention to comments referencing Bugzilla IDs; they explain why tolerances and unusual assertions exist.

## `sources/base-system/networkmanager/src/core/platform/tests/test-nmp-object.c`

- **Purpose**: Verifies `NMPObject`/`NMPCache` object model semantics: identity/equality, netlink-vs-udev aspect merging, visibility rules, and dedup/multi-index behavior for link and qdisc objects.
- **Important symbols/configuration**:
  - Structural sanity test: `test_obj_base()` checks object/class layout assumptions and type validity boundaries.
  - Wrapped comparators: local `nmp_object_id_equal` and `nmp_object_equal` wrappers enforce symmetry.
  - Cache verification helpers: `_assert_cache_multi_lookup_contains*`, `ops_post_check()`, `_nmp_cache_update_netlink()`.
  - Fixture data: `pl_link_2`, `pl_link_3`, qdisc fixtures (`pl_qdisc_*`), global udev device list.
- **Dependencies**:
  - `libnm-platform/nmp-object.h` cache/object APIs and dedup index.
  - `libudev` and NM udev helpers for enumerating and attaching device metadata.
  - GLib test framework and object lifetime handling.
- **Integration role**:
  - Ensures NM’s internal platform cache transitions are correct under partial information (netlink only, udev only, combined).
  - Confirms lookup and dedup semantics used by higher-level platform consumers.
- **Risks / fragility points**:
  - Behavior changes in udev availability/initialization can change visibility expectations.
  - Tight assumptions on object lifecycle and ref behavior; subtle API changes can break many assertions.
- **Study notes**:
  - Focus on transition matrix in `test_cache_link()`: add/update/remove across netlink and udev aspects.
  - `ops_post_check()` is a concise specification of expected cache op semantics.

## `sources/base-system/networkmanager/src/core/platform/tests/test-platform-general.c`

- **Purpose**: General platform utility and invariant tests: platform init, link flag string formatting bounds, deterministic IP address pretty-sort ordering, route-type classification, and generic netlink family-name lookup.
- **Important symbols/configuration**:
  - ABI/layout assertions with `G_STATIC_ASSERT` on common IP/route structs.
  - `test_nm_platform_link_flags2str()` checks max output length contract (`NM_PLATFORM_LINK_FLAGS2STR_MAX_LEN`).
  - `test_platform_ip_address_pretty_sort_cmp()` uses stable random data + fixed expected hex snapshots for sort stability (`AF_INET`, IPv6 with/without temp-address preference).
  - `test_nmp_genl_family_type_from_name()` validates known names and mutation-negative cases.
- **Dependencies**:
  - `nm-platform-utils` and `nm-linux-platform` APIs.
  - GLib sorting/test utilities.
  - Architecture assumption in sort snapshot test (`amd64` only).
- **Integration role**:
  - Guards low-level utility behavior that higher-level route/address handling depends on.
  - Detects accidental comparator or formatting changes that would alter ordering or external behavior.
- **Risks / fragility points**:
  - Snapshot-based sort test is intentionally brittle; legitimate struct-layout/algorithm changes require controlled fixture regeneration.
  - Architecture-dependent gating means reduced coverage on non-`amd64`.
- **Study notes**:
  - Treat the large expected buffers as golden outputs for comparator stability, not as business logic.
  - If comparator logic changes, regenerate expected buffers deliberately and review ordering semantics before updating fixtures.

