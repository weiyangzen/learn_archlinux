# Research: sources/base-system/iproute2/include/uapi/linux/netfilter/ipset/ip_set.h

Source group: `group-003331-5d615175d950`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/include/uapi/linux/netfilter/ipset/ip_set.h`

### Purpose
Defines the userspace-kernel UAPI contract for `ipset` over netlink and legacy socket ops: protocol versions, command IDs, attribute IDs, flags, error codes, and request structs.

### Important symbols and configuration
- Protocol/version bounds:
  - `IPSET_PROTOCOL = 7`
  - `IPSET_PROTOCOL_MIN = 6`
- String/comment limits:
  - `IPSET_MAXNAMELEN = 32` (includes NUL)
  - `IPSET_MAX_COMMENT_SIZE = 255`
- Command space (`enum ipset_cmd`):
  - Netlink-visible ops like `CREATE/DESTROY/ADD/DEL/TEST/LIST/...`
  - Userspace-only commands (`RESTORE/HELP/VERSION/QUIT`) and `COMMIT`
- Attribute namespaces:
  - Command-level attrs (`IPSET_ATTR_*`, max via `IPSET_ATTR_CMD_MAX`)
  - CADT/create attrs (`IPSET_ATTR_*`, max via `IPSET_ATTR_CREATE_MAX`)
  - ADT attrs (`IPSET_ATTR_ADT_MAX`)
  - IP address nested attrs (`IPSET_ATTR_IPADDR_IPV4/IPV6`)
- Error codes:
  - Common base starts at `IPSET_ERR_PRIVATE = 4096`
  - Type-specific reserved base `IPSET_ERR_TYPE_SPECIFIC = 4352`
- Flag bitfields:
  - Command/match flags (`enum ipset_cmd_flags`, lower half)
  - CADT flags (`enum ipset_cadt_flags`, upper half)
  - Create flags (`enum ipset_create_flags`)
- Set identity and dimensionality:
  - `typedef __u16 ip_set_id_t`, `IPSET_INVALID_ID = 65535`
  - `enum ip_set_dim` with compatibility note: changing max dimension requires new iptables match/target revision
- Compatibility/data structs:
  - `struct ip_set_counter_match0` (legacy)
  - `struct ip_set_counter_match` (`__aligned_u64 value`)
- Legacy socket interface:
  - `SO_IP_SET = 83`
  - request structs `ip_set_req_get_set`, `ip_set_req_get_set_family`, `ip_set_req_version`
  - op codes like `IP_SET_OP_GET_BYNAME`, `...BYINDEX`, `...GET_FNAME`, `...VERSION`

### Dependencies
- Direct include: `<linux/types.h>` for fixed-width kernel UAPI types (`__u8`, `__u16`, `__u64`, `__aligned_u64`).
- Consumed by userspace tools (`ipset`, iptables integrations) and kernel netfilter/ipset implementation that must interpret these constants identically.

### Integration role
- Serves as the ABI boundary between userspace and kernel for ipset management and membership operations.
- Coordinates multiple interfaces:
  - Netlink command/attribute protocol
  - iptables/ip6tables match/target option flags
  - Older `setsockopt`-style request path via `SO_IP_SET`

### Risks and sharp edges
- ABI sensitivity: renumbering enums, changing struct layout/alignment, or altering max constants can break userspace/kernel interoperability.
- Overloaded attribute aliases (`IPSET_ATTR_SETNAME2 = IPSET_ATTR_TYPENAME`, etc.) are intentional but easy to misread in tooling/parsers.
- Bitfield partitioning (cmd vs CADT halves) can cause subtle bugs if flags are mixed incorrectly.
- `ip_set_id_t` is 16-bit; max set count scaling requires coordinated UAPI changes (noted in comments).
- Compatibility fields/revisions imply legacy clients exist; cleanup/refactors must preserve backward behavior.

### Study notes
- Treat this file as authoritative numeric protocol definition; verify any parser/serializer against these exact IDs.
- When reviewing related code, track three axes separately: command enum, attribute namespace, and flag namespace.
- For debugging failures, map kernel/userspace errors to `enum ipset_errno` first; many runtime issues reduce to attribute mismatch or unsupported revision/protocol.

