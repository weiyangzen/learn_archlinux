# Research: sources/base-system/nftables/include/sctp_chunk.h

Source group: `group-004167-69d92b4fa06c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/nftables/include/afl++.h`
- **Purpose:** Declares fuzzing execution stages for nftables builds with fuzz support.
- **Important symbols/config:** `enum nft_afl_fuzzer_stage` (`DISABLED`, `PARSER`, `EVALUATION`, `NETLINK_RO`, `NETLINK_RW`).
- **Dependencies/integration:** Includes `libnftables.h`; stage value is stored in `struct nft_ctx` (see `nftables.h` under `HAVE_FUZZER_BUILD`).
- **Risks/study notes:** Stage gating is safety-critical; `NETLINK_RW` can mutate kernel state, so test harnesses must control stage transitions explicitly.

## `sources/base-system/nftables/include/cache.h`
- **Purpose:** Defines cache layers and cache/filter APIs for tables/chains/sets/rules/objects/flowtables.
- **Important symbols/config:** `enum cache_level_bits`, `enum cache_level_flags` (`NFT_CACHE_FULL`, `NFT_CACHE_REFRESH`, `NFT_CACHE_UPDATE`, etc.), `struct nft_cache`, `struct nft_cache_filter`, `NFT_CACHE_HSIZE`, `djb_hash()`.
- **Dependencies/integration:** Uses internal `list.h`; tied to command evaluation (`nft_cache_evaluate/update`) and netlink list/update flows.
- **Risks/study notes:** Bitflag composition and high-bit control flags (`1<<27..31`) are easy to misuse; cache invalidation correctness and hash/filter collision behavior are key review areas.

## `sources/base-system/nftables/include/cli.h`
- **Purpose:** Exposes CLI initialization/teardown surface.
- **Important symbols/config:** `cli_init()` is conditional on `HAVE_LIBREADLINE || HAVE_LIBEDIT || HAVE_LIBLINENOISE`; fallback returns `-1`.
- **Dependencies/integration:** Depends on `struct nft_ctx`; front-end entrypoint for interactive mode.
- **Risks/study notes:** Callers must handle non-interactive builds gracefully when `cli_init` is stubbed.

## `sources/base-system/nftables/include/cmd.h`
- **Purpose:** Command-level helpers for netlink error mapping and command expansion/collapse behavior.
- **Important symbols/config:** `cmd_add_loc`, `nft_cmd_error`, `nft_cmd_collapse_elems`, `nft_cmd_expand`.
- **Dependencies/integration:** Bridges `struct cmd`, netlink headers (`nlmsghdr`), and parser/eval locations.
- **Risks/study notes:** Element collapse/expand transforms command semantics; location mapping must stay aligned with netlink extack offsets for actionable errors.

## `sources/base-system/nftables/include/ct.h`
- **Purpose:** Conntrack expression/statement type definitions and constructors.
- **Important symbols/config:** `struct ct_template`, `ct_templates[__NFT_CT_MAX]`, allocators (`ct_expr_alloc`, `notrack_stmt_alloc`, `flow_offload_stmt_alloc`), ct datatype exports.
- **Dependencies/integration:** Uses expression/proto context and statement ops; drives parser tokens to typed ct AST nodes.
- **Risks/study notes:** Direction (`int8_t`) and key/type coupling are subtle; verify byteorder/length expectations for each ct key template.

## `sources/base-system/nftables/include/datatype.h`
- **Purpose:** Core nftables type system (enum IDs, runtime type descriptors, symbol tables, parse/print/json hooks).
- **Important symbols/config:** `enum datatypes`, `struct datatype`, `TYPE_BITS/TYPE_MASK`, `parse_ctx`, symbol table APIs, concat/set datatype allocators.
- **Dependencies/integration:** Central dependency for expressions, parser, protocol descriptors, JSON, printing, and eval type checking.
- **Risks/study notes:** `datatype_equal` compares only numeric type ID (not size/byteorder details); dynamic type refcount (`alloc/refcnt`) and concat encoding (`concat_subtype_add/id`) deserve careful lifecycle auditing.

## `sources/base-system/nftables/include/dccpopt.h`
- **Purpose:** DCCP option parsing/expression support declarations.
- **Important symbols/config:** Wire option IDs (`enum dccpopt_types`), field IDs, bounds (`DCCPOPT_TYPE_MIN/MAX`), expr/raw init helpers.
- **Dependencies/integration:** Ext-header subsystem integration via `exthdr_desc`; used by parser for DCCP option selectors.
- **Risks/study notes:** Raw offset/length init must match on-wire layout; malformed option lengths are a likely parser/eval edge case.

## `sources/base-system/nftables/include/erec.h`
- **Purpose:** Error record model and queue/print APIs.
- **Important symbols/config:** `struct error_record`, severities (`EREC_INFORMATIONAL/WARNING/ERROR`), `EREC_LOCATIONS_MAX`, macros `error()`/`warning()`.
- **Dependencies/integration:** Used across parser/eval/netlink for diagnostics; location printing helpers support file/buffer/netlink origins.
- **Risks/study notes:** Multi-location error composition is limited to 3 locations; message ownership (`char *msg`) and queue lifetime need consistency to avoid leaks/UAF.

## `sources/base-system/nftables/include/expression.h`
- **Purpose:** Defines expression AST, operators, flags, per-type ops vtable, and all expression constructors/utilities.
- **Important symbols/config:** `enum expr_types`, `enum ops`, `struct expr_ops`, `struct expr` union layout, recursion limits (`NFT_MAX_EXPR_RECURSION`), flags (`EXPR_F_*`).
- **Dependencies/integration:** Hub between datatype/proto/payload/exthdr/meta/ct/etc.; consumed by parser, evaluator, optimizer, netlink linearization.
- **Risks/study notes:** Highly complex tagged union with shared fields; refcount/ownership rules and type/byteorder promotion are primary correctness risks.

## `sources/base-system/nftables/include/exthdr.h`
- **Purpose:** IPv6/transport extension-header descriptor model and expression helpers.
- **Important symbols/config:** `struct exthdr_desc`, descriptor IDs (`EXTHDR_DESC_*`), field enums per header class, lookup/init/template-match APIs.
- **Dependencies/integration:** Pulls in `proto.h`, plus option-specific modules (`tcpopt.h`, `ipopt.h`, `dccpopt.h`); used by parser and payload dependency logic.
- **Risks/study notes:** Descriptor/template arrays are fixed-size; unknown/raw op handling and flag semantics (`nft_exthdr_op`) need close compatibility checks with kernel expectations.

## `sources/base-system/nftables/include/fib.h`
- **Purpose:** FIB expression interface.
- **Important symbols/config:** `fib_expr_alloc`, `fib_result_str`, exported datatype `fib_addr_type`.
- **Dependencies/integration:** Expression layer + netfilter FIB key/result enums.
- **Risks/study notes:** `flags/result` combinations drive behavior; invalid combos should be validated during evaluation.

## `sources/base-system/nftables/include/gmputil.h`
- **Purpose:** Abstraction layer over GMP/mini-gmp plus nft-specific integer/byteorder helpers.
- **Important symbols/config:** fallback `gmp_vfprintf`, byte/word-order enums, import/export wrappers with asserts, numeric getters, byteorder switch helpers.
- **Dependencies/integration:** Used heavily by datatype/expression/netlink serialization paths.
- **Risks/study notes:** Width/endianness mismatches can silently corrupt values; assert-based length guards rely on non-zero `len` invariants upstream.

## `sources/base-system/nftables/include/hash.h`
- **Purpose:** Constructor declaration for hash expressions.
- **Important symbols/config:** `hash_expr_alloc(loc, modulus, seed_set, seed, offset, type)`.
- **Dependencies/integration:** Tied to expression AST and `enum nft_hash_types`.
- **Risks/study notes:** Modulus/offset/seed semantics are sensitive for deterministic behavior and kernel parity.

## `sources/base-system/nftables/include/headers.h`
- **Purpose:** Local protocol header structs/constants not always provided by system headers.
- **Important symbols/config:** TCP flags enum, DCCP/SCTP/ARP/IPv6/VLAN and mobility/routing header structs, fallback `IPPROTO_*` defines.
- **Dependencies/integration:** Shared low-level protocol metadata for parser/proto/exthdr modules.
- **Risks/study notes:** Bitfield layout and packed structs are ABI-sensitive across compilers/endianness; treat as wire-format contracts.

## `sources/base-system/nftables/include/iface.h`
- **Purpose:** Interface name/index cache model and conversion wrappers.
- **Important symbols/config:** `struct iface`, `nft_if_nametoindex`, `nft_if_indextoname`, cache update/release/iterator.
- **Dependencies/integration:** Uses `net/if.h` and `list.h`; likely supports meta/printing and monitor output resolution.
- **Risks/study notes:** Cache staleness vs. system interface churn can affect lookups; thread-safety assumptions are not visible here.

## `sources/base-system/nftables/include/intervals.h`
- **Purpose:** Set interval management API (automerge/delete/overlap/conversion).
- **Important symbols/config:** `set_automerge`, `set_delete`, `set_overlap`, `set_to_intervals`, `setelem_to_interval`.
- **Dependencies/integration:** Works with set/expr/cmd/error messaging during evaluation and set element operations.
- **Risks/study notes:** Interval normalization is correctness-critical for set semantics; edge handling around boundaries/catchall is a common bug source.

## `sources/base-system/nftables/include/ipopt.h`
- **Purpose:** IPv4 option expression helpers and protocol mapping.
- **Important symbols/config:** `ipopt_expr_alloc`, `ipopt_init_raw`, `ipopt_find_template`, `ipopt_fields`, `ipopt_protocols[UINT8_MAX]`.
- **Dependencies/integration:** Couples to `proto/exthdr/statement` layers.
- **Risks/study notes:** Unknown option handling (`set_unknown`) and offset/len matching must be robust against malformed options.

## `sources/base-system/nftables/include/json.h`
- **Purpose:** JSON parse/print/monitor interfaces, with full-feature and stubbed builds.
- **Important symbols/config:** `HAVE_LIBJANSSON` gate, `JSON_SCHEMA_VERSION`, many `*_json` serializers, JSON import APIs, monitor JSON printers, echo JSON helpers.
- **Dependencies/integration:** Cross-cuts expressions/statements/rules/netlink monitor; fallback stubs return `NULL`/`-EINVAL`/`-1`.
- **Risks/study notes:** Behavior differs sharply by build flag; callers must check return values when JSON support is absent.

## `sources/base-system/nftables/include/list.h`
- **Purpose:** Linux-style intrusive doubly-linked list + hlist utility implementation.
- **Important symbols/config:** `struct list_head`, `list_*` ops/macros, iteration macros, `struct hlist_head/node`, `container_of`.
- **Dependencies/integration:** Foundational container utility used across nearly all nftables structs.
- **Risks/study notes:** Unsafe iteration/removal misuse can corrupt lists; macro-based typing relies on GNU extensions (`typeof`) and strict embedding patterns.

## `sources/base-system/nftables/include/meta.h`
- **Purpose:** Meta key expression/statement templates and related types.
- **Important symbols/config:** `struct meta_template`, `meta_templates[]`, `meta_expr_alloc`, `meta_key_parse`, meta datatypes (`ifname_type`, `uid_type`, etc.), `lhs_is_meta_hour`.
- **Dependencies/integration:** Used by parser/eval/statement printing for packet meta fields.
- **Risks/study notes:** Meta key-to-datatype/len mapping must stay synced with kernel key semantics.

## `sources/base-system/nftables/include/mini-gmp.h`
- **Purpose:** Vendored minimal GMP-compatible public API (fallback bignum backend).
- **Important symbols/config:** Full `mpz_*` and `mpn_*` subset declarations, memory hooks, import/export APIs, `mp_limb_t` model.
- **Dependencies/integration:** Used when `HAVE_LIBGMP` is off via `gmputil.h`.
- **Risks/study notes:** ABI/API compatibility with real GMP is partial by design; performance and corner-case behavior should be validated for large-number-heavy workloads.

## `sources/base-system/nftables/include/misspell.h`
- **Purpose:** String misspelling distance tracking helper interface.
- **Important symbols/config:** `struct string_misspell_state { min_distance, obj }`, init/update APIs.
- **Dependencies/integration:** Likely used for fuzzy suggestions in parser/symbol lookup diagnostics.
- **Risks/study notes:** Distance algorithm details are hidden; tie-breaking/object selection behavior should be checked in implementation.

## `sources/base-system/nftables/include/mnl.h`
- **Purpose:** libmnl-facing transaction API for nftables netlink operations.
- **Important symbols/config:** socket open, sequence/genid helpers, `struct mnl_err`, batching APIs, per-object add/del/dump/get calls, event listener, `nft_mnl_talk`.
- **Dependencies/integration:** Bridges high-level commands to netlink I/O via libmnl/libnftnl and `netlink_ctx`.
- **Risks/study notes:** Batch boundaries/seqnum tracking and extack error correlation are critical; partial failures need careful error-list handling.

## `sources/base-system/nftables/include/netlink.h`
- **Purpose:** Core netlink parse/linearize/delinearize contracts and context structures.
- **Important symbols/config:** `struct netlink_ctx`, `netlink_parse_ctx`, register/data helpers, list/dump/delinearize APIs for all object types, error helpers/macros, monitor structs, linearize context and expr-location map.
- **Dependencies/integration:** Central integration point between AST (`rule/stmt/expr`) and kernel ABI (`libnftnl`, nf_tables netlink).
- **Risks/study notes:** Register sizing/padding math and expression-location mapping are fragile; ABI mismatch paths call hard-fail helpers (`__netlink_abi_error`).

## `sources/base-system/nftables/include/nft.h`
- **Purpose:** Small common base header for config/std includes and utility macro.
- **Important symbols/config:** `free_const(ptr)` intentionally casts away const for deallocation.
- **Dependencies/integration:** Included widely to normalize base types/config.
- **Risks/study notes:** `free_const` is convenient but can hide ownership design issues if overused.

## `sources/base-system/nftables/include/nftables.h`
- **Purpose:** Top-level internal context model for parser/input/output/cache/runtime state.
- **Important symbols/config:** `struct nft_ctx`, `input_ctx`, `output_ctx`, many output/input flag helpers, `location`/`input_descriptor` types, include depth limit, init/exit table helpers, printing APIs, exit codes.
- **Dependencies/integration:** Anchors virtually all subsystems (parser, evaluator, cache, netlink, JSON, CLI, fuzz stage).
- **Risks/study notes:** `nft_ctx` is state-dense; lifetime/order of init/teardown across subsystems is a key stability concern.

## `sources/base-system/nftables/include/numgen.h`
- **Purpose:** Number-generator expression constructor declaration.
- **Important symbols/config:** `numgen_expr_alloc(loc, type, until, offset)`.
- **Dependencies/integration:** Expression AST + nft kernel numgen enums.
- **Risks/study notes:** Parameter naming (`until`) vs. kernel modulo semantics should be confirmed in implementation/tests.

## `sources/base-system/nftables/include/osf.h`
- **Purpose:** OS fingerprint expression and fingerprint-load hooks.
- **Important symbols/config:** `osf_expr_alloc`, `nfnl_osf_load_fingerprints(ctx, del)`.
- **Dependencies/integration:** Expression layer + netlink context.
- **Risks/study notes:** External fingerprint database loading/deletion behavior may depend on kernel/module availability.

## `sources/base-system/nftables/include/owner.h`
- **Purpose:** Program owner lookup helper declaration.
- **Important symbols/config:** `get_progname(uint32_t portid)`.
- **Dependencies/integration:** Likely used in monitor/event reporting to map netlink port IDs.
- **Risks/study notes:** Returned string ownership/lifetime is unspecified here; check implementation before reuse/free.

## `sources/base-system/nftables/include/parser.h`
- **Purpose:** Parser/scanner state definitions and parse/scanner API surface.
- **Important symbols/config:** `struct parser_state`, start-condition enum (`PARSER_SC_*`), scope nesting limits, scanner include/push/pop APIs, `str_preprocess`.
- **Dependencies/integration:** Ties lexer/parser machinery to nft context, scope handling, command/message lists.
- **Risks/study notes:** Start-condition stack management and include-depth interactions are common parser bug points.

## `sources/base-system/nftables/include/payload.h`
- **Purpose:** Payload expression APIs plus protocol dependency tracking and normalization helpers.
- **Important symbols/config:** payload alloc/raw init, dependency generators (`payload_gen_dependency`, `exthdr_gen_dependency`), `struct payload_dep_ctx`, merge/trim/expand/complete APIs.
- **Dependencies/integration:** Works with proto context and statement generation during evaluation and optimization/postprocess.
- **Risks/study notes:** Dependency correctness determines implicit protocol guards; trimming/merging logic can change rule semantics if context is wrong.

## `sources/base-system/nftables/include/profiling.h`
- **Purpose:** Optional profiling/signalfd hooks.
- **Important symbols/config:** `BUILD_PROFILING` gated `get_signalfd`/`check_signalfd`; stubs otherwise.
- **Dependencies/integration:** Runtime instrumentation path only.
- **Risks/study notes:** Non-profiling builds silently no-op; callers must tolerate `-1` fd and no checks.

## `sources/base-system/nftables/include/proto.h`
- **Purpose:** Protocol description framework: header templates, protocol graph, context tracking, and field enums.
- **Important symbols/config:** `enum proto_bases`, `struct proto_hdr_template`, `struct proto_desc`, `struct proto_ctx`, protocol/link macros, many protocol/field enums and exported descriptors.
- **Dependencies/integration:** Core to payload/exthdr/meta parsing/eval; resolves layered protocol semantics and dependency checks.
- **Risks/study notes:** Large static descriptor graph must stay consistent (offsets/lens/upper links); ambiguous context detection APIs are critical for preventing invalid mixed-protocol matches.

## `sources/base-system/nftables/include/rt.h`
- **Purpose:** Routing expression templates and constructors.
- **Important symbols/config:** `struct rt_template`, `rt_templates[]`, `rt_expr_alloc`, `rt_expr_update_type`, `realm_type`.
- **Dependencies/integration:** Expression/proto context integration for `rt` keys.
- **Risks/study notes:** `invalid` template flag implies deferred validation behavior; type updates depend on protocol context correctness.

## `sources/base-system/nftables/include/rule.h`
- **Purpose:** Main domain model for handles/scopes/symbols/tables/chains/rules/sets/objects/flowtables/commands/eval context.
- **Important symbols/config:** Massive set of structs (`handle`, `table`, `chain`, `rule`, `set`, `obj`, `flowtable`, `cmd`, `eval_ctx`), command/object enums (`cmd_ops`, `cmd_obj`), alloc/free/lookup/evaluate/do_command APIs.
- **Dependencies/integration:** Central AST and command orchestration layer; interfaces with parser, evaluator, cache, payload/expr/stmt, and netlink execution.
- **Risks/study notes:** High coupling and complex ownership (refcounts + intrusive lists + nested unions) make lifecycle bugs likely; command object/op combinations should be validated systematically.

## `sources/base-system/nftables/include/sctp_chunk.h`
- **Purpose:** SCTP chunk extension-header expression metadata and constructors.
- **Important symbols/config:** wire chunk type enum, per-chunk field enums, alloc/raw init helpers, protocol name lookup.
- **Dependencies/integration:** Exthdr/proto expression stack for SCTP deep inspection.
- **Risks/study notes:** Field offsets vary by chunk type; parser must enforce chunk-type/field compatibility.

## `sources/base-system/nftables/include/socket.h`
- **Purpose:** Socket expression templates and allocator.
- **Important symbols/config:** `struct socket_template`, `socket_templates[]`, `socket_expr_alloc`.
- **Dependencies/integration:** Expression layer + nft socket key enums.
- **Risks/study notes:** `level` parameter impacts semantic interpretation; ensure parser restrictions match kernel capabilities.

## `sources/base-system/nftables/include/statement.h`
- **Purpose:** Full statement AST model, per-statement payload structs, ops vtable, constructors, and evaluation helpers.
- **Important symbols/config:** `enum stmt_types`, `struct stmt_ops`, `struct stmt`, numerous specialized stmt structs (`nat`, `ct`, `map`, `xt`, etc.), alloc/eval/free/print APIs.
- **Dependencies/integration:** Pairs with expression/rule evaluation and JSON printers; terminal/stateful behavior flagged via `stmt_flags`.
- **Risks/study notes:** Tagged-union correctness is critical; many statement types carry optional expressions/flags that must be validated for family/protocol compatibility.

## `sources/base-system/nftables/include/tcpopt.h`
- **Purpose:** TCP option expression support declarations and option field enums.
- **Important symbols/config:** alloc/init/find-template APIs, wire kind enum (`TCPOPT_KIND_*`), internal SACK extensions (`>=256`), per-option field enums, `tcpopt_protocols`.
- **Dependencies/integration:** Exthdr/proto/statement integration for TCP option matching/modification.
- **Risks/study notes:** Option-length parsing and multi-SACK synthetic fields are subtle; bounds and raw offset checks are important.

## `sources/base-system/nftables/include/trace.h`
- **Purpose:** Netlink trace event callback declaration.
- **Important symbols/config:** `netlink_events_trace_cb(nlh, type, monh)`.
- **Dependencies/integration:** Hooks into monitor/event subsystem via `netlink_mon_handler`.
- **Risks/study notes:** Callback contract must align with event listener dispatch and message type filtering.

## `sources/base-system/nftables/include/tunnel.h`
- **Purpose:** Tunnel key expression templates, parser key parse helper, and allocator.
- **Important symbols/config:** `struct tunnel_template`, `tunnel_templates[]`, `tunnel_key_parse`, `tunnel_expr_alloc`, `tunnel_expr_ops`.
- **Dependencies/integration:** Expression/datatype integration for tunnel metadata matching.
- **Risks/study notes:** Key parsing/user token mapping likely a frequent UX/error-path area; ensure key coverage matches kernel-supported tunnel keys.

## `sources/base-system/nftables/include/utils.h`
- **Purpose:** Shared utility macros/functions: assertions, build checks, container helpers, allocation wrappers, rounding/bit ops, debug helpers.
- **Important symbols/config:** `container_of`, `assert_refcount_safe`, `BUG`, `SNPRINTF_BUFFER_SIZE`, endian-aware `constant_data_ptr`, allocation APIs (`xmalloc/xzalloc/...`), `fls`.
- **Dependencies/integration:** Foundational support layer used by most modules.
- **Risks/study notes:** Macro-heavy code can hide side effects and type pitfalls; `BUG` aborts process, so use should remain exceptional.

## `sources/base-system/nftables/include/xfrm.h`
- **Purpose:** XFRM expression template and allocator interface.
- **Important symbols/config:** `struct xfrm_template`, `xfrm_templates[__NFT_XFRM_KEY_MAX]`, `xfrm_expr_alloc`.
- **Dependencies/integration:** Expression + nft xfrm key enums for IPsec metadata matching.
- **Risks/study notes:** Direction/spnum/key combinations need strict validation against kernel accepted combinations.

## `sources/base-system/nftables/include/xt.h`
- **Purpose:** xtables compatibility hooks for translation, parse, destroy, and postprocess.
- **Important symbols/config:** `xt_stmt_xlate`, `xt_stmt_destroy`, netlink parse helpers for target/match, conditional `stmt_xt_postprocess` under `HAVE_LIBXTABLES`.
- **Dependencies/integration:** Bridge between nft AST and legacy xtables match/target extensions.
- **Risks/study notes:** Feature availability depends on build flag; no-op postprocess in non-xtables builds can change behavior/diagnostics expectations.

