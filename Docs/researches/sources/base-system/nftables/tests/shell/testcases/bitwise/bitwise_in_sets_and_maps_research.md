# Research: sources/base-system/nftables/tests/shell/testcases/bitwise/bitwise_in_sets_and_maps

Source group: `group-004206-790ac8dc8e0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_0](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_0)
- Purpose: validates bitwise-or plus left-shift in an assignment to `ct mark`.
- Important symbols/configuration: `NFT_TEST_HAVE_bitshift`; `output` hook; `oif lo`; `ct mark set (meta mark | 0x10) << 8`.
- Dependencies: nft CLI via `$NFT`, kernel/userspace support for bitshift expressions.
- Integration role: parser/evaluator coverage for parenthesized binop + shift in statement RHS.
- Risks: operator precedence/reg allocation bugs can silently produce wrong mark bits.
- Study notes: compare with `_1` for inverse direction (`meta mark` from `ct mark`).

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_1](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_1)
- Purpose: checks masked `ct mark` use and right-shift assignment to `meta mark`.
- Important symbols/configuration: `NFT_TEST_HAVE_bitshift`; `input` hook; `iif lo`; `meta mark set ct mark >> 8`; masked `ct mark & 0xff ...`.
- Dependencies: same bitshift feature gate and nft runtime.
- Integration role: exercises read/transform/write path between conntrack mark and packet meta mark.
- Risks: ambiguous parse around masked match fragment; shift-width/type handling regressions.
- Study notes: pairs with `_0` to cover both output/input chains and both mark namespaces.

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_10](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_10)
- Purpose: validates multi-register bitwise composition into `ct mark`.
- Important symbols/configuration: `NFT_TEST_HAVE_bitwise_multireg`; `ct mark set ct mark and 0xffff0000 or meta mark and 0xffff`; `output` hook.
- Dependencies: multireg bitwise support in nft expression backend.
- Integration role: tests merge of upper/lower 16-bit halves from two sources.
- Risks: incorrect register slicing or mask/or ordering corrupts composed mark.
- Study notes: canonical “high-half from ct, low-half from meta” pattern.

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_11](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_11)
- Purpose: same multireg merge logic as `_10`, but writes into `meta mark`.
- Important symbols/configuration: `input` hook; `meta mark set ct mark and 0xffff0000 or meta mark and 0xffff`.
- Dependencies: `NFT_TEST_HAVE_bitwise_multireg`.
- Integration role: verifies destination swap (`ct`→`meta`) doesn’t alter expression lowering.
- Risks: destination-specific code paths may differ in width/sign handling.
- Study notes: good A/B with `_10` for target-field symmetry.

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_12](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_12)
- Purpose: IPv6-family variant of `_10`.
- Important symbols/configuration: `table ip6`; `output` hook; same 16/16 merge expression into `ct mark`.
- Dependencies: multireg support plus IPv6 table support.
- Integration role: ensures family-specific parser/backend keeps identical bitwise semantics.
- Risks: family-specific payload/context plumbing could affect expression typing.
- Study notes: compare with `_10` to isolate family effect only.

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_13](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_13)
- Purpose: IPv6-family variant of `_11` (write to `meta mark`).
- Important symbols/configuration: `table ip6`; `input` hook; `meta mark set ct mark and 0xffff0000 or meta mark and 0xffff`.
- Dependencies: `NFT_TEST_HAVE_bitwise_multireg`.
- Integration role: completes matrix for family (`ip`/`ip6`) × destination (`ct`/`meta`) for multireg merge.
- Risks: same as `_11` plus family-path divergence.
- Study notes: useful for spotting regressions introduced only in `ip6` backend.

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_2](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_2)
- Purpose: tests payload-derived mark construction from IPv4 DSCP with shift+or.
- Important symbols/configuration: `NFT_TEST_HAVE_bitshift`; `ct mark set ip dscp lshift 2 or 0x10`; `output` hook.
- Dependencies: bitshift support and IPv4 DSCP payload extraction.
- Integration role: validates payload expression feeding bitwise ops and assignment.
- Risks: DSCP width (6 bits) and promotion rules can break resulting mark value.
- Study notes: baseline (small shift) companion to `_4` (large shift).

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_3](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_3)
- Purpose: input-chain/meta-mark variant of `_2`.
- Important symbols/configuration: `meta mark set ip dscp lshift 2 or 0x10`; `input` hook.
- Dependencies: same as `_2`.
- Integration role: ensures same payload bitwise expression works with different hook/target.
- Risks: hook-context differences or mark target handling could diverge.
- Study notes: pair `_2`/`_3` checks symmetry across `ct mark` vs `meta mark`.

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_4](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_4)
- Purpose: stress-tests large left shift from IPv4 DSCP into `ct mark`.
- Important symbols/configuration: `ip dscp lshift 26 or 0x10`; `output` hook.
- Dependencies: bitshift operator with near-word-boundary shift.
- Integration role: catches edge behavior around high-bit placement.
- Risks: overflow/truncation and backend integer-width bugs are likely here.
- Study notes: complements `_2` by pushing shift magnitude.

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_5](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_5)
- Purpose: input/meta-mark counterpart of `_4`.
- Important symbols/configuration: `meta mark set ip dscp lshift 26 or 0x10`; `input` hook.
- Dependencies: `NFT_TEST_HAVE_bitshift`.
- Integration role: extends high-shift coverage to alternate target path.
- Risks: same high-shift numeric risks plus destination-path inconsistencies.
- Study notes: compare `_4`/`_5` for destination-only differences.

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_6](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_6)
- Purpose: IPv6 DSCP version of `_2`, writing to `ct mark`.
- Important symbols/configuration: `table ip6`; `ct mark set ip6 dscp lshift 2 or 0x10`; `output` hook.
- Dependencies: bitshift support + IPv6 DSCP payload accessor.
- Integration role: verifies IPv6 payload extraction integrates with same bitwise pipeline.
- Risks: `ip` vs `ip6` field typing mismatches.
- Study notes: family-parity test for low-shift case.

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_7](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_7)
- Purpose: IPv6 low-shift case writing to `meta mark`.
- Important symbols/configuration: `meta mark set ip6 dscp lshift 2 or 0x10`; `input` hook.
- Dependencies: `NFT_TEST_HAVE_bitshift`.
- Integration role: covers ip6/input/meta combination for DSCP-derived marking.
- Risks: target-specific regressions despite identical expression tree.
- Study notes: mate of `_6` for destination swap.

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_8](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_8)
- Purpose: IPv6 high-shift stress case to `ct mark`.
- Important symbols/configuration: `ip6 dscp lshift 26 or 0x10`; `output` hook.
- Dependencies: bitshift + ip6 payload support.
- Integration role: high-bit-placement coverage in IPv6 family.
- Risks: overflow/truncation or codegen divergence from IPv4 equivalent.
- Study notes: compare against `_4` for family-only variance.

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_9](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/0040mark_binop_9)
- Purpose: IPv6 high-shift case writing to `meta mark`.
- Important symbols/configuration: `meta mark set ip6 dscp lshift 26 or 0x10`; `input` hook.
- Dependencies: `NFT_TEST_HAVE_bitshift`.
- Integration role: completes ip6 DSCP shift matrix across hook and mark target.
- Risks: compounded risk from high shift + destination path.
- Study notes: `_8`/`_9` isolate destination write-path behavior.

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/0044payload_binop_2](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/0044payload_binop_2)
- Purpose: tests chained OR across existing `ct mark`, IPv4 DSCP payload, and constant.
- Important symbols/configuration: `NFT_TEST_HAVE_bitwise_multireg`; `ct mark set ct mark | ip dscp | 0x200 counter`; `output` hook.
- Dependencies: multireg bitwise support; payload extraction; counter statement.
- Integration role: validates multi-operand binop folding and statement sequencing (`set` + `counter`).
- Risks: operand evaluation order/reg pressure issues in multireg lowering.
- Study notes: stronger than two-operand tests because it mixes stateful + payload + immediate.

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/0044payload_binop_5](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/0044payload_binop_5)
- Purpose: IPv6 counterpart of `_2` with `ip6 dscp`.
- Important symbols/configuration: `table ip6`; `ct mark set ct mark | ip6 dscp | 0x200 counter`; `output` hook.
- Dependencies: `NFT_TEST_HAVE_bitwise_multireg`, IPv6 payload field support.
- Integration role: ensures chained multireg OR behaves identically across protocol families.
- Risks: family-specific payload typing/reg width mismatches.
- Study notes: use diff against `_2` to verify only field family token changed.

### FILE: [sources/base-system/nftables/tests/shell/testcases/bitwise/bitwise_in_sets_and_maps](/home/sansha/Github/learn_archlinux/sources/base-system/nftables/tests/shell/testcases/bitwise/bitwise_in_sets_and_maps)
- Purpose: validates bitwise expressions used as map lookup keys (named map and inline maps), plus post-load element insertion.
- Important symbols/configuration: requires both `NFT_TEST_HAVE_bitwise_multireg` and `NFT_TEST_HAVE_bitshift`; `map m` with `typeof ip saddr : mark`; key expressions like `ip saddr & 255.255.255.0`, `ip saddr ^ ip daddr`, `ip saddr ^ 1`; runtime `add element`.
- Dependencies: nft map/set infrastructure, IPv4 address bitwise ops, typed map key/value resolution.
- Integration role: extends bitwise coverage beyond assignments into lookup-path semantics and dynamic map updates.
- Risks: key type inference/coercion bugs (address vs integer), parser precedence in `expr map @m`, runtime/add-element consistency.
- Study notes: high-value regression case because it exercises declaration-time and runtime paths in one script.

