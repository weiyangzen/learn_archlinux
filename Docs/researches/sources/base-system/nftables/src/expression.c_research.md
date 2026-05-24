# Research: sources/base-system/nftables/src/expression.c

Source group: `group-004179-3dbda66b0ecd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/nftables/src/evaluate.c`
- **Purpose:** Central semantic evaluator for nftables AST: validates expressions/statements/commands, resolves types/byteorder, injects protocol dependencies, and normalizes rule objects before netlink emission/cache updates.
- **Important symbols/configuration:** `expr_evaluate()`, `stmt_evaluate()`, `cmd_evaluate()` dispatch trees; `eval_proto_ctx()` with outer/inner protocol contexts; `byteorder_conversion()`; `implicit_set_declaration()`; `set_evaluate()`/`interval_set_eval()`; family/hook checks via `str2hooknum()`.
- **Dependencies:** Heavy coupling to AST/data-model (`expression.h`, `statement.h`, `rule.h`), protocol descriptors, cache/netlink layers (`cache.h`, `netlink.h`), interval/set helpers, and GMP helpers (`gmputil.h`).
- **Integration role:** This is the main “compile/validate” phase between parsing and kernel transaction building; it also mutates command/rule lists (auto-generated dependency statements, implicit sets/chains/commands).
- **Risks:** Very stateful (`ctx->ectx`, `ctx->stmt_len`, `ctx->set`, `ctx->inner_desc`) with many side effects; subtle byteorder/length logic for payload/concat/ranges; protocol-family branching is easy to regress; cache synchronization assumptions are critical.
- **Study notes:** Trace one end-to-end path (e.g., relational payload match, map expression, NAT statement) and observe how context/byteorder/dependencies change; pay attention to recursion guards (`ctx->recursion.*`) and “implicit object creation” points.

## FILE: `sources/base-system/nftables/src/expression.c`
- **Purpose:** Core AST expression object system: allocation, cloning, refcounted lifetime, print/json/cmp hooks, and constructors for all major expression node types.
- **Important symbols/configuration:** `expr_alloc()/expr_free()/expr_clone()/expr_get()`, `expr_ops()` dispatch, per-type allocators (`*_expr_alloc`), `relational_expr_pctx_update()`, and udata parse/build helpers for netlink round-trip metadata.
- **Dependencies:** Depends on datatype system, list utils, GMP value storage, statement/rule/set structures, and per-expression ops exported from other modules (`payload`, `ct`, `fib`, `hash`, etc.).
- **Integration role:** Foundational layer used by parser, evaluator, printer, JSON serializer, and netlink decode/encode paths.
- **Risks:** Ownership/refcount correctness is fragile (variable symbols, set refs, nested expressions); some behavior relies on per-type ops contracts being complete/consistent.
- **Study notes:** Understand `expr_ops` as the extension mechanism; review clone/destroy symmetry for each expression type to avoid leaks/use-after-free in new expression kinds.

## FILE: `sources/base-system/nftables/src/exthdr.c`
- **Purpose:** Defines extension-header expression/statement behavior and protocol templates for IPv6 exthdrs plus TCP/IPv4/SCTP/DCCP option integration hooks.
- **Important symbols/configuration:** `exthdr_expr_ops`, `exthdr_expr_alloc()`, `exthdr_init_raw()`, `exthdr_find_template()`, descriptor tables (`exthdr_hbh`, `exthdr_rt*`, `exthdr_frag`, `exthdr_dst`, `exthdr_mh`), and udata serialization keys.
- **Dependencies:** Protocol header template framework (`headers.h`, `expression.h`), external helpers (`tcpopt_*`, `ipopt_*`, `sctp_chunk_*`, `dccpopt_*`), and netlink udata.
- **Integration role:** Supplies typed exthdr AST nodes used by parser/evaluator and ensures raw kernel forms can be mapped back to symbolic templates for output.
- **Risks:** Raw offset/length template matching is delicate; unknown-template fallbacks can reduce semantic precision; op-specific parsing/printing paths must stay aligned.
- **Study notes:** Compare symbolic vs raw exthdr lifecycle (`alloc` -> `init_raw` -> `find_template`) and how `NFT_EXTHDR_F_PRESENT` switches type semantics to boolean.

## FILE: `sources/base-system/nftables/src/fib.c`
- **Purpose:** Implements `fib` expression type (route lookup-derived fields and existence checks), including type modeling and text/netlink serialization.
- **Important symbols/configuration:** `fib_expr_alloc()`, `fib_expr_print()`, `fib_result_str()`, `fib_addr_type` datatype with rtnetlink route-type symbol table, and udata parse/build keys.
- **Dependencies:** Expression/datatype framework, rtnetlink constants, json printer hooks.
- **Integration role:** Provides EXPR_FIB node semantics consumed by evaluator (`expr_evaluate_fib` in `evaluate.c`) and frontend printing/parsing.
- **Risks:** Result/flag combinations change return datatype/length; incorrect handling of `NFTA_FIB_F_PRESENT` can mis-type expressions.
- **Study notes:** Verify how `result` (`oif`, `oifname`, `type`) maps to dtype/len and how “check” output is derived from flags.

## FILE: `sources/base-system/nftables/src/gmputil.c`
- **Purpose:** GMP utility wrappers for bitmasks, shifts, typed extraction, byteorder-aware import/export, and allocator-compatible free.
- **Important symbols/configuration:** `mpz_bitmask`, `mpz_prefixmask`, `mpz_{l,r}shift_ui`, `mpz_get_uint{8,16,32,64}`, `__mpz_export_data/__mpz_import_data`, `__mpz_switch_byteorder`, `nft_gmp_free`.
- **Dependencies:** GMP/mini-GMP APIs, nft byteorder enums, memory-function callbacks.
- **Integration role:** Numeric backbone used throughout expression evaluation (range/prefix/mask/byteorder transforms) and error formatting.
- **Risks:** Byteorder/length mismatches can silently corrupt values; variable-length stack buffers in conversion helpers need careful caller-provided sizes.
- **Study notes:** Track where host-vs-big-endian conversions occur in evaluator and confirm they use matching `len` units (bits vs bytes).

## FILE: `sources/base-system/nftables/src/hash.c`
- **Purpose:** Implements hash expressions (`jhash`, `symhash`) with modulus/seed/offset configuration and AST/netlink support.
- **Important symbols/configuration:** `hash_expr_alloc()`, `hash_expr_print()`, `hash_expr_cmp()`, udata parse/build keys (`TYPE/OFFSET/MOD/SEED/SEED_SET`), enum `nft_hash_types`.
- **Dependencies:** Expression/datatype framework, JSON hooks, GMP utility includes (indirectly used by expression machinery).
- **Integration role:** Supplies EXPR_HASH node behavior; evaluator later validates/evaluates optional input expression and sets output context (`expr_evaluate_hash`).
- **Risks:** Missing/invalid udata fields cause parse failure; semantic correctness depends on evaluator enforcing proper input expression handling.
- **Study notes:** Distinguish `symhash` (no explicit inner expr print) vs `jhash <expr>` path and how both still return 32-bit host-endian integer output.

## FILE: `sources/base-system/nftables/src/iface.c`
- **Purpose:** Maintains a userspace cache mapping interface names/indexes using rtnetlink dumps via libmnl.
- **Important symbols/configuration:** global `iface_list` + `iface_cache_init`; `iface_cache_update/release`; lookup APIs `nft_if_nametoindex`, `nft_if_indextoname`, iterator `iface_cache_get_next_entry`.
- **Dependencies:** `libmnl`, `linux/rtnetlink.h`, nft netlink error helpers, linked-list utilities.
- **Integration role:** Shared infrastructure for interface-related datatype resolution and output formatting elsewhere in nft userspace.
- **Risks:** Global mutable cache is not synchronized for concurrency; netlink interruptions handled with retry but failures are fatal via `netlink_init_error()`.
- **Study notes:** Check lifecycle assumptions (lazy init + explicit release) and verify callers tolerate zero/NULL on lookup miss.

