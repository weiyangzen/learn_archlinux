# Research: sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-types-internal.h

Source group: `group-008713-70815d8f04e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-genl.c`
- **Purpose:** Generic Netlink family discovery/cache and message construction (`sd_genl_*` API), including multicast group lookup for match registration.
- **Important symbols/config:**
  - `GenericNetlinkFamily` cache entries (`id`, `name`, `version`, `additional_header_size`, multicast map).
  - `nlctrl_static` for `GENL_ID_CTRL`/`"nlctrl"`.
  - `genl_family_get_by_name[_internal]()` lazy-resolves families via `CTRL_CMD_GETFAMILY`.
  - `genl_family_new_unsupported()` caches unsupported families with `id==0` sentinel.
  - `sd_genl_add_match()` maps `(family, multicast group, cmd)` to `netlink_add_match_internal()`.
- **Dependencies:** `sd-netlink` core message APIs, hashmap utilities, policy lookup (`genl_get_policy_set_by_name`), `netlink-internal.h`.
- **Integration role:** Bridges dynamic kernel GENL metadata to static policy sets and runtime parser/header sizing logic.
- **Risks:** Stale family cache across kernel/module changes; unsupported-family sentinel can hide later availability until cache reset; strict validation rejects unexpected ctrl replies.
- **Study notes:** Trace path: `sd_genl_message_new()` -> family resolve -> `message_new_full()` with `genlmsghdr`; and reverse path: incoming message -> `sd_genl_message_get_family_name()` -> family cache by ID.

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-genl.h`
- **Purpose:** Minimal GENL internal header.
- **Important symbols/config:** `CTRL_GENL_NAME "nlctrl"`, `genl_clear_family(sd_netlink*)`.
- **Dependencies:** `sd-forward.h`.
- **Integration role:** Exposes family-cache reset and shared constant for ctrl family name.
- **Risks:** Small surface; misuse mainly from forgetting to clear caches on socket lifecycle edges.
- **Study notes:** Used by GENL policy/type files and resolver logic.

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-internal.h`
- **Purpose:** Core internal data model for netlink sockets, slots, queued messages, callback state, and message/container parsing state.
- **Important symbols/config:**
  - Limits: `NETLINK_DEFAULT_TIMEOUT_USEC`, `NETLINK_RQUEUE_MAX`, `NETLINK_CONTAINER_DEPTH`.
  - `sd_netlink` fields: queues (`rqueue*`), callbacks (`reply_callbacks*`, `match_callbacks`), GENL family caches.
  - `sd_netlink_message`: header, container stack, multipart chaining (`next`), `sealed`.
  - Internal APIs: `message_new*`, `netlink_open_family`, socket read/write, `netlink_add_match_internal`.
- **Dependencies:** Linux netlink/socket headers, list/hashmap/prioq/event abstractions.
- **Integration role:** Shared contract across all protocol-specific implementations (rtnl, nfnl, genl, sock_diag).
- **Risks:** Tight coupling and lifetime complexity (refs + intrusive lists + queue maps).
- **Study notes:** Understand slot lifecycle + message sealing invariants before touching async paths.

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-message-nfnl.c`
- **Purpose:** NETLINK_NETFILTER message builders and batch send/call helpers, especially nftables operations.
- **Important symbols/config:**
  - `nfproto_is_valid()`.
  - `sd_nfnl_message_new()` builds `nfgenmsg` headers.
  - Batch flow: `sd_nfnl_send_batch()` wraps messages with `NFNL_MSG_BATCH_BEGIN/END`, sets per-message `res_id`, sends via `writev`.
  - `sd_nfnl_call_batch()` reads replies serially and ignores remaining serials after first failure/timeout logic.
  - nft helpers: table/chain/rule/set/setelem constructors.
- **Dependencies:** `message_new`, `netlink_seal_message`, `sd_netlink_read/ignore_serial`, nfnetlink kernel headers.
- **Integration role:** High-level convenience layer for nftables transactions.
- **Risks:** Batch reply semantics are kernel-version-sensitive (comment notes >=v6.10 behavior); partial-failure handling can mask downstream reply details.
- **Study notes:** Verify endianness handling (`htobe32`, `htobe16`) in attributes vs parser expectations.

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-message-rtnl.c`
- **Purpose:** RTNL message-type guards, generated field getters/setters, and constructors for route/link/addr/neigh/etc.
- **Important symbols/config:**
  - Type predicates (`rtnl_message_type_is_*`).
  - Macro-generated accessors with family/prefixlen validation.
  - Constructors: `sd_rtnl_message_new_route/link/addr/neigh/...` with type-specific nlmsg flags.
  - `sd_rtnl_message_get_family()` dispatches family extraction by message class.
- **Dependencies:** Kernel rtnetlink structs, `message_new`, family-size helpers.
- **Integration role:** Enforces API correctness before attributes are appended in higher-level utils.
- **Risks:** Wrong `nlmsg_type`/family combinations produce `-EINVAL`; some behavior is nuanced (e.g., bridge neigh create flags, nexthop constraints).
- **Study notes:** Useful as canonical reference for which RTM operations permit which flags/families.

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-message.c`
- **Purpose:** Generic netlink message object lifecycle, attribute append/read APIs, nested container/array handling, and parser rewind.
- **Important symbols/config:**
  - Builders: `message_new_empty/full/new`, `message_new_synthetic_error`.
  - Append path: `add_rtattr()` + typed appenders (`append_u32`, `append_string`, etc.).
  - Parse path: `sd_netlink_message_rewind()` -> `netlink_container_parse()` and nested `enter/exit`.
  - Policy enforcement via `message_attribute_has_type()`.
  - Hard size cap per message: `MIN(page_size(), 8192)`.
- **Dependencies:** policy system (`netlink-types*`), memory/string helpers, endian conversion.
- **Integration role:** Central serialization/deserialization engine reused by all protocol layers.
- **Risks:** Container depth overflow, incorrect open/close sequencing, strict type/size checks causing parse failures for unexpected kernel payloads.
- **Study notes:** Distinguish write-time container stack (unsealed) vs read-time parsed containers (sealed).

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-slot.c`
- **Purpose:** Allocation/lifecycle/ref-counting of callback slots (reply and match), including floating ownership semantics.
- **Important symbols/config:**
  - `netlink_slot_allocate()`, `netlink_slot_disconnect()`.
  - Disconnect path removes from callback maps/lists and unrefs multicast group memberships.
  - `sd_netlink_slot_set_floating()` toggles who owns whom (`slot` vs `netlink`).
- **Dependencies:** `hashmap`, `prioq`, socket broadcast ref helpers, list macros.
- **Integration role:** Safety layer for async callback registration and teardown.
- **Risks:** Incorrect floating transitions can leak refs or stale callbacks; disconnect must be idempotent.
- **Study notes:** Follow `type` switch paths to understand reply vs match cleanup differences.

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-slot.h`
- **Purpose:** Internal slot management declarations.
- **Important symbols/config:** `netlink_slot_allocate`, `netlink_slot_disconnect`.
- **Dependencies:** `netlink-internal.h`.
- **Integration role:** Shared by netlink core pieces that create/remove callback slots.
- **Risks:** Minimal; interface correctness depends on caller honoring `extra` size/type pairing.
- **Study notes:** Cross-read with `sd_netlink_slot` struct layout in `netlink-internal.h`.

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-sock-diag.c`
- **Purpose:** SOCK_DIAG family socket open + UNIX diag request message builder.
- **Important symbols/config:**
  - `sd_sock_diag_socket_open()` -> `netlink_open_family(..., NETLINK_SOCK_DIAG)`.
  - `sd_sock_diag_message_new_unix()` fills `unix_diag_req` (`inode`, split 64-bit cookie, show mask).
- **Dependencies:** sock_diag/unix_diag kernel headers, `message_new`.
- **Integration role:** Protocol-specific entrypoint for querying UNIX socket diagnostics.
- **Risks:** Request semantics depend on `show` mask/cookie correctness.
- **Study notes:** Parsing side policy is in `netlink-types-sdnl.c`.

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-sock-diag.h`
- **Purpose:** Internal declarations for sock-diag helpers.
- **Important symbols/config:** open + unix message constructor prototypes.
- **Dependencies:** `sd-netlink.h`.
- **Integration role:** Enables callers to create diag requests without directly touching raw headers.
- **Risks:** None beyond API misuse.
- **Study notes:** Marked “TODO: to be exported later” (currently internal-oriented).

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-socket.c`
- **Purpose:** Low-level socket bind, multicast membership refcounting, recv/parse/queue pipeline.
- **Important symbols/config:**
  - `socket_bind()` enables `NETLINK_PKTINFO`, binds, snapshots existing groups.
  - Group ref model: `socket_broadcast_group_ref/unref()` tracks refs in hashmap and calls add/drop membership.
  - `socket_recv_message()` validates kernel sender (`pid==0`), handles truncation/transient cases.
  - `socket_read_message()` handles multipart assembly via `rqueue_partial_by_serial`.
- **Dependencies:** socket utils, ordered set/hashmap, parser (`sd_netlink_message_rewind`), logging.
- **Integration role:** Core ingress path feeding dispatch queues.
- **Risks:** Queue exhaustion (`NETLINK_RQUEUE_MAX`), multipart ordering edge cases, non-kernel message handling.
- **Study notes:** Understand serial maps (`rqueue_by_serial`, ignored serials) to debug missed replies.

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-types-genl.c`
- **Purpose:** Static GENL attribute policy definitions for supported generic-netlink families.
- **Important symbols/config:**
  - Per-family policy tables (`genl_ctrl`, `genl_fou`, `genl_l2tp`, `genl_nl80211`, `genl_wireguard`, etc.).
  - Nested policy sets for complex attrs (macsec, wireguard peers/allowedips).
  - Root union `genl_policy_set_union_elements` keyed by family name string.
  - `genl_get_policy_set_by_name()`.
- **Dependencies:** `netlink-types-internal.h` macros, many kernel family headers.
- **Integration role:** Type schema source consumed by `netlink-message.c` for validation/parsing and by GENL resolver.
- **Risks:** Drift vs evolving kernel attrs/families can cause `-EOPNOTSUPP`/parse gaps.
- **Study notes:** Add new family support by extending union elements + policy table.

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-types-internal.h`
- **Purpose:** Internal representation of attribute policies and macro DSL for policy-set construction.
- **Important symbols/config:**
  - `NLAPolicy`, `NLAPolicySet`, `NLAPolicySetUnion`, union element type.
  - Builders: `BUILD_POLICY*`, `DEFINE_POLICY_SET`, `DEFINE_POLICY_SET_UNION`.
- **Dependencies:** public `netlink-types.h`.
- **Integration role:** Compile-time schema scaffolding used across rtnl/nfnl/genl/sdnl type files.
- **Risks:** Macro misuse can silently produce wrong schema wiring.
- **Study notes:** Key to understanding how nested unions are selected (string/family-based).

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-types-nfnl.c`
- **Purpose:** NETFILTER/NFTables policy schema.
- **Important symbols/config:**
  - Defines table/chain/rule/set/setelem policy trees.
  - Expression-data union (`nfnl_expr_data`) keyed by `NFTA_EXPR_NAME`.
  - Top-level subsystem mapping (`NFNL_SUBSYS_NONE`, `NFNL_SUBSYS_NFTABLES`).
  - `nfnl_get_policy()` extracts policy by subsystem + message type.
- **Dependencies:** nf_tables/nfnetlink headers, internal policy macros.
- **Integration role:** Enables strict build/parse for nfnl message helpers.
- **Risks:** Expression coverage is partial by design; unsupported expression kinds may fail validation.
- **Study notes:** Watch union key attr coupling (`NFTA_EXPR_NAME` must be present before parsing nested expr data).

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-types-rtnl.c`
- **Purpose:** Large RTNL policy schema covering link/address/route/neigh/rules/tc/mdb/nsid and many netdev-specific nested unions.
- **Important symbols/config:**
  - Massive `IFLA_LINKINFO` kind-union (`rtnl_link_info_data`) keyed by `IFLA_INFO_KIND`.
  - Family-based unions (`rtnl_prot_info`, `rtnl_af_spec`).
  - RTM message-type to `(policy set + header size)` mapping in `rtnl_policies`.
  - `rtnl_get_policy()`.
- **Dependencies:** extensive Linux networking headers + `missing-network.h`.
- **Integration role:** Primary schema backbone for route netlink parser/builder.
- **Risks:** High maintenance surface; kernel additions/removals and type mismatches (noted comments like `IFLA_IPTUN_FLAGS`) are common break points.
- **Study notes:** For debugging parse errors, locate the exact RTM type then drill into nested union path (`IFLA_LINKINFO` -> kind -> data attrs).

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-types-sdnl.c`
- **Purpose:** SOCK_DIAG policy schema with request/response split.
- **Important symbols/config:**
  - `sdnl_req` (request uses `struct unix_diag_req`).
  - `sdnl_msg` (response uses `struct unix_diag_msg`, includes `UNIX_DIAG_RQLEN`).
  - `sdnl_get_policy(type, flags)` chooses schema by `NLM_F_REQUEST`.
- **Dependencies:** sock_diag/unix_diag headers, policy macros.
- **Integration role:** Lets same message type decode differently for request vs reply.
- **Risks:** Wrong flag interpretation yields wrong header-size/policy parsing.
- **Study notes:** This flag-based disambiguation is unique vs rtnl/nfnl/genl lookup.

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-types.c`
- **Purpose:** Common policy query helpers and protocol dispatch to per-protocol schemas.
- **Important symbols/config:**
  - Built-in `NLMSG_DONE`/`NLMSG_ERROR` policy handling.
  - `netlink_get_policy_set_and_header_size()` protocol switch (`ROUTE`, `NETFILTER`, `GENERIC`, `SOCK_DIAG`).
  - `policy_set_get_policy*` and union lookup helpers.
- **Dependencies:** `netlink-internal.h`, per-protocol policy providers.
- **Integration role:** Central type/header-size resolver used by message creation and parser rewind.
- **Risks:** Returning `-EOPNOTSUPP` is a common failure path for unknown types or unsupported nesting.
- **Study notes:** GENL is special-cased to runtime family-id-based lookup, unlike fixed RTM/NFNL tables.

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-types.h`
- **Purpose:** Public/internal-facing type-system API declarations.
- **Important symbols/config:**
  - `NLAType` enum includes nested unions by string/family.
  - Prototypes for per-protocol policy lookup and helper accessors.
- **Dependencies:** `sd-forward.h`.
- **Integration role:** Contract between parser/builders and policy-definition modules.
- **Risks:** ABI/API implications if enum/order changes.
- **Study notes:** Use this as the map of available policy helper entrypoints.

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-util.c`
- **Purpose:** Higher-level RTNL convenience operations (resolve/rename/set link names, alt names, properties; retrieve link info), plus generic attribute append helpers and netlink send sealing.
- **Important symbols/config:**
  - Interface resolution flow in `rtnl_resolve_ifname_full()` (main name -> alt name -> numeric index).
  - Rename/set APIs: `rtnl_rename_link`, `rtnl_set_link_name`, alt-name update helpers.
  - Readback: `rtnl_get_link_info_full()` parses RTM_NEWLINK response and optional nested `IFLA_LINKINFO`.
  - Message sending: `netlink_seal_message()` serial allocation avoiding collisions, `sd_netlink_sendv()`.
  - Utility attr append fns: `rtattr_append_attribute[_internal]()`.
- **Dependencies:** many sd-netlink APIs, parse/process/socket helpers, strv utilities.
- **Integration role:** “Operational” layer consumed by networking code that wants semantic operations rather than raw attribute fiddling.
- **Risks:** Name/altname race windows; partial recovery path when renaming fails after deleting conflicting alt name; serial collision logic depends on queue state correctness.
- **Study notes:** Great entry point for understanding how low-level message APIs are composed into user-facing workflows.

## `sources/base-system/systemd/src/libsystemd/sd-netlink/netlink-util.h`
- **Purpose:** Utility API declarations/macros wrapping common RTNL workflows and typed callback helper macros.
- **Important symbols/config:**
  - `ResolveInterfaceNameFlag`.
  - inline wrappers (`rtnl_get_ifname*`, `rtnl_resolve_*`, etc.).
  - callback macros `netlink_call_async`, `netlink_add_match`, `genl_add_match` with typed casts.
  - prototypes for append/read helpers and `sd_netlink_sendv`.
- **Dependencies:** `sd-forward.h`, `in-addr-util.h`, rtnetlink definitions.
- **Integration role:** Header-level ergonomic facade over internal sd-netlink primitives.
- **Risks:** Macro-based typed callbacks rely on correct function signatures; misuse can compile with unsafe casts.
- **Study notes:** Check here first for available helper APIs before adding new custom netlink boilerplate.

