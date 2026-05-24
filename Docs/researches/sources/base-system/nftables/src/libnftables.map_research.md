# Research: sources/base-system/nftables/src/libnftables.map

Source group: `group-004180-632ed843f58a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/nftables/src/intervals.c`
- **Purpose:** Canonicalizes set elements into numeric ranges and implements interval merge/delete/overlap behavior (including auto-merge and kernel/user-space reconciliation).
- **Important symbols/config:**
  - `set_automerge()`, `set_delete()`, `set_overlap()`, `set_to_intervals()`, `setelem_to_interval()`.
  - `EXPR_F_KERNEL`, `EXPR_F_REMOVE`, `EXPR_F_INTERVAL_END`, `EXPR_F_INTERVAL_OPEN`.
  - `set->automerge`, `NFT_SET_MAP`, `NFT_DEBUG_SEGTREE`.
- **Dependencies:** `expression.h`, `intervals.h`, `rule.h`, GMP `mpz_*`, list helpers (`list_expr_sort`, `list_splice_sorted`).
- **Integration role:** Sits between parser/evaluator and netlink command emission; transforms/validates interval operations and emits purge/add element commands (`cmd_alloc`) against existing kernel state.
- **Risks:**
  - Complex ownership/list mutation paths (`expr_free`, `list_move`, cloning) are error-prone.
  - Interval semantics differ for kernel-backed vs user-provided elements; subtle ordering bugs can surface.
  - Heavy reliance on correct sort order before merge/delete logic.
- **Study notes:** Track dataflow around `existing_set->init` and `ctx.purge`; these two lists determine what is deleted in kernel vs retained as merged state.

## `sources/base-system/nftables/src/ipopt.c`
- **Purpose:** Defines IPv4 option descriptors/templates and builds/parses extension-header expressions for IP options.
- **Important symbols/config:**
  - Static descriptors: `ipopt_lsrr`, `ipopt_rr`, `ipopt_ssrr`, `ipopt_ra`.
  - Lookup table: `ipopt_protocols[UINT8_MAX]`.
  - APIs: `ipopt_expr_alloc()`, `ipopt_init_raw()`, `ipopt_find_template()`.
  - Unknown fallback template: `ipopt_unknown_template`.
- **Dependencies:** `headers.h`, `expression.h`, `ipopt.h`, kernel IP option constants (`IPOPT_*`).
- **Integration role:** Used by parser/netlink decode paths to map raw IP option tuples `(type, offset, len)` to typed nft expression fields.
- **Risks:**
  - `ipopt_expr_alloc()` dereferences `desc` without null-check after table lookup; invalid `type` can crash if unchecked upstream.
  - Template matching is strict offset/len equality; format drift yields unknown template behavior.
- **Study notes:** `NFT_EXTHDR_F_PRESENT` flips dtype to boolean, so “presence check” expressions serialize/evaluate differently than field reads.

## `sources/base-system/nftables/src/json.c`
- **Purpose:** Central JSON serializer for nftables AST/runtime objects (expr, stmt, rule, set, table, chain, object, flowtable) plus list/monitor output.
- **Important symbols/config:**
  - Generic dispatchers: `expr_print_json()`, `stmt_print_json()`.
  - Large family of `*_expr_json` / `*_stmt_json`.
  - Command entrypoint: `do_command_list_json()`.
  - Metadata injector: `generate_json_metainfo()`.
- **Dependencies:** `jansson`, nft datatypes/templates from many subsystems (`meta`, `rt`, conntrack, NAT, tunnel, etc.).
- **Integration role:** Output layer for CLI/API JSON mode and monitor/echo JSON streams; preserves compatibility quirks (e.g., relational/fib flags, set elem mapping shape).
- **Risks:**
  - Very broad switch logic is regression-prone.
  - Likely bug: in `do_command_list_json()`, `CMD_OBJ_CT_TIMEOUT(S)` case lacks `break` and falls through to `CMD_OBJ_CT_EXPECT(ATIONS)`.
  - Fallback `fmemopen` text rendering can truncate at fixed buffers (1024).
- **Study notes:** Many serializers temporarily alter `octx->flags`; bugs often come from flag leakage if not restored.

## `sources/base-system/nftables/src/libnftables.c`
- **Purpose:** Public libnftables runtime: context lifecycle, parsing (bison/json), evaluation, cache/netlink execution, buffered output/error capture.
- **Important symbols/config:**
  - Context API: `nft_ctx_new/free`, include-path and vars APIs, output/input/debug/optimize setters.
  - Execution API: `nft_run_cmd_from_buffer()`, `nft_run_cmd_from_filename()`.
  - Core pipeline: parse -> optimize -> evaluate -> `nft_netlink()`.
  - Cookie buffering: `nft_ctx_buffer_output/error`, `nft_ctx_get_*_buffer`.
- **Dependencies:** parser/scanner, netlink/mnl, cache, iface cache, error reporting (`erec`), optional fuzzing gates.
- **Integration role:** Main C library boundary used by CLI and external consumers.
- **Risks:**
  - Stateful context reuse requires careful cleanup (scanner, cached vars descriptors, include paths).
  - Netlink batch error-to-command mapping is nontrivial and can misattribute on sequence anomalies.
  - `stdin_to_buffer()` reads full stdin into memory (no upper bound).
- **Study notes:** `nft_run_optimized_file()` runs a dry-run precheck before optimized execution; useful when debugging optimizer effects.

## `sources/base-system/nftables/src/libnftables.map`
- **Purpose:** ELF symbol version script for libnftables exported ABI.
- **Important symbols/config:**
  - `LIBNFTABLES_1` base API, then incremental `LIBNFTABLES_2/3/4`.
  - New APIs layered via inheritance (`} LIBNFTABLES_N;`).
- **Dependencies:** Linker/versioned symbol support.
- **Integration role:** Enforces stable ABI and backwards compatibility for dynamic consumers.
- **Risks:**
  - Exporting/removing symbols without map updates breaks ABI expectations.
  - Version block ordering mistakes can cause runtime loader incompatibilities.
- **Study notes:** New public APIs should be appended in a new version node, not retrofitted into old nodes.

## `sources/base-system/nftables/src/main.c`
- **Purpose:** `nft` CLI frontend: option parsing, context setup, command/file/interactive dispatch.
- **Important symbols/config:**
  - Option tables: `nft_options[]`, `get_optstring()`, `get_options()`.
  - Guards: `nft_options_check()` (options-before-commands), setuid refusal.
  - Dispatch: `nft_run_cmd_from_buffer`, `nft_run_cmd_from_filename`, `cli_init`.
- **Dependencies:** `getopt_long`, libnftables public API, CLI backend.
- **Integration role:** User-facing executable wrapper over libnftables.
- **Risks:**
  - Mutates `optarg` in-place for comma-split debug parsing; relies on writable argv memory.
  - Manual command concatenation into single buffer can hide argument boundary intent.
- **Study notes:** `-D/--define` is intentionally restricted to file mode; this constraint is enforced in main, not in library API.

## `sources/base-system/nftables/src/mergesort.c`
- **Purpose:** Sort utilities for expression lists (set elements), including merge-sort and sorted splice.
- **Important symbols/config:**
  - `list_expr_sort()`, `list_splice_sorted()`.
  - Comparator path: `expr_msort_cmp()` -> `expr_msort_value()` with special handling for range/concat/string/catchall.
- **Dependencies:** list infrastructure, GMP conversion helpers, expression model.
- **Integration role:** Foundational ordering primitive used by interval merge/overlap/delete code.
- **Risks:**
  - Comparator correctness depends on canonical expression shapes.
  - Fixed stack buffer in concat conversion (`char data[512]`) assumes concat byte payload fits.
- **Study notes:** Catchall sorts as max value so wildcard-like items appear last in listing/processing.

## `sources/base-system/nftables/src/meta.c`
- **Purpose:** Meta key/type system: datatypes, parse/print/json hooks, meta expression/statement ops, protocol-context updates.
- **Important symbols/config:**
  - Datatypes: `tchandle_type`, `ifindex_type`, `uid_type`, `gid_type`, `devgroup_type`, `date/day/hour`.
  - Templates: `meta_templates[]` mapping `NFT_META_*` keys to dtype/len/byteorder/token.
  - Expr ops: `meta_expr_ops` (`print/json/cmp/clone/pctx_update/udata`).
  - Statement ops: `meta_stmt_ops`, `meta_stmt_alloc()`.
- **Dependencies:** protocol descriptors, routing symbol tables, iface lookup, time parsing, json hooks.
- **Integration role:** Core semantic layer for `meta` matches/sets and their serialization and netlink udata encoding.
- **Risks:**
  - Time/date parsing includes timezone offset adjustments; easy source of surprising behavior.
  - `meta_expr_pctx_update()` influences protocol inference; wrong updates can cascade to parser/evaluator misinterpretation.
- **Study notes:** Some keys are printed unqualified (`iif`, `oif`, etc.) for UX/backward compatibility.

## `sources/base-system/nftables/src/mini-gmp.c`
- **Purpose:** Vendored minimal GMP implementation (mpn/mpz subset) used when full GMP is unavailable.
- **Important symbols/config:**
  - Implements memory hooks, limb arithmetic, division, conversions, gcd, pow/mod, bit ops, primality, import/export.
  - Public GMP-like API surface (`mpz_*`, `mpn_*`) with internal helper macros.
- **Dependencies:** `mini-gmp.h`, standard C library.
- **Integration role:** Arithmetic backend for big integers across nftables expression/range processing.
- **Risks:**
  - Large, low-level arithmetic code is correctness-sensitive and hard to audit.
  - Performance and side-channel characteristics differ from full GMP.
- **Study notes:** File is upstream mini-gmp import; local modifications should be minimized and well-isolated.

## `sources/base-system/nftables/src/misspell.c`
- **Purpose:** Misspelling helper using edit-distance thresholding to suggest near-matches for tokens.
- **Important symbols/config:**
  - `string_distance()` (Wagner-style edit distance with transposition-like branch).
  - State API: `string_misspell_init()`, `string_misspell_update()`.
  - Adaptive threshold derived from token length.
- **Dependencies:** generic utils/macros (`xzalloc`, `min/max`, `div_round_up`).
- **Integration role:** UX layer for parser/command diagnostics (“did you mean …” style behavior).
- **Risks:**
  - Indexing logic appears suspicious (`a[i]`/`b[j]` while loops run `1..len`), and matrix macro uses `len_b` stride despite allocating `(len_b + 1)` columns; both suggest potential off-by-one/addressing defects.
  - Full DP matrix allocation is O(len_a*len_b) memory.
- **Study notes:** Thresholding is intentionally forgiving for short length deltas; good place to tune false-positive/false-negative suggestion behavior.

