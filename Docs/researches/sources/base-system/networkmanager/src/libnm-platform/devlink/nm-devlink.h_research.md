# Research: sources/base-system/networkmanager/src/libnm-platform/devlink/nm-devlink.h

Source group: `group-004047-8e889f619068`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/libnm-platform/devlink/nm-devlink.c`

**Purpose**
- Implements a small devlink client wrapper for NetworkManager platform code, focused on SR-IOV eSwitch read/write operations for a specific netdev (`ifindex`).
- Translates `ifindex` -> devlink device identity (`bus_name/dev_name`) and executes generic netlink devlink commands synchronously.

**Important symbols / configuration**
- `struct _NMDevlink`: stores `NMPlatform*`, sync `nl_sock*`, resolved devlink generic-netlink family ID, and target `ifindex`.
- `nm_devlink_new(...)`: constructor; caches family ID via `nm_platform_genl_get_family_id(..., NMP_GENL_FAMILY_TYPE_DEVLINK)`.
- `nm_devlink_get_dev_identifier(...)`: resolves bus via udev property `ID_BUS`; currently hard-requires `"pci"`; uses ethtool driver info `_private_bus_info` as devlink device address.
- Netlink plumbing:
  - `devlink_alloc_msg(...)` builds generic netlink message.
  - `devlink_send_and_recv(...)` sends and loops `nl_recvmsgs` with callbacks (`ack`, `finish`, `error`, optional `valid` parser).
  - `err_cb_handler(...)` captures kernel extack text when available.
- eSwitch operations:
  - `nm_devlink_get_eswitch_params(...)` sends `DEVLINK_CMD_ESWITCH_GET`, parses `DEVLINK_ATTR_ESWITCH_*`.
  - `nm_devlink_set_eswitch_params(...)` sends `DEVLINK_CMD_ESWITCH_SET`; skips fields marked `*_PRESERVE`.

**Dependencies**
- Linux headers: `linux/devlink.h`, `linux/if.h`.
- NM platform/util layers: udev property lookup, generic-netlink family lookup, ifindex->ifname utility.
- ethtool ioctl helper: `nmp_ethtool_ioctl_get_driver_info`.
- libnl APIs/macros: `nlmsg_alloc`, `genlmsg_put`, `nl_send_auto`, `nl_recvmsgs`, `NLA_PUT_*`, `nla_parse_arr`.

**Integration role**
- Serves as libnm-platform’s devlink bridge so higher-level NM SR-IOV logic can query/set eSwitch mode without directly managing libnl message formats.
- Error text normalization into `GError` makes failures consumable by callers.

**Risks / caveats**
- PCI-only path: non-PCI devices always fail by design.
- Device identity derivation depends on ethtool private bus info; driver/kernel variations could break mapping.
- Uses synchronous socket path; potential blocking behavior if netlink responsiveness is poor.
- `nm_devlink_new` allocates but this snippet shows no corresponding free API (lifetime likely managed elsewhere).
- `nle < 0 && nle != -EAGAIN` handling loops until callback state changes; behavior depends on libnl callback flow correctness.

**Study notes**
- Verify caller ownership/lifetime contract for `NMDevlink`.
- Cross-check `_NMSriovEswitch*` enum values against kernel `DEVLINK_ATTR_ESWITCH_*` expectations.
- Trace where `genl_sock_sync` is shared/serialized to understand thread-safety assumptions.

---

### `sources/base-system/networkmanager/src/libnm-platform/devlink/nm-devlink.h`

**Purpose**
- Public interface for the libnm-platform devlink helper used to operate eSwitch settings.

**Important symbols / configuration**
- Opaque type `NMDevlink`.
- `NMDevlinkEswitchParams` struct:
  - `mode` (`_NMSriovEswitchMode`)
  - `inline_mode` (`_NMSriovEswitchInlineMode`)
  - `encap_mode` (`_NMSriovEswitchEncapMode`)
- API surface:
  - `nm_devlink_new(...)`
  - `nm_devlink_get_dev_identifier(...)`
  - `nm_devlink_get_eswitch_params(...)`
  - `nm_devlink_set_eswitch_params(...)`

**Dependencies**
- Pulls NM base type definitions from `libnm-base/nm-base.h` (for the SR-IOV enums and GLib types).
- Includes `linux/devlink.h` for kernel devlink constants/types.
- Forward-declares `struct nl_sock` and `NMPlatform`.

**Integration role**
- Defines the boundary between general platform code and devlink-specific implementation; callers use this header without touching libnl details.

**Risks / caveats**
- API exposes mutable configuration but not destruction function in this header; ownership expectations must be learned from surrounding code.
- Behavior limitations (e.g., PCI-only support) are implementation-driven and not obvious from function names alone.

**Study notes**
- Locate call sites to see how `PRESERVE` values are constructed and when set/get is invoked.
- Check whether a companion cleanup API exists in another header or if allocation is intentionally short-lived.

