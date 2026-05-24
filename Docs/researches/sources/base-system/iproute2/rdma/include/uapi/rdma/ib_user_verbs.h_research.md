# Research: sources/base-system/iproute2/rdma/include/uapi/rdma/ib_user_verbs.h

Source group: `group-003354-697030971b17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/rdma/include/uapi/rdma/ib_user_sa.h`
**Purpose**
- Defines UAPI data structures for RDMA Subnet Administration (SA) path/service records used by userspace-kernel interfaces.

**Important symbols/configuration**
- Path-use flags: `IB_PATH_GMP`, `IB_PATH_PRIMARY`, `IB_PATH_ALTERNATE`, `IB_PATH_OUTBOUND`, `IB_PATH_INBOUND`, `IB_PATH_INBOUND_REVERSE`, `IB_PATH_BIDIRECTIONAL`.
- `struct ib_path_rec_data`: generic packed path-record payload (`path_rec[16]`) plus flags.
- `struct ib_user_path_rec`: explicit SA path fields (DGID/SGID, LIDs, flow label, MTU/rate/lifetime selectors).
- `struct ib_user_service_rec`: SA service entry (ID, GID, PKey, lease, key/name, typed data arrays).

**Dependencies**
- `linux/types.h` for fixed-width and endian-tagged types (`__be16`, `__be32`, `__be64`).

**Integration role**
- Reused by CM/query interfaces (notably in `rdma_user_cm.h`) to return resolved path and service data in stable UAPI form.

**Risks**
- Endianness mix (big-endian network fields vs host fields) can be mishandled.
- `reserved` fields must stay untouched for ABI forward compatibility.
- `path_rec[16]` is opaque-ish; consumers must align interpretation with kernel/IBTA format.

**Study notes**
- Track which fields are selector/value pairs (`mtu_selector` + `mtu`, etc.).
- Cross-check with callers that expose/consume `ib_path_rec_data` and `ib_user_service_rec` in query responses.

---

## `sources/base-system/iproute2/rdma/include/uapi/rdma/ib_user_verbs.h`
**Purpose**
- Core RDMA userspace verbs UAPI contract: command IDs, request/response wire structs, capability flags, and extended command formats.

**Important symbols/configuration**
- ABI gates: `IB_USER_VERBS_ABI_VERSION` (`6`), `IB_USER_VERBS_CMD_THRESHOLD` (`50`), extended-command flag `IB_USER_VERBS_CMD_FLAG_EXTENDED`.
- Command enums:
- Base write commands (`IB_USER_VERBS_CMD_*`) covering context, PD/MR/MW, CQ/QP/SRQ lifecycle, posting WQEs, multicast, XRCD/XSRQ, etc.
- Extended commands (`IB_USER_VERBS_EX_CMD_*`) for flow steering, WQ/RWQ indirection, CQ/QP/device extensions.
- Command framing:
- `struct ib_uverbs_cmd_hdr` (`command`, `in_words`, `out_words`).
- `struct ib_uverbs_ex_cmd_hdr` provider in/out words and response pointer.
- Large request/response families:
- Device/port query (`ib_uverbs_query_device_resp`, `ib_uverbs_ex_query_device_resp`).
- Memory registration and re-registration (`reg_mr`, `rereg_mr`, `alloc_mw`).
- CQ/QP/SRQ/WQ and RWQ indirection create/modify/destroy structs.
- Work completion and WQE layouts (`ib_uverbs_wc`, `ib_uverbs_send_wr`, `ib_uverbs_recv_wr`).
- Flow steering specs (`ib_uverbs_flow_spec_*`) and `ib_uverbs_flow_attr`.
- Capability flags:
- Device caps (`enum ib_uverbs_device_cap_flags`), raw packet caps, ODP caps, RSS/TM/CQ moderation caps.
- Explicit ABI-layout rules in comments: no pointers in UAPI structs, 8-byte padding discipline for 32/64-bit compatibility.

**Dependencies**
- `linux/types.h` only; all ABI types are fixed-width and aligned (`__aligned_u64`).

**Integration role**
- Primary ioctl/write-style ABI surface for userspace RDMA stacks to operate HCAs.
- Shared foundational type source for CM (`rdma_user_cm.h` includes this for AH/QP-related attributes).

**Risks**
- ABI fragility: enum renumbering, struct field reordering, or padding changes can break old userspace.
- Variable-length tails (`[]`/`[0]`) require exact sizing via `in_words/out_words` and command-specific counts.
- Many reserved/comp_mask fields: ignoring versioned masks can cause kernel/userspace feature mismatch.
- Endianness-sensitive fields (`__be*`) intermixed with host fields increase parsing error risk.

**Study notes**
- Build a map of command ID -> request struct -> response struct for quick auditing.
- Treat `comp_mask` as feature negotiation; verify each extended struct’s forward-compat behavior.
- Review opcode/cap enums against kernel-side validation paths when tracing failures.

---

## `sources/base-system/iproute2/rdma/include/uapi/rdma/rdma_netlink.h`
**Purpose**
- Defines RDMA netlink protocol families, opcodes, multicast groups, and attribute IDs for IWPM, local service (LS), and `RDMA_NLDEV` management/telemetry.

**Important symbols/configuration**
- Netlink type packing helpers: `RDMA_NL_GET_CLIENT`, `RDMA_NL_GET_OP`, `RDMA_NL_GET_TYPE`.
- Client/group namespaces: `RDMA_NL_IWCM`, `RDMA_NL_LS`, `RDMA_NL_NLDEV`; groups like `RDMA_NL_GROUP_NOTIFY`.
- IWPM ABI versions: `IWPM_UABI_VERSION_MIN` (`3`), `IWPM_UABI_VERSION` (`4`); IWPM opcodes/attrs for mapping lifecycle.
- LS protocol:
- Ops (`RESOLVE`, `SET_TIMEOUT`, `IP_RESOLVE`), flags (`RDMA_NL_LS_F_ERR`), path-use modes.
- LS headers (`rdma_ls_resolve_header`, `rdma_ls_ip_resolve_header`) and LS attribute taxonomy (`LS_NLA_TYPE_*`).
- `RDMA_NLDEV`:
- Command set (`RDMA_NLDEV_CMD_*`) for device/port/resource dump/set, counters, monitor, FRMR pools, raw resource views.
- Extensive attribute enum (`rdma_nldev_attr`) encoding typed payload contracts (u8/u32/u64/string/nested/binary).
- Related enums for counter mode/mask, device type, name assignment type, notify event types.

**Dependencies**
- `linux/types.h`; uses netlink attribute flag macros (`NLA_F_*`) assumed available in kernel UAPI context.

**Integration role**
- Management/control-plane ABI used by tooling (e.g., rdma/iproute2-style utilities) for discovery, stats, resource inspection, and notifications.

**Risks**
- Attribute enum order is ABI-critical (`do not change order` comment); accidental insertion breaks userspace compatibility.
- Nested attribute schemas are complex; parser/writer mismatch can cause silent partial decode.
- Mixed payload typing (string/u64/binary/nested) requires strict validation.
- Version/feature drift between kernel and user tools may expose unsupported commands/attrs.

**Study notes**
- For each `RDMA_NLDEV_CMD_*`, document required vs optional attrs and dump semantics.
- Track which attrs are identifiers (`*_INDEX`, `*_ID`, `*_N`) versus data payload fields.
- Pay attention to monitor/counter/FRMR sections; they are newer and easier to misuse.

---

## `sources/base-system/iproute2/rdma/include/uapi/rdma/rdma_user_cm.h`
**Purpose**
- Userspace Connection Manager (CM) UAPI: commands and event payloads for address/route resolution, connect/listen/accept/reject, multicast membership, option handling, and query operations.

**Important symbols/configuration**
- ABI/version constants: `RDMA_USER_CM_ABI_VERSION` (`4`), `RDMA_MAX_PRIVATE_DATA` (`256`).
- Command enum `RDMA_USER_CM_CMD_*` covers ID lifecycle, bind/resolve, route query, connection control, events, options, migration, IB service resolve, and event injection.
- Port spaces: `enum rdma_ucm_port_space` (`IPOIB`, `IB`, `TCP`, `UDP`).
- Shared command header: `struct rdma_ucm_cmd_hdr` (`cmd`, `in`, `out`).
- Key request/response structs:
- ID ops (`create_id`, `destroy_id`), bind/resolve (`bind`, `resolve_addr`, `resolve_route`).
- Query responses (`rdma_ucm_query_route_resp`, `rdma_ucm_query_addr_resp`, `rdma_ucm_query_path_resp`, `rdma_ucm_query_ib_service_resp`).
- Connection parameters (`rdma_ucm_conn_param`, `rdma_ucm_ud_param`, `rdma_ucm_ece`).
- Runtime event delivery (`rdma_ucm_get_event`, `rdma_ucm_event_resp`), option setting (`rdma_ucm_set_option`), multicast joins, ID migration.
- Option namespace enums (`RDMA_OPTION_ID`, `RDMA_OPTION_IB`, specific option names).
- IB service lookup data (`rdma_ucm_ib_service`, `rdma_ucm_resolve_ib_service`).

**Dependencies**
- `linux/types.h`, `linux/socket.h`, `linux/in6.h`.
- RDMA UAPI reuse: includes `<rdma/ib_user_verbs.h>` and `<rdma/ib_user_sa.h>` for AH/path/service record types.

**Integration role**
- CM control-plane companion to verbs: coordinates endpoint setup and path/service resolution, then hands parameters to QP/verbs operations.
- Bridges socket-address world (`sockaddr*`) with InfiniBand/RDMA path records and identifiers.

**Risks**
- Packed event union in `rdma_ucm_event_resp` has explicit 4-byte alignment constraint; adding 64-bit-aligned members would break ABI.
- Variable address sizes (`addr_size`, `src_size`, `dst_size`) and storage structs require strict bounds checks.
- Private data length fields must be validated against `RDMA_MAX_PRIVATE_DATA`.
- Cross-header coupling (verbs/SA structs) means ABI changes in shared structs propagate here.

**Study notes**
- Map command flow to lifecycle: create ID -> bind/resolve -> connect/listen/accept -> event loop -> teardown/migrate.
- Pay close attention to query option IDs and corresponding response struct selection.
- ECE fields (`vendor_id`, `attr_mod`) are key extension points for vendor behavior and should be traced in kernel handlers.

