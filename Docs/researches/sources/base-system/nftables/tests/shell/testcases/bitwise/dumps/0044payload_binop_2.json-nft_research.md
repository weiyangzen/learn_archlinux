# Research: sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0044payload_binop_2.json-nft

Source group: `group-004207-549ce922236b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_0.json-nft`
- **Purpose:** Golden JSON AST for a rule that gates on `oif "lo"` and writes `ct mark` using a bitwise-or then left-shift expression.
- **Important symbols/config:** `family: ip`, `hook: output`, `mangle.key=ct mark`, value is `("meta mark" \| 16) << 8`.
- **Dependencies:** nft JSON schema v1, meta mark + conntrack mark support, output hook evaluation.
- **Integration role:** Verifies parser/printer JSON form for nested bitwise ops and interface match in bitwise testcase suite.
- **Risks/study notes:** Operator nesting and width assumptions matter; decimal constants in JSON must round-trip to expected hex form in `.nft`.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_0.nft`
- **Purpose:** Textual nft equivalent of `_0.json-nft`.
- **Important symbols/config:** `oif "lo" ct mark set (meta mark | 0x00000010) << 8`.
- **Dependencies:** nft CLI grammar for precedence with parentheses and shift.
- **Integration role:** Human-readable golden dump paired with JSON fixture.
- **Risks/study notes:** Precedence errors can silently change semantics if parentheses are removed.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_1.json-nft`
- **Purpose:** JSON fixture for input-path mark filtering and right-shift assignment.
- **Important symbols/config:** `iif "lo"`, condition `ct mark & 255 == 16`, then `meta mark set ct mark >> 8`.
- **Dependencies:** Conntrack mark read, meta mark write, input hook.
- **Integration role:** Tests mixed match+bitwise+mangle serialization.
- **Risks/study notes:** Mask/compare literal fidelity (`255`, `16`) is key to round-trip correctness.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_1.nft`
- **Purpose:** Text form for `_1.json-nft`.
- **Important symbols/config:** `ct mark & 0x000000ff == 0x00000010`, `meta mark set ct mark >> 8`.
- **Dependencies:** nft relational + bitwise expression parsing.
- **Integration role:** Baseline for textual dump normalization.
- **Risks/study notes:** Shift-right on signed/unsigned internal type handling should stay consistent.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_10.json-nft`
- **Purpose:** JSON fixture for composing mark high/low halves via masking and OR.
- **Important symbols/config:** `ct mark set (ct mark & 4294901760) | (meta mark & 65535)`, `hook: output`.
- **Dependencies:** 32-bit mark operations, bitwise mask support.
- **Integration role:** Validates compound binary-expression tree in JSON dump.
- **Risks/study notes:** High/low mask constants must not be truncated or endian-misread.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_10.nft`
- **Purpose:** Text counterpart for `_10.json-nft`.
- **Important symbols/config:** `ct mark set ct mark & 0xffff0000 | meta mark & 0x0000ffff`.
- **Dependencies:** nft precedence rules (`&` before `|`).
- **Integration role:** Golden syntax for mask-merging marks.
- **Risks/study notes:** Missing parentheses relies on precedence; parser changes could affect output style.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_11.json-nft`
- **Purpose:** Same mask-merge logic as `_10` but writes to `meta mark` on input hook.
- **Important symbols/config:** `mangle.key=meta mark`, source mix from `ct mark` + `meta mark`.
- **Dependencies:** input hook mark write path.
- **Integration role:** Ensures destination key variation serializes correctly.
- **Risks/study notes:** Read-after-write behavior of `meta mark` in same expression is an implicit semantic point.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_11.nft`
- **Purpose:** Text dump of `_11.json-nft`.
- **Important symbols/config:** `meta mark set ct mark & 0xffff0000 | meta mark & 0x0000ffff`.
- **Dependencies:** nft meta/ct mark expression support.
- **Integration role:** Pair fixture for input-chain variant.
- **Risks/study notes:** Same precedence caveat as `_10.nft`.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_12.json-nft`
- **Purpose:** IPv6/output version of mask-merge into `ct mark`.
- **Important symbols/config:** `family: ip6`, `hook: output`, same masks (`0xffff0000`, `0x0000ffff` in decimal JSON).
- **Dependencies:** ip6 table handling in JSON serializer.
- **Integration role:** Cross-family regression coverage for identical bitwise logic.
- **Risks/study notes:** Family switch should not alter mark arithmetic semantics.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_12.nft`
- **Purpose:** Text form for `_12.json-nft`.
- **Important symbols/config:** `table ip6`, `ct mark set ct mark & 0xffff0000 | meta mark & 0x0000ffff`.
- **Dependencies:** IPv6 hook/output chain syntax.
- **Integration role:** Golden textual output for ip6 variant.
- **Risks/study notes:** Ensures no accidental family-specific pretty-print differences.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_13.json-nft`
- **Purpose:** IPv6/input variant writing `meta mark`.
- **Important symbols/config:** `family: ip6`, `hook: input`, `mangle.key=meta mark`, same mask/OR composition.
- **Dependencies:** ip6 + meta mark write support.
- **Integration role:** Completes ip/ip6 × input/output × ct/meta destination matrix.
- **Risks/study notes:** Fixture helps catch matrix gaps in parser/serializer logic.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_13.nft`
- **Purpose:** Text pair for `_13.json-nft`.
- **Important symbols/config:** `meta mark set ct mark & 0xffff0000 | meta mark & 0x0000ffff`.
- **Dependencies:** same as `_12.nft` plus input hook.
- **Integration role:** Final textual matrix case.
- **Risks/study notes:** Same precedence dependence as other mask-merge forms.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_2.json-nft`
- **Purpose:** JSON fixture for deriving mark bits from IPv4 DSCP.
- **Important symbols/config:** `ct mark set (ip dscp << 2) | 16`, `hook: output`.
- **Dependencies:** payload extractor `protocol: ip, field: dscp`.
- **Integration role:** Tests payload-field + shift + OR composition serialization.
- **Risks/study notes:** DSCP is 6 bits; shift placement validates expected bit packing into mark.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_2.nft`
- **Purpose:** Text representation of `_2.json-nft`.
- **Important symbols/config:** `ct mark set ip dscp << 2 | 0x10`.
- **Dependencies:** nft payload tokenization (`ip dscp`) and bitwise precedence.
- **Integration role:** Golden for concise payload-binop print form.
- **Risks/study notes:** No parentheses relies on parser precedence.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_3.json-nft`
- **Purpose:** Input-chain variant of DSCP-based mark set, writing `meta mark`.
- **Important symbols/config:** `meta mark set (ip dscp << 2) | 16`.
- **Dependencies:** input hook, meta mark target.
- **Integration role:** Matrix pair to `_2`.
- **Risks/study notes:** Confirms destination-key swap doesn’t alter payload expression structure.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_3.nft`
- **Purpose:** Text counterpart for `_3.json-nft`.
- **Important symbols/config:** `meta mark set ip dscp << 2 | 0x10`.
- **Dependencies:** nft input-chain grammar.
- **Integration role:** Readable fixture for input/meta variant.
- **Risks/study notes:** Same precedence caveat.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_4.json-nft`
- **Purpose:** JSON fixture for extreme left shift of IPv4 DSCP into high mark bits.
- **Important symbols/config:** `ct mark set (ip dscp << 26) | 16`.
- **Dependencies:** wide shift handling in expression evaluator/serializer.
- **Integration role:** Boundary-style test for large shift distance.
- **Risks/study notes:** Shift beyond payload bit-width stresses zero-extension/overflow expectations.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_4.nft`
- **Purpose:** Text pair for `_4.json-nft`.
- **Important symbols/config:** `ct mark set ip dscp << 26 | 0x10`.
- **Dependencies:** same as `_2.nft` plus large shift.
- **Integration role:** Golden textual rendering for high-shift case.
- **Risks/study notes:** Useful for regression when optimizer rewrites shifts.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_5.json-nft`
- **Purpose:** Input/meta version of the DSCP `<<26` case.
- **Important symbols/config:** `meta mark set (ip dscp << 26) | 16`.
- **Dependencies:** input path mark assignment.
- **Integration role:** Completes IPv4 large-shift matrix variant.
- **Risks/study notes:** Same overflow/packing concern as `_4`.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_5.nft`
- **Purpose:** Text representation of `_5.json-nft`.
- **Important symbols/config:** `meta mark set ip dscp << 26 | 0x10`.
- **Dependencies:** input chain parsing + precedence.
- **Integration role:** Golden text for meta-target large-shift rule.
- **Risks/study notes:** Check that pretty-printer keeps stable hex formatting.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_6.json-nft`
- **Purpose:** IPv6/output DSCP `<<2` into `ct mark`.
- **Important symbols/config:** payload `{protocol: ip6, field: dscp}`, OR with `16`.
- **Dependencies:** IPv6 DSCP payload accessor.
- **Integration role:** Cross-family equivalent of `_2`.
- **Risks/study notes:** Confirms identical AST shape across ip/ip6 with only protocol token changed.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_6.nft`
- **Purpose:** Text counterpart for `_6.json-nft`.
- **Important symbols/config:** `ct mark set ip6 dscp << 2 | 0x10`.
- **Dependencies:** `ip6 dscp` parser support.
- **Integration role:** Golden textual ip6 output case.
- **Risks/study notes:** Family token mismatches (`ip` vs `ip6`) are easy regression points.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_7.json-nft`
- **Purpose:** IPv6/input variant writing `meta mark` with DSCP `<<2`.
- **Important symbols/config:** `meta mark set (ip6 dscp << 2) | 16`.
- **Dependencies:** input hook + ip6 payload extractor.
- **Integration role:** Matrix complement to `_6`.
- **Risks/study notes:** Same precedence and packing assumptions.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_7.nft`
- **Purpose:** Text pair for `_7.json-nft`.
- **Important symbols/config:** `meta mark set ip6 dscp << 2 | 0x10`.
- **Dependencies:** ip6 input-chain syntax.
- **Integration role:** Golden for ip6/meta/input form.
- **Risks/study notes:** Ensure formatter keeps expression unambiguous without extra parens.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_8.json-nft`
- **Purpose:** IPv6/output large-shift DSCP case.
- **Important symbols/config:** `ct mark set (ip6 dscp << 26) | 16`.
- **Dependencies:** ip6 DSCP extraction and large shift handling.
- **Integration role:** ip6 boundary-shift coverage.
- **Risks/study notes:** Overflow/zero-fill semantics are the key behavior under test.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_8.nft`
- **Purpose:** Text representation for `_8.json-nft`.
- **Important symbols/config:** `ct mark set ip6 dscp << 26 | 0x10`.
- **Dependencies:** same as `_6.nft` plus high shift.
- **Integration role:** Golden dump for ip6 high-shift output.
- **Risks/study notes:** Sensitive to expression simplification changes.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_9.json-nft`
- **Purpose:** IPv6/input/meta variant of DSCP `<<26`.
- **Important symbols/config:** `meta mark set (ip6 dscp << 26) | 16`.
- **Dependencies:** input hook, meta mark assignment, ip6 dscp.
- **Integration role:** Completes DSCP-shift matrix for ip6.
- **Risks/study notes:** Good fixture for checking family+hook+target combinatorics.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0040mark_binop_9.nft`
- **Purpose:** Text pair for `_9.json-nft`.
- **Important symbols/config:** `meta mark set ip6 dscp << 26 | 0x10`.
- **Dependencies:** nft bitwise expression rendering.
- **Integration role:** Final textual DSCP high-shift variant.
- **Risks/study notes:** Same precedence reliance as peers.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0044payload_binop_2.json-nft`
- **Purpose:** JSON fixture for n-ary OR including existing `ct mark`, IPv4 DSCP payload, and constant, followed by `counter`.
- **Important symbols/config:** `value."|"` has 3 operands (`ct mark`, `ip dscp`, `512`); explicit `counter packets/bytes`.
- **Dependencies:** multi-operand bitwise OR support, counter expression serialization.
- **Integration role:** Tests payload-binop dump with chained OR and subsequent statement.
- **Risks/study notes:** Operand ordering in n-ary OR must remain stable; counter presence checks statement sequencing.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0044payload_binop_2.nft`
- **Purpose:** Text counterpart for `_2.json-nft`.
- **Important symbols/config:** `ct mark set ct mark | ip dscp | 0x00000200 counter packets 0 bytes 0`.
- **Dependencies:** parser support for chained OR and inline counter.
- **Integration role:** Readable golden for multi-operand payload OR case.
- **Risks/study notes:** Formatting or re-association of OR terms could break strict dump comparisons.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0044payload_binop_5.json-nft`
- **Purpose:** IPv6 version of `_2.json-nft` multi-operand OR + counter.
- **Important symbols/config:** OR operands: `ct mark`, `ip6 dscp`, `512`; output hook.
- **Dependencies:** ip6 payload extractor plus counter serialization.
- **Integration role:** Cross-family parity test for payload-binop behavior.
- **Risks/study notes:** Verifies protocol token substitution without AST shape drift.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/0044payload_binop_5.nft`
- **Purpose:** Text pair for `_5.json-nft`.
- **Important symbols/config:** `ct mark set ct mark | ip6 dscp | 0x00000200 counter packets 0 bytes 0`.
- **Dependencies:** chained OR + counter in ip6 table.
- **Integration role:** Golden text for ip6 payload-binop counter case.
- **Risks/study notes:** Counter zero values are fixture artifacts; runtime counters will differ outside dump tests.

### `sources/base-system/nftables/tests/shell/testcases/bitwise/dumps/bitwise_in_sets_and_maps.nft`
- **Purpose:** Syntax fixture exercising bitwise expressions used as map lookup keys and inline map literals.
- **Important symbols/config:** `map m` with `typeof ip saddr : meta mark`; rules use `ip saddr` transformed via `&`, `^`, constants, and `ip daddr` before `map @m` or anonymous `map { ... }`.
- **Dependencies:** nft map/set engine, key type inference (`typeof`), IPv4 address bitwise operators, meta mark assignment.
- **Integration role:** Broader bitwise coverage beyond marks: validates that transformed payload keys are legal map selectors.
- **Risks/study notes:** Key normalization and address-width semantics are critical; expressions like `ip saddr ^ ip daddr` can produce keys absent from map, so behavior depends on map miss handling outside this fixture.

