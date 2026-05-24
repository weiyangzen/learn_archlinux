# Research: sources/base-system/nftables/src/parser_json.c

Source group: `group-004184-4280fce62a36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/src/parser_json.c`
- Purpose: Main JSON frontend parser for nftables; converts JSON AST (`jansson`) into internal `expr`, `stmt`, `rule`, `set`, `obj`, and `cmd` structures, with detailed validation and error reporting.
- Important symbols/configuration: `struct json_ctx` and `CTX_F_*` context flags gate expression legality by parse context; `json_parse_expr()` dispatch table enforces allowed expression kinds; `json_parse_stmt()` and command parsers (`json_parse_cmd_add/list/reset/flush/replace/...`) build executable command objects; `json_verify_metainfo()` checks `json_schema_version`; echo path uses `json_cmd_assoc_*` + `seqnum_to_json()` to map netlink ACK handles back into original JSON.
- Dependencies: Heavy coupling to parser/evaluator internals (`expression.h`, `rule.h`, `cmd.h`, `parser.h`), protocol metadata (`proto_*` descriptors), netfilter constants, `jansson`, `libnftnl`, and netlink monitor callbacks.
- Integration role: Entry point layer for `nft_parse_json_buffer()` / `nft_parse_json_filename()`, producing command lists consumed by later evaluation/netlink execution; also supports echo output mutation (`json_print_echo`, `json_events_cb`).
- Risks: Very large manual dispatch/validation surface; context-flag mistakes can silently alter accepted grammar; ownership/lifetime is delicate across many early-returns; `ctx_flags_to_string()` uses static buffer (non-reentrant/thread-risk); tunnel object parsing appears suspicious where `"dport"` assigns `obj->tunnel.sport` (likely typo risk).
- Study notes: Best read in layers: helpers -> expression parsers -> statement parsers -> command parsers -> top-level parse loop/echo association. Track `json_unpack_err` usage patterns for consistent diagnostics.

### `sources/base-system/nftables/src/payload.c`
- Purpose: Implements payload expression semantics: printing/comparison/cloning, protocol-context updates, dependency generation/removal, udata serialize/parse, and payload optimization (trim/expand/merge).
- Important symbols/configuration: `payload_expr_ops` and `payload_stmt_ops`; `payload_gen_dependency()` and `payload_add_dependency()` for implicit protocol matches; `payload_dependency_*` context APIs for deduplicating redundant dependencies; `payload_expr_complete/trim/trim_force/expand` for transforming raw payload references; ICMP-specific dependency logic via `tmpl->icmp_dep`.
- Dependencies: Protocol model (`proto_desc`, `proto_ctx`), expression/statements, GMP bit operations (`mpz_*`), netlink udata APIs.
- Integration role: Core middle-layer between parsed payload syntax and correct evaluable rules; ensures protocol prerequisites are inserted and can be optimized away safely.
- Risks: Dependency-elimination heuristics are subtle and family-sensitive (bridge/netdev/inet edge cases); heavy bit-offset arithmetic can mis-trim if assumptions drift; raw-vs-known payload transitions depend on accurate proto templates.
- Study notes: Follow lifecycle: allocate (`payload_expr_alloc`) -> infer dependency (`payload_gen_dependency`) -> optimization (`payload_dependency_kill`, trim/expand) -> serialize (`*_udata`).

### `sources/base-system/nftables/src/preprocess.c`
- Purpose: Preprocesses strings containing `$identifier` substitutions using parser scope symbols before further parsing.
- Important symbols/configuration: `str_preprocess()`, chunk tokenizer (`struct str_chunk`), dynamic output buffer (`struct str_buf`), fuzzy symbol suggestion path (`symbol_lookup_fuzzy`).
- Dependencies: Parser state/scope/symbol APIs, error record infra (`erec`), list utilities.
- Integration role: Early text normalization pass for symbolic substitutions in user input.
- Risks: Simple lexer rules (no brace syntax handling) and `$` + digit skip behavior may surprise users; memory correctness depends on chunk list cleanup paths (handled, but easy future regression area).
- Study notes: Verify token boundary logic around `$`, `isalpha/isdigit/_`, and how unknown-symbol diagnostics are produced.

### `sources/base-system/nftables/src/print.c`
- Purpose: Thin output wrappers around `vfprintf` and `gmp_vfprintf`.
- Important symbols/configuration: `nft_print()`, `nft_gmp_print()`.
- Dependencies: `output_ctx`, libc stdio, GMP stdio.
- Integration role: Uniform print abstraction used across expression/statement/object printers.
- Risks: Unconditional `fflush()` on every call can hurt performance in verbose output paths.
- Study notes: Minimal logic; useful mainly to understand output flushing behavior.

### `sources/base-system/nftables/src/profiling.c`
- Purpose: Signal-driven interruption helpers for profiling/long-running execution loops.
- Important symbols/configuration: `get_signalfd()` creates `signalfd` for `SIGTERM`/`SIGINT` and blocks signals in process mask; `check_signalfd()` reads and exits with shell-conventional codes (`143`, `130`).
- Dependencies: Linux `signalfd`, signal APIs, unistd/read/close via included headers.
- Integration role: Cooperative cancellation mechanism for loops that poll an FD instead of async signal handlers.
- Risks: Linux-specific behavior; silent ignore on short reads; must ensure caller actually polls fd.
- Study notes: Confirm calling sites include fd in event loop and handle process-exit semantics as intended.

### `sources/base-system/nftables/src/proto.c`
- Purpose: Canonical protocol/type registry and protocol-context engine for nftables payload semantics.
- Important symbols/configuration: Global protocol descriptors (`proto_ip`, `proto_ip6`, `proto_tcp`, etc.), base names/tokens (`proto_base_*`), hook defaults (`hook_proto_desc`), protocol linkage (`proto_find_upper`, `proto_find_num`), context mutation (`proto_ctx_init/update`), and datatype symbol tables (ICMP, TCP flags, ethertype, DSCP/ECN, etc.).
- Dependencies: Kernel/network headers for struct layouts and constants; expression/datatype systems; utility/debug macros.
- Integration role: Shared truth source used by parser/evaluator/payload logic to map textual fields to offsets/types and infer next-layer dependencies.
- Risks: High coupling to kernel header layouts and enum indices; template ordering/offset assumptions are critical for payload trim/expand correctness; mismatches can cause parse/eval drift.
- Study notes: Treat as schema: descriptor templates + protocol links + datatypes. Cross-check with `payload.c` and JSON payload parsing for end-to-end mapping.

### `sources/base-system/nftables/src/rt.c`
- Purpose: Routing (`rt`) expression support, including datatype for realms and udata serialization.
- Important symbols/configuration: `realm_type` with dynamic symbol-table backend (`rt_realms`), `rt_templates[]` mapping keys to token/type/size/endian, `rt_expr_ops`, `rt_expr_alloc()`, `rt_expr_update_type()` for IPv4/IPv6 nexthop adaptation.
- Dependencies: Expression/datatype core, rt symbol table helpers, JSON printers, nftnl udata APIs.
- Integration role: Enables `rt` expressions in parse/eval/print pipelines and preserves info over netlink udata.
- Risks: Key indexing assumes valid `enum nft_rt_keys`; runtime type mutation (`NFT_RT_NEXTHOP4` -> v6) depends on accurate protocol context.
- Study notes: Pair this file with JSON parser’s `json_parse_rt_expr()` and evaluator paths to understand family-specific `nexthop` behavior.

