# Research: sources/base-system/nftables/tests/shell/testcases/bogons/nft-f/evaluate_conflict_resolution_gen_dependency_base_ll_hdr_assert

Source group: `group-004210-1404105233c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `add_to_a_set_crash`
- Purpose: Stress dynamic set updates where a rule both looks up and adds into the same set.
- Important symbols/configuration: `set candidates_ipv4` with concatenated key `ipv4_addr . inet_service`, `flags dynamic,timeout`, `add @candidates_ipv4 { ... timeout 1s }`.
- Dependencies: Set evaluator, concat key typing, timeout-capable set backend.
- Integration role: Negative parser/evaluator regression for stateful set mutation paths.
- Risks/study notes: Re-entrancy/order-of-evaluation bugs when reading and writing one set in one expression.

### `asan_out_of_bounds_read_with_long_chain`
- Purpose: Trigger boundary issues with extremely long chain identifiers and self-referential jump.
- Important symbols/configuration: Overlong chain name used in `add chain` and `jump`.
- Dependencies: Lexer/parser token length handling, symbol table lookup, rule serialization.
- Integration role: ASAN-targeted crash reproducer for name-length handling.
- Risks/study notes: OOB reads from fixed-size buffers or truncation inconsistencies across parse/eval layers.

### `asan_stack_buffer_overrun_in_netlink_gen_range`
- Purpose: Exercise malformed range-like map values in redirect statement generation.
- Important symbols/configuration: `redirect to :tcp dport map { 83 : 80/3, 84 :4 }`.
- Dependencies: NAT redirect statement evaluator, netlink range emission.
- Integration role: ASAN reproducer for generator-side stack overwrite.
- Risks/study notes: Mixed numeric/range syntax can bypass early type checks and fail late in netlink encoding.

### `basechain_bad_policy`
- Purpose: Validate rejection of invalid base-chain policy constant.
- Important symbols/configuration: `define MY_POLICY = deny` then `policy $MY_POLICY`.
- Dependencies: Macro expansion, policy enum validation.
- Integration role: Negative semantic test for policy parsing/evaluation.
- Risks/study notes: Accepting unknown policy strings can corrupt chain metadata assumptions.

### `binop_with_different_basetype_assert`
- Purpose: Force binary op with incompatible basetypes.
- Important symbols/configuration: `oifname set ip9dscp << 26 | 0x10`.
- Dependencies: Expression type system, bitwise op validator.
- Integration role: Assert/regression guard for dtype mismatch handling.
- Risks/study notes: Missing dtype normalization can cause assertion failures instead of clean errors.

### `bitwise_masklen_assert`
- Purpose: Stress bitwise/mask parsing inside concatenated vmap key.
- Important symbols/configuration: `udp length . @th,160,138 vmap { ... &131303... : accept }`.
- Dependencies: Payload slicing, concat expression evaluator, mask-length checks.
- Integration role: Bogon input for evaluator robustness.
- Risks/study notes: Large raw constants plus odd bit lengths can expose signedness/width bugs.

### `byteorder_conversion_assert`
- Purpose: Probe invalid byteorder/address-like literals in `ct helper` context.
- Important symbols/configuration: Malformed strings like `"2.2.2.2.3*1"/80`.
- Dependencies: Tokenizer for quoted literals, address parser, conversion helpers.
- Integration role: Negative parse/type-conversion test.
- Risks/study notes: Conversion code may assert on malformed dotted-quad-like strings.

### `byteorder_switch_stack_overflow`
- Purpose: Stress byteorder switching with large concatenated payload constants in vmap.
- Important symbols/configuration: `udp length . @th,260,118 vmap { ... goto ... }`.
- Dependencies: Byteorder conversion, payload extraction, verdict map codegen.
- Integration role: Stack-overflow regression input.
- Risks/study notes: Deep temporary structures in conversion path may overflow stack.

### `cmd_is_null_on_free`
- Purpose: Fuzzed malformed input aimed at parser/free-path robustness.
- Important symbols/configuration: Heavily corrupted tokens and partial table/set constructs.
- Dependencies: Error recovery, AST cleanup/free routines.
- Integration role: Crash reproducer for cleanup of partially built command objects.
- Risks/study notes: Null deref/double free when teardown assumes fully initialized parse nodes.

### `counter_objref_crash`
- Purpose: Test invalid counter object reference syntax in rule statement.
- Important symbols/configuration: `counter name ip saddr bytes 1.1.1. 1024`.
- Dependencies: Counter object reference parser, statement argument typing.
- Integration role: Negative test for object-ref parse/eval.
- Risks/study notes: Misparsed object name vs expression may lead to wrong node kinds and crash.

### `ct_helper_yystate_underflow`
- Purpose: Hit parser state-machine underflow with malformed `ct helper` blocks and chain spec.
- Important symbols/configuration: Broken helper declarations, corrupted `chain input` line.
- Dependencies: Bison/yacc parser state transitions (`yy*`), recovery productions.
- Integration role: Parser hardening regression.
- Risks/study notes: Underflow in parser stacks during error recovery on near-valid grammar.

### `ct_timeout_memleak`
- Purpose: Exercise malformed `ct timeout` policy map to ensure no leak on semantic failure.
- Important symbols/configuration: Corrupted timeout keys like `estabQisheestablished`.
- Dependencies: Conntrack timeout object parser and policy validator.
- Integration role: Memory-leak regression on object construction error path.
- Risks/study notes: Partial policy entries can allocate nested objects that are not released.

### `ct_timeout_memleak_objfree`
- Purpose: Validate object cleanup on truncated `ct timeout` definition.
- Important symbols/configuration: Incomplete block ending after `policy = { close : 12s }`.
- Dependencies: Block parser, object finalization/free path.
- Integration role: Leak/objfree error-path regression.
- Risks/study notes: EOF during object parse may skip destructor path.

### `define_policy_assert`
- Purpose: Stress macro definition placement and policy resolution in incomplete chain declaration.
- Important symbols/configuration: `define p = foo` then `policy $p` in malformed chain block.
- Dependencies: Preprocessor scope rules, policy validator.
- Integration role: Assert regression for macro-expanded policy symbols.
- Risks/study notes: Bad parse ordering can evaluate undefined chain context.

### `delete_nonexistant_object_crash`
- Purpose: Ensure deleting unknown object fails gracefully.
- Important symbols/configuration: `delete quota a b`.
- Dependencies: Command dispatcher, object lookup by family/table/name.
- Integration role: Negative CLI operation test.
- Risks/study notes: Null lookup results must not reach object-specific teardown.

### `double-free-on-binop-dtype_assert`
- Purpose: Reproduce dtype/binop failure path that previously double-freed nodes.
- Important symbols/configuration: Invalid raw constant in vmap plus intentional `jump noexist`.
- Dependencies: Binop typing, rule commit rollback, jump target resolution.
- Integration role: Memory-safety regression on multi-error rollback path.
- Risks/study notes: Two failing phases (expr typing + chain lookup) can free shared AST twice.

### `dup_fwd_ranges`
- Purpose: Validate range handling in `fwd`/`dup` and device-qualified dup.
- Important symbols/configuration: `define dev = "1"-"2"`, `fwd to 1-2`, `dup to 1-2 device $dev`.
- Dependencies: Forward/dup statement parser, range type compatibility.
- Integration role: Negative semantics for endpoint/device range combinations.
- Risks/study notes: Numeric vs interface-name range coercion may hit undefined conversions.

### `dynamic-stack-buffer-overflow_gen_prefix`
- Purpose: Trigger overflow via malformed prefix length in mapped value.
- Important symbols/configuration: `map { 192.168.0.1 : 0x000/0001 }` assigned to `tcp dport`.
- Dependencies: Prefix parser, map value type checks, code generator.
- Integration role: Stack-overflow regression around prefix generation.
- Risks/study notes: Prefix notation on scalar/non-prefix types should fail early.

### `empty_geneve_definition_crash`
- Purpose: Verify empty tunnel definition is rejected without crash.
- Important symbols/configuration: `tunnel geneve-t { }`.
- Dependencies: Tunnel object parser, mandatory attribute validation.
- Integration role: Negative test for tunnel declaration completeness.
- Risks/study notes: Empty tunnel bodies can produce null sub-objects accessed later.

### `evaluate_conflict_resolution_gen_dependency_base_ll_hdr_assert`
- Purpose: Exercise protocol dependency resolution (`ip6 nexthdr comp udp dport`).
- Important symbols/configuration: Mixed extension-header comparison with transport field access.
- Dependencies: Dependency graph for header availability, expression conflict resolver.
- Integration role: Assert regression in dependency generation.
- Risks/study notes: Incorrect header progression may allow invalid field access and assert.

### `exthdr_with_range_bug`
- Purpose: Test extension-header option assignment with range value.
- Important symbols/configuration: `ip option ra set 0-1`.
- Dependencies: Exthdr expression typing, range literal validator.
- Integration role: Bug reproducer for exthdr set semantics.
- Risks/study notes: Range values on scalar option fields should be type-rejected, not miscompiled.

### `flowtable-no-priority-crash`
- Purpose: Ensure incomplete flowtable spec (missing hook/priority) fails safely.
- Important symbols/configuration: `flowtable f { devices = { lo } }`.
- Dependencies: Flowtable declaration parser and required field checks.
- Integration role: Negative declaration test.
- Risks/study notes: Partially initialized flowtable structs may crash during finalize/listing.

### `flowtable-parser-err-memleak`
- Purpose: Leak check on invalid flowtable hook target.
- Important symbols/configuration: `hook enoent priority filter + 10`.
- Dependencies: Hook name parser, arithmetic priority expression, cleanup paths.
- Integration role: Parser error-path memleak regression.
- Risks/study notes: Unknown hook token after allocations can bypass frees.

### `huge_binop_expr_chain_crash`
- Purpose: Stress deeply chained binary XOR expression.
- Important symbols/configuration: Very long `meta oifname^a^b^...^9`.
- Dependencies: Expression tree builder, recursion depth/stack usage.
- Integration role: Crash/DoS regression for oversized expression chains.
- Risks/study notes: Parser/evaluator recursion can overflow stack or exhaust memory.

### `huge_chain_name_assert`
- Purpose: Validate handling of oversized jump target names in verdict map.
- Important symbols/configuration: `goto` with extremely long chain name.
- Dependencies: Symbol storage, chain name length enforcement, vmap verdict typing.
- Integration role: Assert regression for chain identifier bounds.
- Risks/study notes: Length truncation mismatch between parse and lookup paths.

### `huge_chain_name_define_assert`
- Purpose: Same long-name boundary case via macro expansion.
- Important symbols/configuration: `define huge = rrrrr...` then `jump $huge`.
- Dependencies: Macro expansion buffer limits, chain lookup.
- Integration role: Regression ensuring preprocessor path enforces same limits.
- Risks/study notes: Expanded tokens may bypass direct lexical length checks.

### `huge_chain_prio`
- Purpose: Stress huge/garbled priority token in base chain declaration.
- Important symbols/configuration: `priority srcnDDDD...#DDDD...`.
- Dependencies: Priority parser, integer/symbolic conversion, error recovery.
- Integration role: Robustness test for malformed priorities.
- Risks/study notes: Overlong malformed priority fields can trigger parser overrun/assert.

### `huge_shift_assert`
- Purpose: Validate shift-width bounds for bit operations.
- Important symbols/configuration: `meta mark >> 88888888888888888888`.
- Dependencies: Integer constant parser, shift operator semantic checks.
- Integration role: Assert regression for oversized shift counts.
- Risks/study notes: Width > type bits must yield diagnostic, not UB/assert.

### `icmp_reject_type_uint8_assert`
- Purpose: Check reject ICMP type range validation.
- Important symbols/configuration: `reject with icmp 512`.
- Dependencies: ICMP type parser and uint8 bounds check.
- Integration role: Negative semantic test.
- Risks/study notes: Out-of-range constants may wrap if not validated strictly.

### `include-device`
- Purpose: Ensure include of special device path is handled safely.
- Important symbols/configuration: `include "/dev/null"`.
- Dependencies: Include-file loader, path handling.
- Integration role: Parser/input-source integration check.
- Risks/study notes: Device files can produce empty/stream behavior unlike regular files.

### `invalid_basetype_verdict_assert`
- Purpose: Catch invalid map value type used where verdict expected.
- Important symbols/configuration: Map type `... : ipv4_addr . verdict`, used by `dnat ... map @m`.
- Dependencies: Concat datatype validator, NAT target type checking.
- Integration role: Assert regression for invalid verdict basetype composition.
- Risks/study notes: Mixed data/verdict tuple may confuse code paths expecting pure verdict or pure data.

### `invalid_data_expr_type_range_value_2_assert`
- Purpose: Validate range elements for complex `typeof` keys and duplicate map definitions.
- Important symbols/configuration: `typeof udp length . @ih,32,32 : verdict`, elements with `1-10 . 0xa`.
- Dependencies: `typeof` key inference, range typing, duplicate object name merge checks.
- Integration role: Negative test for data-expression range typing.
- Risks/study notes: Duplicate map declarations with changed flags can cause transactional merge inconsistencies.

### `invalid_data_expr_type_range_value_assert`
- Purpose: Check map element syntax/type validity plus conflicting redefinition.
- Important symbols/configuration: First map has element missing `key : value`; second adds interval CIDR key.
- Dependencies: Map element parser, object redefinition rules.
- Integration role: Semantic error-path regression.
- Risks/study notes: Partial first definition may leak/poison second-definition merge.

### `invalid_mapping_expr_binop_assert`
- Purpose: Fuzzed malformed mapping/binop statement.
- Important symbols/configuration: Corrupted token stream `xy mame ip saddr map h& p p`.
- Dependencies: Lexer robustness, mapping-expression parser.
- Integration role: Parser hardening case.
- Risks/study notes: Garbage around `map` and binop operator can trigger invalid AST node assumptions.

### `invalid_range_expr_type_binop`
- Purpose: Exercise invalid range endpoints and catch-all usage in interval map.
- Important symbols/configuration: `1&.141.0.1 - 192.168.0.2` and `10.141.0.0, * : ...`.
- Dependencies: Range expression typing, interval element semantics.
- Integration role: Negative test for range parser/type checker.
- Risks/study notes: Mixed bad token/range/catch-all can stress multiple recovery branches.

### `invalid_range_expression_type_catch-all_set_element_assert`
- Purpose: Validate catch-all placement and element counter syntax in map/set definitions.
- Important symbols/configuration: Interval map with `*`, set with malformed counter/catch-all element.
- Dependencies: Interval set/map grammar, per-element stateful extension parser.
- Integration role: Assert regression around catch-all element typing.
- Risks/study notes: Counter-attached elements plus catch-all are complex and error-prone in AST normalization.

### `invalid_set_key_stmt_evaluate_nat_map_assert`
- Purpose: Check NAT map key/value type validity when using `typeof` and `numgen`.
- Important symbols/configuration: `typeof numgen inc mod 2 : ip daddr . 0`, used in `dnat ip to ... map @t2`.
- Dependencies: `numgen` expression typing, NAT target type constraints, map key statement evaluation.
- Integration role: Assertion regression for invalid map-value tuple in NAT context.
- Risks/study notes: Literal `0` in concatenated address tuple likely yields invalid composite dtype.

### `invalid_transcation_merge_map_and_objref_map`
- Purpose: Stress transaction merge when same map name is redefined with incompatible value type.
- Important symbols/configuration: `map m` first `: ipv4_addr`, then `: counter` with object ref `"a"`.
- Dependencies: Transaction engine, map schema conflict detection, object reference typing.
- Integration role: Negative test for conflict resolution across declarations.
- Risks/study notes: Incompatible schema merge can corrupt object lifetimes or symbol table state.

### `list_a_deleted_table_crash`
- Purpose: Check sequencing of create/list/delete on minimal table declaration.
- Important symbols/configuration: `table inet p`, `list table inet p`, `delete table inet p`.
- Dependencies: Table lifecycle, list command snapshot/lookup.
- Integration role: CLI lifecycle regression.
- Risks/study notes: Race-like ordering in command batch can expose stale pointers after deletion.

### `malformed_map_expr_evaluate_mapping_assert`
- Purpose: Trigger malformed mapping with unusual value type (`ct expectation`) and wildcard.
- Important symbols/configuration: `typeof ct saddr :ct expectation`, `elements = { * : none }`.
- Dependencies: `ct` object typing, wildcard map elements, mapping evaluator.
- Integration role: Assert regression for malformed map expression evaluation.
- Risks/study notes: Object-typed map values often have special handling and weak validation paths.

### `map_without_key`
- Purpose: Ensure map definitions without declared key/value types are rejected.
- Important symbols/configuration: `map m { elements = { ... } }` without `type`/`typeof`.
- Dependencies: Map schema validation pre-element parse.
- Integration role: Basic semantic negative test.
- Risks/study notes: Missing schema must fail before element coercion to avoid ambiguous inferred types.

### `mapping_with_invalid_datatype_crash`
- Purpose: Fuzz malformed `map` payload used in NAT-like tuple values.
- Important symbols/configuration: `tcp dport map { 80 : 1.1.1.1 . 8001, ... }` embedded in garbage context.
- Dependencies: Mapping parser, tuple datatype checks.
- Integration role: Crash reproducer for invalid datatype mapping.
- Risks/study notes: Tuple values may be accepted in wrong statement contexts and fail later.

### `memleak_on_hookspec_error`
- Purpose: Leak test with heavily malformed ct expectation/map/hook spec blocks.
- Important symbols/configuration: Broken `ct expectation`, malformed `chain output` hook/priority tokens, duplicated fragments.
- Dependencies: Hook spec parser, object cleanup on nested declaration failures.
- Integration role: Error-path memory management regression.
- Risks/study notes: Multiple partially opened blocks increase chance of orphaned allocations.

### `memleak_on_meta_set_errpath`
- Purpose: Check cleanup when `meta ... set ...` statement has misspelled/invalid tokens.
- Important symbols/configuration: `meta seccark set ct secmark`.
- Dependencies: Meta key resolver, ct field parser, statement destructor paths.
- Integration role: Memleak regression for statement parse errors.
- Risks/study notes: Near-match identifiers can create partially typed nodes before rejection.

### `nat_map_and_protocol_assert`
- Purpose: Validate NAT map syntax interacting with explicit protocol suffix.
- Important symbols/configuration: `snat to ip saddr . tcp sport map ... : 6`.
- Dependencies: NAT statement grammar, protocol selection semantics.
- Integration role: Assert regression for mixed map/protocol forms.
- Risks/study notes: Appending protocol after map expression may produce ambiguous parse tree.

### `nat_prefix_map_with_set_element_assert`
- Purpose: Ensure NAT prefix map requires proper key:value pairs only.
- Important symbols/configuration: `snat ip prefix to ip saddr map { ... , 10.141.12.1 }`.
- Dependencies: NAT prefix map element validator.
- Integration role: Negative semantic test for malformed map element list.
- Risks/study notes: Lone element in key/value map can trigger uninitialized value handling.

### `nat_stmt_with_set_instead_of_map`
- Purpose: Reject using set handle where map is required for NAT mapping.
- Important symbols/configuration: `set y { type ipv4_addr ... }` then `snat ip to ip saddr map @y`.
- Dependencies: Symbol kind checks (`set` vs `map`) in NAT evaluator.
- Integration role: Type-kind validation regression.
- Risks/study notes: Name resolution must include object class, not only identifier existence.

### `netlink_gen_stmt_stateful_assert`
- Purpose: Test stateful object reference misuse in map declaration.
- Important symbols/configuration: `map ... type mark : counter` plus `counter name meta mark`.
- Dependencies: Stateful object statement parsing, netlink object-generation constraints.
- Integration role: Assert regression in netlink generation for stateful map values.
- Risks/study notes: In-map stateful statements may violate expected command phases.

### `no_integer_basetype_crash`
- Purpose: Fuzz invalid integer-basetype operations around `ip dscp << ...`.
- Important symbols/configuration: Corrupted tokens include bit-shift and routing/ipsec words.
- Dependencies: Basetype inference, arithmetic op validator, parser recovery.
- Integration role: Crash hardening case.
- Risks/study notes: Missing basetype for shift op can reach assertion paths.

### `null_deref_on_anon_chain_update_crash`
- Purpose: Trigger null deref around anonymous chain handling and subsequent update-like command.
- Important symbols/configuration: `jump { accept }` anonymous chain-like block, then malformed `a b index ...`.
- Dependencies: Anonymous chain object creation, rule update path.
- Integration role: Null-deref regression around anon-chain lifecycle.
- Risks/study notes: Failed update referencing anon chain may dereference absent handle metadata.

### `null_ingress_type_crash`
- Purpose: Validate malformed netdev chain lacking explicit `type ... hook ingress ...` fields.
- Important symbols/configuration: `table netdev filter1`, chain only has `devices = { lo }`.
- Dependencies: Netdev base-chain spec validator, `list ruleset` rendering path.
- Integration role: Crash regression for null chain type/hook in printer.
- Risks/study notes: Listing malformed objects often exposes null derefs missed in parser stage.

### `null_set_name_crash`
- Purpose: Ensure reset-by-handle on non-existent/unnamed set fails cleanly.
- Important symbols/configuration: Empty `table y { }` then `reset set y handle 6`.
- Dependencies: Handle lookup, set object retrieval.
- Integration role: Null set-name/lookup regression.
- Risks/study notes: Handle-only paths must validate object class and existence before deref.

### `objmap_to_prefix_assert`
- Purpose: Reject object map values where prefix/string wildcards are invalid.
- Important symbols/configuration: `synproxy name ip saddr map { ... : "x*" }`.
- Dependencies: Synproxy object reference typing, map value validator.
- Integration role: Assert regression for object-map value typing.
- Risks/study notes: String wildcard tokens may be misinterpreted as valid object names.

### `objref_double_free_crash`
- Purpose: Reproduce double-free with conntrack helper object refs in map assignment.
- Important symbols/configuration: ARP table helper `myftp`; map includes invalid helper `"p"` and valid `"myftp"`.
- Dependencies: Helper object lookup, mixed-validity map element rollback.
- Integration role: Memory-safety regression for object-ref cleanup.
- Risks/study notes: Partial success in element list can free helper refs twice on failure rollback.

### `payload_expr_pctx_update_assert`
- Purpose: Fuzz parser context updates for payload/exthdr comparisons.
- Important symbols/configuration: `x x comp nexthdr comp`.
- Dependencies: Protocol context tracker (`pctx`), comparison expression parser.
- Integration role: Assert regression for context-update logic.
- Risks/study notes: Repeated comparator keywords can desynchronize parser context state.

### `payload_expr_unaligned_store`
- Purpose: Validate payload write alignment checks.
- Important symbols/configuration: `@th,1,128 set 1`.
- Dependencies: Payload accessor alignment/offset validation.
- Integration role: Negative semantic/runtime check.
- Risks/study notes: Unaligned offset writes can trigger unaligned access assumptions in backend.

### `payload_expr_with_0_length_assert`
- Purpose: Ensure zero-length payload expressions are rejected safely.
- Important symbols/configuration: `@th,0,0 0`.
- Dependencies: Payload expression validator for length > 0 invariants.
- Integration role: Assert regression for degenerate payload slices.
- Risks/study notes: Zero-length nodes can break later size-based calculations.

### `range_expression_corruption`
- Purpose: Fuzz corrupted range-expression text for parser resilience.
- Important symbols/configuration: Randomized token stream with `@nh,32,3`, `map`, `dscp`.
- Dependencies: Lexer robustness, range expression grammar recovery.
- Integration role: Corruption/crash regression case.
- Risks/study notes: Random token adjacency can produce malformed but deeply nested AST fragments.

### `rule-parse-error-with-anon-chain-leak`
- Purpose: Leak check when parse error occurs before anonymous jump-chain block.
- Important symbols/configuration: `foo bar jump { return }` inside valid base chain.
- Dependencies: Rule parser, anonymous chain allocation/free on statement failure.
- Integration role: Parse-error leak regression.
- Risks/study notes: Prefix invalid tokens (`foo bar`) should trigger cleanup of already allocated anon-chain data.

### `same_set_name_but_different_keys_assert`
- Purpose: Validate redefinition conflict for same set name with different key schema.
- Important symbols/configuration: First `set s4` key `ipv4_addr . iface_index`, second key `iface_index`.
- Dependencies: Set schema compatibility checks during transaction merge.
- Integration role: Assertion regression for duplicate symbol with incompatible types.
- Risks/study notes: Schema drift under same identifier can corrupt lookup/type assumptions.

### `scope_underflow_assert`
- Purpose: Trigger parser scope stack underflow with unterminated nested `jump { ... }`.
- Important symbols/configuration: Multiple nested braces and missing closures.
- Dependencies: Scope stack management, EOF recovery.
- Integration role: Parser robustness regression.
- Risks/study notes: Unterminated nested blocks are classic scope/pop underflow cases.

### `set_definition_with_no_key_assert`
- Purpose: Ensure maps/sets without explicit key schema or malformed element forms are rejected.
- Important symbols/configuration: First `map map_wild` has elements only; second has proper type/interval/verdict.
- Dependencies: Object definition completeness checks, wildcard ifname handling.
- Integration role: Assert regression for missing key/type in first declaration.
- Risks/study notes: Later valid redefinition should not mask earlier schema omission.

### `set_with_bad_elem`
- Purpose: Reject set elements with mismatched expression type.
- Important symbols/configuration: `typeof ip daddr` set, elements `{ 1.2.3.4, tcp << 8 }`.
- Dependencies: Element type checker, expression dtype inference.
- Integration role: Semantic negative test.
- Risks/study notes: Non-address expression in address set should fail without leaking element nodes.

### `set_without_key`
- Purpose: Validate that set requires declared `type`/`typeof` before interval-like elements.
- Important symbols/configuration: `set s { elements = { 0x...-0x..., 0x... } }`.
- Dependencies: Set schema validation and interval parser.
- Integration role: Basic definition completeness regression.
- Risks/study notes: Missing key schema can lead to incorrect default integer inference.

### `stack_overflow_via_large_concat_expr`
- Purpose: Stress parser/evaluator with very large concatenated payload expression.
- Important symbols/configuration: `udp length . @th,0,512 . @th,512,512 ...`.
- Dependencies: Concat expression builder, recursion depth handling.
- Integration role: Stack-overflow/DoS regression.
- Risks/study notes: Large concat chains may recurse deeply in normalize/print/codegen stages.

### `stack_overflow_via_large_raw_expr`
- Purpose: Stress raw payload read of very large bit length.
- Important symbols/configuration: `@th,160,1272 gt 0`.
- Dependencies: Payload extractor bounds checks, expression evaluator.
- Integration role: Stack/memory bounds regression.
- Risks/study notes: Oversized raw slices can trigger large temporary allocations or recursive splitting.

### `symbolic_constant_print_assert`
- Purpose: Test symbolic constant handling/printing in malformed set element and reset command.
- Important symbols/configuration: `typeof ip daddr . @ih,32,35`, `elements = {redirect }`, then `reset rules`.
- Dependencies: Symbolic verdict constant parsing/printing, command parser.
- Integration role: Assert regression in printer after invalid symbolic element.
- Risks/study notes: Verdict constants in data-set context can break pretty-printer assumptions.

### `tchandle_type_parse_heap_overflow`
- Purpose: Reproduce heap overflow in `classid` (`tchandle`) type parsing.
- Important symbols/configuration: `type ipv4_addr : classid`, element value `::a`.
- Dependencies: Classid datatype parser, IPv6-like token rejection.
- Integration role: Heap safety regression for tchandle parser.
- Risks/study notes: Non-classid literal may pass lexical layer and overflow conversion buffers.

### `tcp_option_without_template`
- Purpose: Validate TCP option expression requiring template/context.
- Important symbols/configuration: `tcp option nop length . @ih,32,3 1`.
- Dependencies: TCP option parser, option template validation, payload context binding.
- Integration role: Negative semantic test.
- Risks/study notes: Missing template/context should produce clean error, not null deref in option resolver.

### `tproxy_ranges`
- Purpose: Exercise range usage in `tproxy` target address/port forms.
- Important symbols/configuration: `define range = 42-80`, `tproxy to 192.168.0.1:$range`, `tproxy to 192.168.0.0/16`.
- Dependencies: TPROXY target parser, address/prefix vs port-range validation.
- Integration role: Negative coverage for tproxy argument typing.
- Risks/study notes: Prefix-only target without port may hit ambiguous parse/eval path.

### `tunnel_in_tunnel_crash`
- Purpose: Test nested/compound tunnel attribute parsing robustness.
- Important symbols/configuration: `tunnel geneve-t` containing `vxlan { gbp 200 }` and `geneve { ... }` plus truncated ending.
- Dependencies: Tunnel grammar, nested attribute validation, EOF cleanup.
- Integration role: Crash regression for nested tunnel config and truncation.
- Risks/study notes: Mixed tunnel subtypes in one object may violate invariants and stress teardown.

### `tunnel_with_anon_set_assert`
- Purpose: Validate tunnel field matching with macro-provided anonymous set reused twice.
- Important symbols/configuration: `define s = { 1.2.3.4, 5.6.7.8 }`, repeated `ip saddr $s`.
- Dependencies: Macro expansion of anonymous sets, tunnel match expression handling.
- Integration role: Assertion regression for anon-set reuse in tunnel block.
- Risks/study notes: Reusing expanded anonymous set nodes may alias ownership/lifetime.

### `tunnel_with_garbage_dst`
- Purpose: Reject nonsensical tunnel IP selector expression.
- Important symbols/configuration: `ip saddr tcp dport { }`.
- Dependencies: Tunnel selector parser, protocol/field compatibility checks.
- Integration role: Negative parser/type test.
- Risks/study notes: Cross-domain token mixing can create malformed composite nodes.

### `typeof_map_with_plain_integer_assert`
- Purpose: Catch invalid `typeof` key concat with plain integer literal component.
- Important symbols/configuration: `typeof ip saddr . meta mark . 0: verdict`, interval elements with concatenated ranges.
- Dependencies: `typeof` key inference rules, concat component type constraints.
- Integration role: Assertion regression in map key-type construction.
- Risks/study notes: Literal scalar in key tuple may not have accepted basetype for interval operations.

### `unexisting_chain_set_policy`
- Purpose: Validate policy statement usage on non-base/non-hook chain.
- Important symbols/configuration: Simple `chain y { policy drop; }` in `table ip x`.
- Dependencies: Chain-type validation, policy applicability checks.
- Integration role: Semantic negative test.
- Risks/study notes: Policy should require base chain semantics; misapplication may leave undefined runtime behavior.

### `unhandled_key_type_13_assert`
- Purpose: Reproduce unhandled key type in set membership with mixed operators.
- Important symbols/configuration: `ip protocol . th dport { tcp / 22, udp . 67 }`.
- Dependencies: Concat key parser, operator normalization (`/` vs `.`), set element typing.
- Integration role: Assertion regression for unsupported key-type combination.
- Risks/study notes: Heterogeneous concat syntax can hit unimplemented key-type code paths.

### `unhandled_key_type_13_assert_map`
- Purpose: Same key-type issue in map context.
- Important symbols/configuration: `map { tcp / 22 : 1234, udp . 67 : 1234 }`.
- Dependencies: Map key canonicalization and dtype matching.
- Integration role: Map-path assertion regression.
- Risks/study notes: Different key operator forms in one map may bypass consistent key typing.

### `unhandled_key_type_13_assert_vmap`
- Purpose: Same key-type issue in verdict map context.
- Important symbols/configuration: `vmap { tcp / 22 : accept, udp . 67 : drop }`.
- Dependencies: Verdict map key typing and canonicalization.
- Integration role: Vmap-path assertion regression.
- Risks/study notes: Verdict map likely shares map key logic; good cross-path coverage for same bug class.

### `unknown_expr_type_range_assert`
- Purpose: Validate range-expression support for assignment targets.
- Important symbols/configuration: `meta mark set 0x001-3434`, `ct mark set ...`, `tcp dport set 1-3`.
- Dependencies: Range RHS typing for `set` statements across meta/ct/payload fields.
- Integration role: Assert regression for unknown expression type as range value.
- Risks/study notes: Some targets accept scalars only; range assignment must be rejected consistently.

### `unknown_expression_type_prefix_assert`
- Purpose: Trigger unknown expression type via wildcard/prefix-like token in concat lookup.
- Important symbols/configuration: `tcp dport . bla* @sc accept` with set `sc` type `inet_service . ifname`.
- Dependencies: Prefix/wildcard tokenizer, concat lookup expression parser.
- Integration role: Type-resolution assertion regression.
- Risks/study notes: Bare wildcard token may be misclassified as identifier/prefix node.

### `use_after_free_on_chain_removal`
- Purpose: Fuzz chain deletion sequence likely targeting UAF on chain removal.
- Important symbols/configuration: Multiple malformed `delete chain ...` commands with broken braces/tokens.
- Dependencies: Chain lifecycle management, parser recovery, deferred delete queues.
- Integration role: UAF regression case.
- Risks/study notes: Failed/partial deletes can leave dangling pointers referenced by subsequent commands.

### `zero_length_devicename2_assert`
- Purpose: Validate rejection of empty ingress device name.
- Important symbols/configuration: `hook ingress device "" priority -1`.
- Dependencies: Netdev hook parser, device-name non-empty validator.
- Integration role: Assertion regression for empty string device identifier.
- Risks/study notes: Zero-length interface name can flow into netlink attr emission unexpectedly.

### `zero_length_devicename_assert`
- Purpose: Similar empty-device-name case with malformed quoting.
- Important symbols/configuration: `device""lo"` token mashup.
- Dependencies: Lexer quote handling, device token parsing.
- Integration role: Parser/assert regression for malformed quoted device names.
- Risks/study notes: Adjacent quotes can create empty token + stray identifier states.

### `zero_length_devicename_flowtable_assert`
- Purpose: Validate flowtable device list parsing with empty/malformed names.
- Important symbols/configuration: `devices = { """"lo }`.
- Dependencies: Flowtable device set parser, string token validation.
- Integration role: Assertion regression in flowtable device parsing.
- Risks/study notes: Malformed quote sequences can bypass simple non-empty checks and break downstream iteration.

