# Research: sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlin/chain_prefixtest1-invalid.xml

Source group: `group-029739-d12303abd673`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `ah-ipv6-test-invalid.xml`
- **Purpose:** Negative test for `<ah-ipv6>` rule parsing/validation.
- **Important symbols/config:** IPv6 src/dst, masks `128/127/129`, DSCP `2/33`, IPv4-mapped IPv6 (`::ffff:10.1.2.3`).
- **Dependencies:** nwfilter XML parser + AH/IPv6 field validators.
- **Integration role:** Confirms invalid AH/IPv6 combinations are rejected on XML->internal conversion.
- **Risks / study notes:** Borderline values (mask `129`, DSCP `33`) likely drive failure paths.

### `ah-test.xml`
- **Purpose:** Baseline valid AH (IPv4) rule parsing.
- **Important symbols/config:** `<ah>` with MAC, IPv4 address/mask, DSCP values, repeated inbound rule.
- **Dependencies:** Generic rule parser + AH/IPv4 attribute handling.
- **Integration role:** Positive control for AH protocol family.
- **Risks / study notes:** Duplicate rule tests normalization/idempotence behavior.

### `all-ipv6-test-invalid.xml`
- **Purpose:** Negative test for generic `<all-ipv6>` protocol rule validation.
- **Important symbols/config:** IPv6 ranges/masks including `129`, DSCP `33`, IPv4-mapped IPv6 literal.
- **Dependencies:** IPv6 address/mask parser and DSCP bounds checking.
- **Integration role:** Ensures “all protocol over IPv6” still enforces strict field constraints.
- **Risks / study notes:** Useful for catching permissive parser regressions.

### `all-test.xml`
- **Purpose:** Positive test for generic `<all>` (IPv4 context) rules.
- **Important symbols/config:** MAC + IPv4 fields + DSCP; repeated inbound rule.
- **Dependencies:** Core nwfilter rule parsing.
- **Integration role:** Sanity case for minimal “allow all with qualifiers”.
- **Risks / study notes:** Duplicate rule may probe deterministic output order.

### `arp-test-invalid.xml`
- **Purpose:** Negative ARP validation coverage.
- **Important symbols/config:** ARP opcodes/hwtype/protocoltype across edge values (`255`, `256`, `65535`, `65536`), textual opcode `Request`, gratuitous ARP.
- **Dependencies:** ARP-specific numeric range and enum validators.
- **Integration role:** Verifies invalid ARP encodings fail early.
- **Risks / study notes:** Mixes likely-valid and invalid rows; expected-result files decide exact accept/reject granularity.

### `attr-value-test.xml`
- **Purpose:** Tests repeated `<parameter>` handling inside `<filterref>`.
- **Important symbols/config:** Multiple same-name params (`a`, `b`, `c`) with ordered values; mixed rule types (`mac`, `tcp`, `udp-ipv6`).
- **Dependencies:** Filter reference parameter accumulator and expansion logic.
- **Integration role:** Ensures parameter multiplicity/order survives parse/roundtrip.
- **Risks / study notes:** Critical for template-like filters using list parameters.

### `chain_prefixtest1-invalid.xml`
- **Purpose:** Negative test around filter chain naming/prefix (`chain='arp-testme'`) plus ARP edge cases.
- **Important symbols/config:** Same ARP boundary values as `arp-test-invalid.xml`; priority `-650`.
- **Dependencies:** Chain-name validation + ARP validators.
- **Integration role:** Confirms chain metadata and rule payload are jointly validated.
- **Risks / study notes:** Failure could come from chain namespace rule, not ARP fields.

### `comment-test-invalid.xml`
- **Purpose:** Comment-field robustness and sanitization stress test.
- **Important symbols/config:** `comment=` on many protocol nodes, includes shell-like content, escaped quotes, special chars, double spaces.
- **Dependencies:** XML entity decode, comment string validation/escaping in formatter/backend.
- **Integration role:** Prevents command-injection-like strings from breaking parse/emit paths.
- **Risks / study notes:** Must preserve literal text safely; avoid unintended normalization.

### `conntrack-test.xml`
- **Purpose:** Connection-limit semantics test.
- **Important symbols/config:** `connlimit-above` on `<icmp>` and `<tcp>`, priority `500`, final `<all/>` accept.
- **Dependencies:** Conntrack-aware rule translation and priority ordering.
- **Integration role:** Confirms stateful limit fields are accepted and serialized correctly.
- **Risks / study notes:** Backend support mismatch (iptables/ebtables) can cause behavioral drift.

### `esp-ipv6-test-invalid.xml`
- **Purpose:** Negative validation for `<esp-ipv6>`.
- **Important symbols/config:** IPv6 masks incl. `129`, DSCP `33`, mapped IPv4-in-IPv6 source.
- **Dependencies:** ESP protocol + IPv6 mask/addr validators.
- **Integration role:** Guards protocol-specific IPv6 strictness.
- **Risks / study notes:** Similar matrix to AH/UDP/TCP IPv6 invalid tests; good regression cross-check.

### `esp-test.xml`
- **Purpose:** Positive ESP (IPv4) parsing test.
- **Important symbols/config:** `<esp>` with MAC/IP/DSCP fields; duplicated inbound rule.
- **Dependencies:** ESP parser and generic IP qualifiers.
- **Integration role:** Baseline expected behavior for ESP family.
- **Risks / study notes:** Repetition likely ensures stable roundtrip output.

### `example-1.xml`
- **Purpose:** Human-readable policy example (ssh + ping + default drop).
- **Important symbols/config:** Priority ladder `100/200/300/1000`, actions `accept/drop`, direction `in/inout`.
- **Dependencies:** Rule ordering/priority semantics.
- **Integration role:** Documentation-like fixture for canonical firewall composition.
- **Risks / study notes:** Outgoing allow rule uses `direction='in'` in comment context; good to verify intentionality.

### `example-2.xml`
- **Purpose:** Stateful policy example with connection states and comments.
- **Important symbols/config:** `state='ESTABLISHED,RELATED/NEW/NONE'`, tcp/icmp/udp/all mix, rich comments.
- **Dependencies:** State token parser and protocol-specific state compatibility.
- **Integration role:** Demonstrates realistic VM ingress/egress policy.
- **Risks / study notes:** Typo in comment (“outgong”) is textual only; do not over-validate comments.

### `hex-data-test-invalid.xml`
- **Purpose:** Numeric-format strictness test for hex literals.
- **Important symbols/config:** Many `0x...` values in ports/DSCP/protocol fields across MAC/IP/IPv6/ARP/UDP/TCP-IPv6 nodes.
- **Dependencies:** Numeric parsing rules per attribute (decimal-only vs hex-allowed).
- **Integration role:** Ensures parser rejects/accepts hex exactly where schema allows.
- **Risks / study notes:** Easy regression if generic integer parser accidentally accepts hex globally.

### `icmp-direction-test.xml`
- **Purpose:** Directional ICMP policy pattern test.
- **Important symbols/config:** `type='0'` inbound reply, `type='8'` outbound request, catch-all ICMP drop.
- **Dependencies:** ICMP type parsing + direction + priority ordering.
- **Integration role:** Verifies direction-sensitive ICMP modeling.
- **Risks / study notes:** Ordering is essential; reordering would alter behavior.

### `icmp-direction2-test.xml`
- **Purpose:** Alternate directional ICMP mapping (request inbound, reply outbound).
- **Important symbols/config:** Swapped types compared to previous file.
- **Dependencies:** Same as above.
- **Integration role:** Confirms both directional permutations parse equivalently.
- **Risks / study notes:** Useful for validating no hardcoded type-direction assumptions.

### `icmp-direction3-test.xml`
- **Purpose:** Minimal ICMP allow-out + default drop policy test.
- **Important symbols/config:** One outbound `<icmp/>`, then `<all/>` drop inout.
- **Dependencies:** Generic protocol match and terminal drop semantics.
- **Integration role:** Checks sparse policy parsing.
- **Risks / study notes:** Broad drop rule ensures no implicit allow leakage.

### `icmp-test-invalid.xml`
- **Purpose:** ICMP attribute boundary negative test.
- **Important symbols/config:** `type/code` at `12/11`, `255/255`, `256/256`; DSCP `33`.
- **Dependencies:** ICMP type/code range validation and DSCP bounds.
- **Integration role:** Ensures out-of-range ICMP values fail.
- **Risks / study notes:** `255` may be valid upper bound; invalidity may come from other fields in that rule.

### `icmpv6-test-invalid.xml`
- **Purpose:** ICMPv6 negative parsing matrix.
- **Important symbols/config:** IPv6 masks incl. `129`; ICMPv6 `type/code` up to `256`; mapped IPv4 IPv6.
- **Dependencies:** ICMPv6 + IPv6 validators.
- **Integration role:** IPv6 counterpart to ICMP invalid tests.
- **Risks / study notes:** Distinguish ICMPv4 vs ICMPv6 allowed type/code ranges.

### `igmp-test.xml`
- **Purpose:** Positive IGMP rule parsing.
- **Important symbols/config:** `<igmp>` with src/dst IP qualifiers and DSCP; duplicate inbound.
- **Dependencies:** IGMP protocol node support.
- **Integration role:** Confirms less-common protocol handling.
- **Risks / study notes:** Duplicate rule checks stable serialization.

### `ip-test-invalid.xml`
- **Purpose:** Broad IPv4 negative validation set.
- **Important symbols/config:** Protocol by name and numeric (`udp`, `17`, `255`, `256`), DSCP `63/64`, diverse netmasks (`255.255.255.127` etc.), ports.
- **Dependencies:** IPv4 mask contiguity checks, protocol range checks, DSCP range checks.
- **Integration role:** Core stress file for IPv4 schema strictness.
- **Risks / study notes:** Several masks are non-contiguous; catches netmask parser bugs.

### `ipset-test.xml`
- **Purpose:** IP set integration parsing test.
- **Important symbols/config:** `ipset`, `ipsetflags` case/duplicates (`SRC,DST,SRC`), variable name `$IPSETNAME`, state combos, `inout`.
- **Dependencies:** ipset attribute parser, variable substitution, flag normalization.
- **Integration role:** Ensures rule-to-ipset linkages survive XML parsing.
- **Risks / study notes:** Duplicate/varied-case flags reveal dedup/canonicalization behavior.

### `ipt-no-macspoof-test.xml`
- **Purpose:** MAC anti-spoofing style negative match behavior.
- **Important symbols/config:** `match='no'` with `srcmacaddr`, drop on `inout` and `in`.
- **Dependencies:** Match inversion semantics and MAC predicate translation.
- **Integration role:** Tests iptables-style “not match” generation.
- **Risks / study notes:** Comment notes intentional non-`$MAC` literal to keep test deterministic.

### `ipv6-test-invalid.xml`
- **Purpose:** Comprehensive IPv6 negative rule matrix.
- **Important symbols/config:** Mixed protocol encodings (`udp`, `6`, `18`, `icmpv6`), port overflows (`65536`), ICMPv6 type/code combinations, mapped IPv4 IPv6, complex masks.
- **Dependencies:** IPv6 address/mask validation, protocol-to-field compatibility, port/type/code range checks.
- **Integration role:** Central invalid corpus for IPv6 rule grammar.
- **Risks / study notes:** Includes semantically incomplete ICMPv6 specs (type-only/code-only) to test constraint logic.

### `iter-test1.xml`
- **Purpose:** Variable placeholder syntax baseline.
- **Important symbols/config:** `$A`, `$B` substitutions in IP/port fields.
- **Dependencies:** Variable expansion engine in nwfilter references.
- **Integration role:** Minimal iterator/templating smoke test.
- **Risks / study notes:** No indexing here; compares against indexed variants.

### `iter-test2.xml`
- **Purpose:** Indexed variable expansion behavior test.
- **Important symbols/config:** `$A[@1]`, `$B[@2]`, `$C[@3]`, repeated and mixed protocols.
- **Dependencies:** Iterator/index parser and substitution across multiple rules.
- **Integration role:** Confirms list-like parameter addressing in template filters.
- **Risks / study notes:** Out-of-range index handling likely tested in companion expected outputs.

### `iter-test3.xml`
- **Purpose:** Whitespace-tolerant iterator syntax parsing.
- **Important symbols/config:** Irregular spacing inside indices (`$A[ 0]`, `$B[  @0 ]`).
- **Dependencies:** Robust tokenizer for variable index expressions.
- **Integration role:** Prevents fragile parsing on formatted XML.
- **Risks / study notes:** Good guard against regressions in lexer trimming logic.

### `mac-test-invalid.xml`
- **Purpose:** MAC-layer protocol-id validation.
- **Important symbols/config:** `protocolid` as symbolic (`arp`, `ipv4`) and numeric (`1536`, `15`, `65535`).
- **Dependencies:** EtherType mapping/range checks.
- **Integration role:** Ensures MAC protocol selectors are validated consistently.
- **Risks / study notes:** Distinguishes accepted symbolic names vs numeric ether types.

### `quirks-invalid.xml`
- **Purpose:** Parser robustness against malformed/quirky attributes.
- **Important symbols/config:** Multiple `<tcp>` children in one rule, invalid attrs (`srcporttend`, `dstporttend`), mixed `match='no'`.
- **Dependencies:** Schema validation + unknown attribute rejection.
- **Integration role:** Ensures parser does not silently accept typos.
- **Risks / study notes:** Multi-child same protocol in one rule can expose merge/override bugs.

### `rarp-test-invalid.xml`
- **Purpose:** RARP negative counterpart of ARP tests.
- **Important symbols/config:** Opcode/hwtype/protocoltype boundaries up to `65536`.
- **Dependencies:** RARP node support + numeric bounds.
- **Integration role:** Validates less-common L2 protocol path.
- **Risks / study notes:** Parity with ARP tests helps ensure shared validator correctness.

### `ref-rule-test.xml`
- **Purpose:** Combined filter reference + explicit rule set test.
- **Important symbols/config:** `<filterref filter='clean-traffic'/>` plus `mac`, `tcp`, `udp-ipv6` rules.
- **Dependencies:** Filter inclusion mechanism and normal rule parsing.
- **Integration role:** Checks that referenced and local rules coexist correctly.
- **Risks / study notes:** Order of inherited vs local rules may matter downstream.

### `ref-test.xml`
- **Purpose:** Minimal filter reference test.
- **Important symbols/config:** Only `<filterref filter='clean-traffic'/>`.
- **Dependencies:** Filter lookup/resolution by name.
- **Integration role:** Smoke test for reference-only filter definitions.
- **Risks / study notes:** Fails if fixture catalog lacks `clean-traffic`.

### `sctp-ipv6-test-invalid.xml`
- **Purpose:** SCTP/IPv6 boundary and validity test (negative).
- **Important symbols/config:** IPv6 masks incl. `129`, DSCP `63`, port upper bounds (`65536`).
- **Dependencies:** SCTP parser + IPv6/port validators.
- **Integration role:** Protocol-specific invalid coverage for SCTP over IPv6.
- **Risks / study notes:** Mirrors TCP/UDP IPv6 invalid structure for consistency checks.

### `sctp-test-invalid.xml`
- **Purpose:** SCTP (IPv4) boundary negative test.
- **Important symbols/config:** `srcipmask='32'`, DSCP up to `63`, port overflow `256/65536`.
- **Dependencies:** SCTP + port range validation.
- **Integration role:** IPv4 companion to SCTP IPv6 invalid tests.
- **Risks / study notes:** Helps verify shared port validator across transport protocols.

### `stp-test.xml`
- **Purpose:** STP field parsing and action diversity test.
- **Important symbols/config:** Chain `stp-xyz`; actions `continue/return/reject`; many STP hex and range fields (`root-*`, `sender-*`, timers).
- **Dependencies:** STP-specific grammar and numeric parsing.
- **Integration role:** Exercises uncommon protocol branch and non-accept/drop actions.
- **Risks / study notes:** High attribute density makes this a good regression sentinel.

### `tcp-ipv6-test-invalid.xml`
- **Purpose:** TCP over IPv6 negative validation.
- **Important symbols/config:** IPv6 source with invalid mask `129`, DSCP `63`, port overflow (`256`, `65536`).
- **Dependencies:** TCP/IPv6 + port/dscp validators.
- **Integration role:** Ensures strict transport+IPv6 checks.
- **Risks / study notes:** Same pattern as UDP/SCTP IPv6 invalid fixtures.

### `tcp-test-invalid.xml`
- **Purpose:** TCP negative matrix including state/flag semantics.
- **Important symbols/config:** `statematch='false'/'0'`, `state='NONE'`, `flags='SYN/ALL'`, `SYN/SYN,ACK`, `RST/NONE`, `PSH/`.
- **Dependencies:** TCP flag grammar parser, boolean parsing, state compatibility logic.
- **Integration role:** Strong validator test for nuanced TCP rule fields.
- **Risks / study notes:** Flag-mask parsing is error-prone; this file targets that.

### `udp-ipv6-test-invalid.xml`
- **Purpose:** UDP/IPv6 invalid value coverage.
- **Important symbols/config:** malformed IPv6 (`a:b:c`), mask `129`, DSCP `63`, ports to `65536`.
- **Dependencies:** UDP IPv6 address parser and numeric bounds.
- **Integration role:** Captures invalid address and port conditions together.
- **Risks / study notes:** Short malformed IPv6 token is a key lexical failure case.

### `udp-test-invalid.xml`
- **Purpose:** UDP/IPv4 boundary test (negative).
- **Important symbols/config:** DSCP `63`, port overflow values (`256`, `65536`), fixed `srcipmask='32'`.
- **Dependencies:** UDP and generic port validators.
- **Integration role:** Baseline negative transport-layer checks for UDP.
- **Risks / study notes:** Complements TCP/SCTP parity testing.

### `udplite-ipv6-test-invalid.xml`
- **Purpose:** UDP-Lite IPv6 invalid parsing test.
- **Important symbols/config:** IPv6 masks `127/128/129`, mapped IPv4 IPv6, DSCP `33`.
- **Dependencies:** UDPLite protocol node + IPv6 field validators.
- **Integration role:** Ensures minor protocol variants receive same validation rigor.
- **Risks / study notes:** Easy area for missed validation due to lower protocol usage.

### `udplite-test.xml`
- **Purpose:** Positive UDPLite (IPv4) parsing fixture.
- **Important symbols/config:** `<udplite>` with IP/mask/DSCP, repeated inbound rule.
- **Dependencies:** UDPLite parser.
- **Integration role:** Positive control for UDPLite family.
- **Risks / study notes:** Duplicate row again useful for stable output tests.

### `vlan-test-invalid.xml`
- **Purpose:** VLAN attribute/range negative test.
- **Important symbols/config:** `vlanid='0x123'`, `1234`, `0xffff`; `encap-protocol='arp'/'0x1234'`; varied actions/directions.
- **Dependencies:** VLAN ID bounds, EtherType/encapsulation validators, action handling.
- **Integration role:** Validates L2 VLAN parser strictness under multiple action types.
- **Risks / study notes:** Mix of hex/decimal and large IDs targets numeric parser inconsistencies.

