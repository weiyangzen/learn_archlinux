# Research: sources/base-system/nftables/src/sctp_chunk.c

Source group: `group-004185-921f6fe60ff9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/nftables/src/rule.c`

- **Purpose:** Core object/model + command-dispatch layer for nftables userspace: alloc/free/print/lookup for `set`, `rule`, `chain`, `table`, `obj`, `flowtable`; command execution (`add/list/delete/...`); and post-parse rule reduction.
- **Important symbols/config:**  
  `timeout_protocol[]`, `timeout_str2num()`, `handle_merge/free()`, `*_alloc/get/free()` families, `do_command_*()` dispatchers, `family2str()/hooknum2str()/prio2str()`, `stmt_reduce()/payload_do_merge()`.
- **Dependencies:** Heavy coupling to parser/AST (`expr`, `stmt`, `scope`), caches (`table_cache`, `set_cache`, etc.), netlink/mnl backends (`mnl_nft_*`, `netlink_*`), output formatting (`output_ctx`), misspell helpers, and interval conversion (`set_to_intervals`, `get_set_intervals`).
- **Integration role:** Central orchestration point between parsed CLI AST and kernel netlink operations, and between cache objects and textual output (`list`, `monitor`, plain/pretty render paths).
- **Risks:**  
  Refcount/list ownership is complex (double-container cache/list lifetimes). `timeout_str2num()` assumes valid non-NULL protocol state names. Tunnel Geneve print path builds hex text with fragile buffer sizing logic. Many object-type switches are correctness-critical (easy to regress).
- **Study notes:** Read together with `netlink.c`, `cache.c`, parser grammar, and `expression/statement` internals; this file effectively defines lifecycle and behavior contracts for most nftables objects.

---

## `sources/base-system/nftables/src/scanner.l`

- **Purpose:** Flex lexer for nft CLI language, including tokens, protocol/state-specific lexing modes, include-file handling, and source location tracking.
- **Important symbols/config:**  
  `YY_INPUT` override (linewise read workaround), huge `%s/%x` start-condition set (`SCANSTATE_*`), token regexes (IPs, MAC, time strings), include stack (`scanner_push_file`, `scanner_pop_buffer`), include glob/path logic.
- **Dependencies:** `parser_state`, bison token headers, error queue (`erec_queue`), filesystem/glob/stat APIs, include-path config from `nft_ctx`.
- **Integration role:** Entry point from textual ruleset input into parser tokens, with precise location metadata and nested include context management.
- **Risks:**  
  Start-condition push/pop logic is subtle (`startcond_active`, deferred pops). Include wildcard semantics are intentionally nontrivial; easy to break error behavior. Lexer regex surface is large and regression-prone.
- **Study notes:** Validate lexer behavior together with parser productions (`parser_bison.y`) and tests around include + command modes (`list/monitor/reset/import/export`).

---

## `sources/base-system/nftables/src/sctp_chunk.c`

- **Purpose:** Defines SCTP chunk exthdr descriptors/templates and alloc/init helpers for SCTP chunk expressions.
- **Important symbols/config:**  
  `sctp_chunk_*` descriptor tables, `sctp_chunk_protocols[]`, `sctp_chunk_protocol_find()`, `sctp_chunk_expr_alloc()`, `sctp_chunk_init_raw()`.
- **Dependencies:** `exthdr` framework, `expr` allocator/type system, SCTP chunk enums/field indices.
- **Integration role:** Enables parser/delinearizer to map human chunk fields (e.g., `init-tag`, `cum-tsn-ack`) to typed extraction expressions.
- **Risks:**  
  `sctp_chunk_expr_alloc()` indexes `templates[field]` without validating template dtype presence; malformed field indices could create invalid expressions if upstream checks regress.
- **Study notes:** Compare behavior with `tcpopt.c` (more defensive template checks) for consistency opportunities.

---

## `sources/base-system/nftables/src/segtree.c`

- **Purpose:** Interval/range transformation engine for set elements: point/range/prefix/wildcard decomposition and reconstruction.
- **Important symbols/config:**  
  `get_set_intervals()`, `get_set_decompose()`, `interval_map_decompose()`, `concat_range_aggregate()`, `add_interval()`, `range_mask_len()`, `expr_value_cmp()`.
- **Dependencies:** GMP helpers (`mpz_*`), expression constructors (`range_expr_alloc`, `prefix_expr_alloc`, `set_elem_expr_alloc`), datatype byteorder/prefix capabilities.
- **Integration role:** Bridges user-facing set syntax and kernel interval encoding; critical for correct set updates/list/reset semantics in ranged/concatenated sets.
- **Risks:**  
  High algorithmic complexity + mutable linked-list rewrites; subtle off-by-one handling (`interval end`, `+1/-1`) and byteorder conversions can cause semantic drift.
- **Study notes:** Test with mixed types (string wildcard, concat, prefix, catchall) and round-trip list/add/delete scenarios.

---

## `sources/base-system/nftables/src/socket.c`

- **Purpose:** Implements `socket` expression type metadata, print/compare/clone, and udata (de)serialization.
- **Important symbols/config:**  
  `socket_templates[]` (`transparent`, `mark`, `wildcard`, `cgroupv2`), `socket_expr_ops`, `socket_expr_alloc()`, udata keys.
- **Dependencies:** expression core, datatype definitions, libnftnl udata parser/builder, JSON printer hook.
- **Integration role:** Adds parser/runtime support for socket-based match keys and persistence through netlink user-data.
- **Risks:**  
  Udata parse only carries key (not level); `cgroupv2 level` printing/semantics relies on other paths preserving level.
- **Study notes:** Verify end-to-end for `socket cgroupv2 level N` across parse -> netlink -> list.

---

## `sources/base-system/nftables/src/statement.c`

- **Purpose:** Statement object system: allocation, destruction, print/json hooks, and per-statement-type behavior.
- **Important symbols/config:**  
  `stmt_ops` tables for many `STMT_*` types, `stmt_alloc/free/print`, constructors (`*_stmt_alloc`), helpers (`log_level_parse`, `get_unit`, `get_rate`, `nat_etype2str`).
- **Dependencies:** expression subsystem, chain/rule structures, protocol constants, xt translation hook, json serializers.
- **Integration role:** Canonical runtime representation of actions/matches in rules; used by parser output, optimizer, printer, and netlink encoding.
- **Risks:**  
  Many specialized print/destroy branches; memory ownership mistakes are easy when extending statement payloads. Output behavior depends on context flags (`stateless`, etc.), so regressions may be subtle.
- **Study notes:** When adding new statement types, ensure constructor + ops + destroy + `__stmt_ops_by_type()` + json path are all wired.

---

## `sources/base-system/nftables/src/tcpopt.c`

- **Purpose:** TCP option exthdr descriptors plus expression alloc/init/template-detection for tcp option matching.
- **Important symbols/config:**  
  `tcpopt_protocols[]`, per-option descriptors (`maxseg`, `sack`, `timestamp`, `mptcp`...), `mptcp_subtype_tbl`, `tcpopt_expr_alloc()`, `tcpopt_init_raw()`, `tcpopt_find_template()`.
- **Dependencies:** exthdr framework, expression/datatype system, TCP option constants.
- **Integration role:** Converts high-level tcp option syntax into typed raw field extractors and supports reverse decoding from raw offsets.
- **Risks:**  
  SACK subtype remapping (`SACK1/2/3`) is special-case logic and easy to break. Unknown option fallback behavior must stay stable for forward compatibility.
- **Study notes:** Compare raw-init paths with SCTP chunk handling for consistency in unknown/partial templates.

---

## `sources/base-system/nftables/src/trace.c`

- **Purpose:** Decodes and prints kernel nft trace events (packet headers, conntrack metadata, rule/policy/verdict steps).
- **Important symbols/config:**  
  `netlink_events_trace_cb()`, `trace_print_*()` family, `trace_gen_stmts()`, `trace_lookup_rule()`, `trace_alloc_list()`.
- **Dependencies:** libnftnl trace API, proto/payload decoders, expression/statement constructors, local cache for rule-handle lookup.
- **Integration role:** Human-readable live diagnostics for `monitor trace`, reconstructing packet/header conditions and verdict flow.
- **Risks:**  
  Dynamic expression synthesis from raw trace bytes is complex; protocol-context updates and payload dependency handling can mis-order or omit fields if changed.
- **Study notes:** Validate against multi-protocol packets and cache-miss scenarios (“unknown rule handle”) to ensure graceful output.

---

## `sources/base-system/nftables/src/tunnel.c`

- **Purpose:** Defines `tunnel` expression key templates and parser/print/allocation helpers.
- **Important symbols/config:**  
  `tunnel_templates[]` (`path`, `id`), `tunnel_key_parse()`, `tunnel_expr_ops`, `tunnel_expr_alloc()`.
- **Dependencies:** expression/datatype core, error reporting.
- **Integration role:** Supports `tunnel <key>` expressions in rules and their textual/json representation.
- **Risks:**  
  Small key-space with array indexing; parser must constrain enum values to avoid invalid template access.
- **Study notes:** Straightforward module; mostly contract alignment with parser tokenization and netlink encoder.

---

## `sources/base-system/nftables/src/utils.c`

- **Purpose:** Low-level allocation/string utility wrappers with fatal-on-error semantics.
- **Important symbols/config:**  
  `xmalloc/xzalloc/xrealloc/xstrdup`, array alloc guards (`xmalloc_array`, `xzalloc_array`), `xstrunescape()`, `round_pow_2()`.
- **Dependencies:** libc + nft exit codes/macros.
- **Integration role:** Shared safety layer used across nearly all source files to enforce OOM handling consistency.
- **Risks:**  
  `xstrunescape()` recalculates `strlen(in)` each iteration (minor perf). Fatal-exit behavior is global policy; callers cannot recover.
- **Study notes:** Core infrastructure; changes here affect whole codebase behavior and failure semantics.

---

## `sources/base-system/nftables/src/xfrm.c`

- **Purpose:** Implements IPsec/XFRM expression type (`ipsec in/out ...`) with templates, print logic, compare/clone, and udata serialization.
- **Important symbols/config:**  
  `xfrm_templates[]` (IPv4/IPv6 addr, `reqid`, `spi` with BE/host-endian split), `xfrm_expr_ops`, `xfrm_expr_alloc()`, udata parse/build keys.
- **Dependencies:** expression/datatype core, libnftnl udata, xfrm/kernel constants.
- **Integration role:** Enables parser/runtime encoding for IPsec policy/state matching fields in rules.
- **Risks:**  
  Direction/key combinations are enum-driven; invalid key input would index template array directly.
- **Study notes:** Check parser-side constraints for key/direction/spnum validity and round-trip behavior through udata.

---

## `sources/base-system/nftables/src/xt.c`

- **Purpose:** Compatibility bridge for xtables match/target statements: parsing from netlink compat expressions, optional translation via libxtables, lifecycle helpers.
- **Important symbols/config:**  
  `xt_stmt_xlate()`, `netlink_parse_match()/target()`, `xt_stmt_destroy()`, `stmt_xt_postprocess()`, `xt_proto()`, `xt_init()`, compatibility revision probe.
- **Dependencies:** libmnl/netlink compat attrs, optional `HAVE_LIBXTABLES` APIs, protocol context from rule postprocess.
- **Integration role:** Preserves/prints legacy iptables/ebtables compat constructs and warns tables managed by compat paths.
- **Risks:**  
  Behavior differs significantly with/without `HAVE_LIBXTABLES`; translation quality depends on external xt modules/revisions. Global-state libxtables init is intentionally non-thread-safe.
- **Study notes:** Important for mixed nft/xt deployments; verify outputs in both build modes and across families (`ip`, `ip6`, `arp`, `bridge`).

