# Research: sources/base-system/networkmanager/src/libnm-platform/nmp-object.h

Source group: `group-004046-cab15fbe90d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/libnm-platform/nmp-object.c`
- **Purpose:** Core implementation of `NMPObject` lifecycle, identity, hashing/comparison, stringification, and `NMPCache` update logic for platform objects (links, addresses, routes, qdisc/tfilter, routing rules, WireGuard, MPTCP).
- **Important symbols/config:**
  - `NMPCache` with one `NMDedupMultiIndex` plus multiple logical index types (`NMPCacheIdType`).
  - `_idx_obj_part()` defines partition/equality/hash behavior per cache index type (`OBJECT_TYPE`, `LINK_BY_IFNAME`, `DEFAULT_ROUTES`, `OBJECT_BY_IFINDEX`, `ROUTES_BY_WEAK_ID`, `OBJECT_BY_ADDR_FAMILY`).
  - `_nmp_classes[]` is the per-object-type vtable registry (`hash/cmp/copy/dispose/is_alive/is_visible/to_string`).
  - Netlink/udev merge paths: `_nmp_object_fixup_link_udev_fields()`, `_nmp_object_fixup_link_controller_connected()`.
  - Route-special handling: `nmp_cache_update_netlink_route()` with `NLM_F_REPLACE|CREATE|APPEND` semantics and `out_resync_required`.
- **Dependencies:** heavy reliance on `nm-dedup-multi` infra, `nm-platform-*` comparators/hashers/stringifiers, Linux rtnetlink/if flags, `libudev`, ethtool ioctl helper, GLib memory/ref tooling.
- **Integration role:** Acts as the data model + cache coherence layer between raw kernel/udev events and higher NM platform consumers. It normalizes object identity, ordering, visibility/aliveness, and emits cache operation outcomes (`ADDED/UPDATED/REMOVED/UNCHANGED`) used by signal flow.
- **Risks/hotspots:**
  - Pointer-based identity for some types (e.g., VLAN/WireGuard object ID modes, udev pointer ordering) can be non-stable across runs and fragile for deterministic ordering.
  - Const contract is intentionally bent in copy/clone paths for link internals (`udev_device_ref/unref`).
  - Complex route replace logic may force expensive resyncs; correctness depends on weak-ID index behavior.
  - Manual deep-copy/cleanup for WireGuard peers/allowed IP buffers is sensitive to pointer fixups.
- **Study notes:** Start with `nmp_cache_update_netlink()` and `_idxcache_update()` control flow, then map each object type in `_nmp_classes[]`; these two areas explain most behavior and edge cases.

---

### `sources/base-system/networkmanager/src/libnm-platform/nmp-object.h`
- **Purpose:** Public/internal API and type definitions for `NMPObject`, `NMPCache`, lookups, object casting/refcount helpers, and cache update/query operations.
- **Important symbols/config:**
  - `NMSockAddrUnion`, `NMPTimespec64`, `NMPWireGuardPeer`, `NMPWireGuardAllowedIP`.
  - `NMPClass` vtable contract (object-level and platform-object-level callbacks).
  - `NMPCacheIdType` taxonomy and intended semantics of each index.
  - `struct _NMPObject` union overlay: `NMPlatformObject` plus per-type extended storage (`_link`, `_ip4_route`, `_lnk_wireguard`, etc.).
  - Inline safety/casting helpers: `NMP_OBJECT_GET_TYPE`, `NMP_OBJECT_CAST_*`, `nmp_object_ref/unref`, iterator macros.
- **Dependencies:** `nm-obj.h`, `nm-dedup-multi.h`, `nm-platform.h`, Linux socket/net headers, GLib types/macros.
- **Integration role:** Contract layer used by platform cache management and higher NM platform code; exposes lookup builders (`nmp_lookup_init_*`) and update/remove APIs used during event ingestion/sync.
- **Risks/hotspots:**
  - Union overlay/casting requires strict object-type correctness; misuse can silently corrupt interpretation.
  - Stack-init objects (`NM_OBJ_REF_COUNT_STACKINIT`) are intentionally special; accidental ref/unref misuse is dangerous.
  - Cache dirty tracking is only on main `OBJECT_TYPE` index; callers using alternate indexes must re-resolve main entries.
- **Study notes:** Read `NMPCacheIdType` comments and `NMPClass` callback fields carefully; they are the conceptual key for understanding `nmp-object.c`.

---

### `sources/base-system/networkmanager/src/libnm-platform/nmp-plobj.c`
- **Purpose:** Implements IPv4/IPv6 platform-address hashing, comparison modes, pretty sorting, matching filters, lifetime formatting, and string conversion utilities.
- **Important symbols/config:**
  - Comparison granularity via `NMPlatformIPAddressCmpType` (`ID`, `SEMANTICALLY`, `FULL`).
  - IPv4 ID comparison includes peer-network semantics; IPv6 ID ignores prefix length.
  - Semantic comparison intentionally narrows flag checks to NM-managed meaning (`IFA_F_MANAGETEMPADDR` for IPv6, expiry semantics).
  - `nm_platform_ip*_address_to_string()` include lifetime/preferred/flags/source/broadcast/peer details.
  - `nm_platform_vtable_address` provides AF-specific function table dispatch.
- **Dependencies:** `nm-time-utils`, `nm-platform-utils`, Linux `if_addr` flags, inet conversion helpers, lifetime helper functions (`nmp_utils_lifetime_*`).
- **Integration role:** Canonical address equality/hash/string policy used by cache/object layers and synchronization logic; ensures kernel noise vs NM-intent can be distinguished (especially semantic mode).
- **Risks/hotspots:**
  - Subtle behavioral differences among `ID/SEMANTICALLY/FULL` can cause unexpected dedup/sync behavior if wrong mode is chosen.
  - Lifetime math depends on monotonic timestamp conventions; bad timestamps can skew ordering/comparison.
  - IPv4 broadcast/peer defaults are nuanced and easy to misconfigure.
- **Study notes:** Compare `nm_platform_ip4_address_cmp()` and `nm_platform_ip6_address_cmp()` side by side; the semantic vs full split is critical for higher-layer reconciliation logic.

---

### `sources/base-system/networkmanager/src/libnm-platform/nmp-plobj.h`
- **Purpose:** Declares aligned base platform object/address structs, address compare/hash/string APIs, match flags, and address vtable metadata.
- **Important symbols/config:**
  - `_NMPlatformObject_Align` and `_nm_alignas(NMPlatformObject)` enforce consistent alignment for union/casting safety.
  - Common address fields macro (`__NMPlatformIPAddress_COMMON`) defines timestamp/lifetime/preferred/IFA flags and meta bits (`a_force_commit`, `use_ip4_broadcast_address`).
  - `NMPlatformIP4Address` vs `NMPlatformIP6Address` field differences (peer/broadcast/label/ACD flags).
  - `NMPlatformMatchFlags` is strictly inclusive partition-based filtering.
  - Inline helpers: `nm_platform_ip4_broadcast_address_from_addr()`, `nm_platform_ip_address_get_peer_address()`, `nm_platform_ip4_address_is_link_local()`.
- **Dependencies:** `nm-base.h`, `nmp-base.h`, shared IP utility macros/types.
- **Integration role:** Data-structure ABI and API boundary consumed by `nmp-plobj.c`, `nmp-object.c`, and broader NM platform stack; defines what constitutes address identity and configurable metadata.
- **Risks/hotspots:**
  - Bitfield/packing/alignment assumptions are delicate for cross-arch correctness.
  - Comments indicate intentional semantic defaults (`lifetime==0` treated as permanent); misuse can produce unexpected persistence behavior.
  - Match flags are inclusive; callers expecting exclusive filters may over-match.
- **Study notes:** Treat the struct comments as normative behavior docs; they encode lifecycle/semantic rules that comparison and sync code rely on.

