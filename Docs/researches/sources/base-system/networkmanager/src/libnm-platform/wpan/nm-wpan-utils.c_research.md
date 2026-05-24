# Research: sources/base-system/networkmanager/src/libnm-platform/wpan/nm-wpan-utils.c

Source group: `group-004050-6d7b986ad05f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-platform/wpan/nm-wpan-utils.c`

**Purpose**
- Implements a small GObject wrapper (`NMWpanUtils`) around Linux `nl802154` generic netlink operations for a specific WPAN interface (`ifindex`).
- Provides read/write helpers for PAN ID, short address, and channel settings.

**Important symbols / configuration**
- `struct NMWpanUtils`: stores `nl_sock`, `ifindex`, and resolved `genl_family_id`.
- `_nl802154_alloc_msg()` / `nl802154_alloc_msg()`: build netlink messages with `NL802154_ATTR_IFINDEX`.
- `nl802154_send_and_recv()`: synchronous send/receive loop using callbacks:
  - `ack_handler`, `finish_handler`, `error_handler` set a shared `done` state.
- `nl802154_get_interface_handler()`: parses `NL802154_ATTR_PAN_ID` and `NL802154_ATTR_SHORT_ADDR` with `nla_policy`.
- Public API implementations:
  - `nm_wpan_utils_get_pan_id()`, `nm_wpan_utils_set_pan_id()`
  - `nm_wpan_utils_get_short_addr()`, `nm_wpan_utils_set_short_addr()`
  - `nm_wpan_utils_set_channel()`
- Endianness explicitly handled (`htole16`, `le16toh`) for 16-bit WPAN attributes.
- Constructor `nm_wpan_utils_new(...)` validates `ifindex`, `genl` socket, and `genl_family_id`.

**Dependencies**
- GLib/GObject type system and runtime checks (`g_return_val_if_fail`, `G_DEFINE_TYPE`).
- libnl APIs (`nlmsg_alloc`, `genlmsg_put`, `nl_send_auto`, `nl_recvmsgs`, `nla_parse_arr`, `NLA_PUT_*`).
- Linux `nl802154` attribute/command constants via included platform netlink headers.
- NetworkManager platform/logging helpers (`nm_strerror`, `_LOGW`, `nmp_utils_if_indextoname`).

**Integration role**
- Acts as a low-level WPAN control utility inside `libnm-platform`, likely used by higher platform/device layers that need to configure IEEE 802.15.4 interface properties through kernel netlink.

**Risks / caveats**
- Getter path ignores transport errors: `nl802154_get_interface()` does not propagate failure; callers may get zeroed defaults (`0`) indistinguishable from real values.
- `check_scan` argument in constructor is currently unused, suggesting API drift or planned behavior not implemented here.
- Uses synchronous receive loop; depends on socket/callback behavior and may block until callback completion.
- Setter APIs return only boolean success, losing detailed error cause.

**Study notes**
- Trace callers of `nm_wpan_utils_new()` and getters to see whether zero-default ambiguity is handled elsewhere.
- Compare with other `libnm-platform` utility modules for error propagation conventions.
- Verify lifecycle/ownership of `struct nl_sock *genl` (not ref-counted/freed here).

---

## `sources/base-system/networkmanager/src/libnm-platform/wpan/nm-wpan-utils.h`

**Purpose**
- Declares `NMWpanUtils` opaque type and public WPAN utility API for PAN ID, short address, and channel operations.

**Important symbols / configuration**
- GType/macros:
  - `NM_TYPE_WPAN_UTILS`
  - cast/type-check helpers (`NM_WPAN_UTILS`, `NM_IS_WPAN_UTILS`, etc.).
- Constructor:
  - `nm_wpan_utils_new(struct nl_sock *genl, guint16 genl_family_id, int ifindex, gboolean check_scan)`
- Public operations:
  - `nm_wpan_utils_get_pan_id`, `nm_wpan_utils_set_pan_id`
  - `nm_wpan_utils_get_short_addr`, `nm_wpan_utils_set_short_addr`
  - `nm_wpan_utils_set_channel`

**Dependencies**
- Includes `libnm-platform/nm-netlink.h` for netlink-related types/constants.
- Relies on GLib type system (`GType`, gboolean/guint types).

**Integration role**
- Defines the stable interface consumed by other NetworkManager platform components for WPAN netlink configuration.

**Risks / caveats**
- Header exposes `check_scan` parameter without documenting behavior; in current implementation it is unused.
- Getter signatures do not expose error channel, so consumers must tolerate possibly defaulted values.

**Study notes**
- Check adjacent WPAN modules for expected semantics of `check_scan` and any higher-level validation around getter return values.


