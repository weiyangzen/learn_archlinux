# Research: sources/base-system/nftables/src/netlink_delinearize.c

Source group: `group-004181-44fe7cfd4bd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/nftables/src/mnl.c`

- **Purpose**: Low-level netlink transport and message construction layer for nftables operations. It opens/configures the netlink socket, manages batching, sends requests, receives ACK/events, and builds CRUD messages for tables/chains/rules/sets/objects/flowtables/set elements.
- **Important symbols/config**:
  - `nft_mnl_socket_open()`, `nft_mnl_talk()`, `nft_mnl_recv()`: core request/response path.
  - `mnl_genid_get()`, `check_genid()`: generation-id consistency checks across dumps.
  - Batch constants: `BATCH_PAGE_SIZE` (2 MiB), `NFT_NLMSG_MAXSIZE`, `NFT_MNL_ACK_MAXSIZE`.
  - `mnl_batch_talk()`: sends batched iovecs, consumes all ACKs, parses extack offsets.
  - Large per-object builders: `mnl_nft_rule_*`, `mnl_nft_chain_*`, `mnl_nft_table_*`, `mnl_nft_set_*`, `mnl_nft_obj_*`, `mnl_nft_flowtable_*`, setelem batching helpers.
  - Hook dump path: `mnl_nft_dump_nf_hooks()` + `basehook` list sorting/printing.
- **Dependencies**: heavy use of `libmnl`, `libnftnl`, Linux netfilter UAPI headers; integrates with higher-level parse/print/cache code via `netlink_ctx`, `cmd`, `netlink_echo_callback`, `iface` cache.
- **Integration role**: This is the write/read “wire adapter” beneath CLI commands and monitor mode. `netlink.c`/`netlink_delinearize.c` prepare/consume semantic objects; `mnl.c` serializes and transacts them.
- **Risks / edge cases**:
  - Error aggregation is partial: extack text message is not captured (`msg` stays `NULL`), mostly offset/errno driven.
  - Several return-value combiners in hook dump helpers can mask first-call errors; audit desired.
  - `mnl_nft_dump_nf()` uses `err` without explicit initialization before loop success path.
  - Set-element batching depends on manual nest overflow rollback (`UINT16_MAX` attr length limit), so interval-heavy sets are sensitive to boundary logic.
- **Study notes**: Trace one full command path: `mnl_nft_setelem_add()` → `mnl_nft_setelem_batch()` → `mnl_batch_talk()` and compare with monitor echo handling (`netlink_echo_callback` in `monitor.c`).

---

## FILE: `sources/base-system/nftables/src/monitor.c`

- **Purpose**: Event monitor/echo layer that decodes incoming nft netlink notifications and prints them in default or JSON format, while updating internal cache state for coherent subsequent decoding.
- **Important symbols/config**:
  - Allocation/parsing helpers: `netlink_*_alloc()` for table/chain/set/rule/object/flowtable/event setelems.
  - Event routing: `netlink_events_cb()` dispatches by `NFT_MSG_*`.
  - Command mapping: `netlink_msg2nftnl_of()` + `nftnl_of2cmd()` normalize add/create/insert/delete semantics from message type+flags.
  - Cache maintenance: `netlink_events_cache_update()` plus specialized add/del helpers for tables/sets/setelems/objects and anon-set cleanup from deleted rules.
  - Set-element range handling: ignore null interval-end events, range half-caching, and decomposition/aggregation logic.
  - Entry points: `netlink_monitor()` subscribes to `NFNLGRP_NFTABLES` / `NFNLGRP_NFTRACE`; `netlink_echo_callback()` reuses event decoder for command echo output.
- **Dependencies**: depends on delinearization (`netlink_delinearize_*`), cache APIs, JSON printers, trace callback path, and socket listener from `mnl_nft_event_listener()`.
- **Integration role**: Bridges asynchronous kernel notifications and user-facing output; also keeps cache synchronized so later event decoding (especially sets and rules referencing sets) has context.
- **Risks / edge cases**:
  - Cache and monitor ordering assumptions are tight; unknown set/table warnings show when events arrive before cache state is ready.
  - Echo mode suppresses many cache updates intentionally; behavior differs between monitor and echo paths.
  - Interval/range set-element reconstruction is stateful (`rg_cache`), so dropped/reordered events can produce confusing output.
- **Study notes**: Follow `NFT_MSG_NEWSETELEM` in both cache-update and print paths; it is the densest correctness area.

---

## FILE: `sources/base-system/nftables/src/netlink.c`

- **Purpose**: Core linearization/delinearization utilities between internal nft AST/model objects and `libnftnl` objects, especially sets, set elements, objects, flowtables, tables/chains.
- **Important symbols/config**:
  - Linearization: `alloc_nftnl_setelem()`, `netlink_gen_key()`, `netlink_gen_data()`, concat/range/prefix serializers, verdict/chain encoding.
  - Delinearization: `netlink_delinearize_table()`, `netlink_delinearize_chain()`, `netlink_delinearize_set()`, `netlink_delinearize_setelem()`, `netlink_delinearize_obj()`, `netlink_delinearize_flowtable()`.
  - Userdata parsing callbacks (`*_parse_udata_cb`) for comments, byteorder hints, typeof metadata, version/build stamps.
  - Type mapping: `dtype_map_to_kernel()` / `dtype_map_from_kernel()`.
  - Set-element list/get APIs: `netlink_list_setelems()`, `netlink_get_setelem()`, and range/prefix reduction helpers.
- **Dependencies**: relies on GMP helpers for bit-level transforms, datatype/expr/stmt builders, cache lookup, and `mnl_*` dump/get functions for transport.
- **Integration role**: Shared conversion engine used by command execution and monitor decode paths; it is the semantic boundary between kernel wire format and internal language model.
- **Risks / edge cases**:
  - Byte-order and width handling is complex; subtle host/big-endian switches and padding can silently mis-shape values.
  - Concatenation and interval decomposition/aggregation are brittle around multi-field ranges.
  - Unknown kernel datatypes or malformed userdata turn into parse errors and partial feature loss.
- **Study notes**: Validate round-trip for representative expressions: scalar, concat, prefix, interval map, verdict map, objmap. This file is the best place for invariants/tests.

---

## FILE: `sources/base-system/nftables/src/netlink_delinearize.c`

- **Purpose**: Converts low-level nft expression stream (`nftnl_expr`) into high-level rule statements/expressions, then postprocesses for protocol inference, dependency cleanup, and user-friendly reconstruction.
- **Important symbols/config**:
  - Parser dispatch table `netlink_parsers[]` maps expression names (`immediate`, `cmp`, `lookup`, `payload`, `nat`, `dynset`, etc.) to `netlink_parse_*` handlers.
  - Register model: `netlink_set_register()`, `netlink_get_register()`, `netlink_parse_register()` emulate VM register flow while parsing sequential expressions.
  - Rule builder: `netlink_parse_rule_expr()` + `rule_parse_postprocess()`.
  - Postprocess core: `expr_postprocess()` and helpers for payload trimming, binop normalization, relational merging, protocol dependency tracking, reject/nat special handling.
  - Entry points: `netlink_delinearize_rule()` and `netlink_parse_set_expr()`.
- **Dependencies**: tightly coupled to AST constructors (`expr_*`, `stmt_*`, `rule_*`), protocol descriptors/context (`proto_ctx`, payload/exthdr helpers), cache/table binding, and xt extension hooks.
- **Integration role**: This is the “semantic recovery” stage after raw netlink parse; without it, rules remain low-level register algebra rather than readable nft syntax.
- **Risks / edge cases**:
  - Very stateful logic (`payload_dep_ctx`, dual proto contexts for inner/outer headers) can regress on uncommon nested-header cases.
  - Many transformation heuristics (mask/prefix/binop/range merges) assume specific kernel codegen shapes; kernel changes can degrade pretty-print fidelity.
  - Parser returns errors via queued diagnostics while continuing in places; consumers must inspect message queues, not just return codes.
- **Study notes**: Best learning sequence is `netlink_parse_expr()` → one parser (e.g., `payload`/`cmp`) → `expr_postprocess()`; then inspect how dependencies are added/released to understand statement rewriting.

