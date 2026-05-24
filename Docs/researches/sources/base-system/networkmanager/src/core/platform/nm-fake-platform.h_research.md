# Research: sources/base-system/networkmanager/src/core/platform/nm-fake-platform.h

Source group: `group-003971-b912f578a475`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/core/platform/nm-fake-platform.c`

- **Purpose**
  - Implements `NMFakePlatform`, a test/dummy `NMPlatform` backend that emulates link/IP/route/sysctl behavior in-memory via `NMPCache`, instead of touching real kernel netlink/sysfs/procfs.
  - Provides deterministic platform behavior for core NetworkManager logic and tests.

- **Important symbols/configuration**
  - `NMFakePlatformLink`: per-ifindex state (`obj`, optional `udi`, synthetic IPv6 LL address).
  - `NMFakePlatformPrivate`: `options` hash (fake sysctl values) + `links` array (index maps to `ifindex-1`).
  - `nm_fake_platform_setup()`: creates global platform instance and seeds `lo`, `eth0`, `eth1`, `eth2`.
  - `nm_fake_platform_class_init()`: wires many `NMPlatformClass` vfuncs (link ops, IP ops, route ops, wifi/mesh stubs, infiniband ops, sysctl get/set).
  - `ASSERT_SYSCTL_ARGS`: guards fake sysctl API usage; enforces absolute `/proc/sys` or `/sys` paths for this backend.
  - `link_add_prepare()` + `link_changed()`: central invariants/signaling path; recomputes `connected`, updates cache, emits events, auto-manages synthetic IPv6 LL address add/remove.
  - `ip_route_add()`: only supports replace semantics (`NMP_NLM_FLAG_REPLACE`) and simulates gateway reachability checks before route install.

- **Dependencies**
  - GLib/GObject (`GHashTable`, `GArray`, type system, assertions, memory helpers).
  - NetworkManager platform internals: `nm-platform-private.h`, `nm-platform-utils.h`, `nmp-object.h`, cache iteration/update/remove APIs, route/address compare helpers.
  - Linux/net headers for flags/types (`linux/if.h`, `linux/rtnetlink.h`, AF_INET/AF_INET6, ICMPv6).

- **Integration role**
  - Acts as a drop-in `NMPlatform` implementation through vfunc overrides, so higher-level code can run unchanged while platform effects are represented as cache objects/signals.
  - Emulates side effects expected by platform consumers (link lifecycle, sysctl bridge knobs, auto LL IPv6, route/address add/delete signaling).

- **Risks / caveats**
  - Many capabilities are stubs or simplified (`wifi_get_*`, mesh setters, `link_vlan_change`), so tests relying on real behavior may get false confidence.
  - Route handling intentionally limited to replace path; unsupported netlink flag combinations will assert.
  - Potential code-level issues worth verifying:
    - In `link_add()` veth branch, assertion and object-ref update appear to use `cache_op`/`device` instead of `cache_op_veth`/`device_veth`.
    - `link_add_one()` ignores its `link_type` argument and hardcodes `NM_LINK_TYPE_VLAN` in `link_add_pre()`.
  - Heavy use of `g_assert` means misuse often aborts instead of returning recoverable errors.

- **Study notes**
  - Trace core mutation pattern: clone/prepare -> `nmp_cache_update_*` -> `nm_platform_cache_update_emit_signal`.
  - Understand fake link index model (`links` array position == `ifindex-1`) to reason about lifetime and lookups.
  - Compare behavior against real Linux backend (`NMLinuxPlatform`) when validating test realism.

---

## `sources/base-system/networkmanager/src/core/platform/nm-fake-platform.h`

- **Purpose**
  - Public declaration surface for fake platform type and setup entrypoint.

- **Important symbols/configuration**
  - GType macros: `NM_TYPE_FAKE_PLATFORM`, cast/type-check helpers.
  - Forward declarations: `NMFakePlatform`, `NMFakePlatformClass`.
  - API:
    - `GType nm_fake_platform_get_type(void);`
    - `void nm_fake_platform_setup(void);`

- **Dependencies**
  - Includes `libnm-platform/nm-platform.h` to inherit `NMPlatform` contract.

- **Integration role**
  - Enables construction and registration of the fake backend where tests/core init want a platform implementation without real kernel interaction.

- **Risks / caveats**
  - Minimal API: lifecycle/configuration is mostly hidden in `.c`; callers have limited knobs beyond `nm_fake_platform_setup()`.

- **Study notes**
  - This header is intentionally thin; most behavioral understanding must come from `.c` vfunc overrides and cache/signaling flows.

