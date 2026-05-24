# Research: sources/base-system/nftables/src/parser_bison.y

Source group: `group-004183-e7773915ea8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/nftables/src/parser_bison.y`

### Purpose
Bison grammar and semantic action file for the `nft` CLI parser. It translates nftables DSL text into internal command/AST objects (`struct cmd`, `struct rule`, `struct expr`, `struct stmt`, `struct obj`) and queues them in `parser_state->cmds`, while routing parse/semantic errors into `parser_state->msgs`.

### Important symbols and configuration
- Parser setup:
  - `%define api.pure`, `%locations`, `%define parse.error custom`, `%define parse.lac full`.
  - Parse params: `struct nft_ctx *nft`, `void *scanner`, `struct parser_state *state`.
- Core helpers:
  - `parser_init`, `yyerror`, `yyreport_syntax_error`.
  - Scope/location helpers: `current_scope`, `open_scope`, `close_scope`, `location_init`, `location_update`.
  - Expression/util helpers: `handle_concat_expr`, `already_set`, `tunnel_set_type`, `ifname_expr_alloc`.
- Grammar architecture:
  - Top-level: `input -> line -> base_cmd/common_block`.
  - Commands: `add/create/replace/insert/delete/destroy/get/list/reset/flush/rename/import/export/monitor/describe`.
  - Rich DSL coverage: sets/maps/flowtables/objects, stateful statements, NAT/TPROXY/queue/log/reject, payload/meta/ct/rt/socket/fib/xfrm/numgen/hash expressions, protocol headers (L2/L3/L4 and extension headers), tunnel subtypes (erspan/vxlan/geneve).
- Scanner state coupling:
  - Many `close_scope_*` nonterminals call `scanner_pop_start_cond(...)` to unwind lexer start conditions.
- Memory safety conventions:
  - Extensive `%destructor` usage for tokens/nonterminals to prevent leaks on error paths.
  - Explicit free helpers for timeout state lists.

### Dependencies
- External/user-space:
  - `libnftnl` (`common.h`, `set.h`, `udata.h`).
- Kernel/netfilter headers:
  - `linux/netfilter*.h`, conntrack/NAT/log/synproxy/xfrm-related headers.
- Internal project modules:
  - `rule.h`, `cmd.h`, `statement.h`, `expression.h`, `parser.h`, `erec.h`, `sctp_chunk.h`, plus scanner/parser glue (`parser_bison.h`).
- Relies heavily on constructors/allocators from internal expression/statement/object layers (`*_alloc`, `*_free`, `datatype_set`, etc.).

### Integration role
This is the central syntax-to-IR bridge between lexer and command execution pipeline:
- Consumes lexer tokens and scanner modes.
- Builds typed internal representations with location metadata.
- Enforces many semantic constraints during parse (duplicate fields, value bounds, mutual exclusivity rules, unknown datatype/hook, comment length, etc.).
- Produces command list consumed by later evaluation/netlink emission layers.

### Risks and fragility points
- High complexity/maintenance burden: very large grammar with dense semantic side effects.
- Lexer/parser coupling risk: missing or misplaced `close_scope_*` can desync scanner state.
- Error-path correctness risk: many `YYERROR` branches; destructors help, but subtle ownership bugs remain possible.
- Legacy EOF workaround (`TOKEN_EOF` branch in `line`) indicates parser-version compatibility fragility.
- Numeric arithmetic (e.g., bytes/unit multiplications) has partial validation; some overflow edge cases may depend on downstream checks.

### Study notes
- Best entry path: `input`, `line`, `base_cmd`, then one command family (e.g., `add_cmd`) end-to-end.
- Compare symmetric command blocks (`add/create/delete/destroy`) to spot shared patterns and divergences.
- Track scanner condition lifecycle using `close_scope_*` rules; this is key to understanding token context behavior.
- For semantic validation behavior, focus on helpers like `already_set`, type-setting (`datatype_set`), and ct/fib/xfrm rule checks.
- Custom syntax diagnostics are in `yyreport_syntax_error`; useful when debugging parser UX.

