# Research: sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/icmp-direction2-test.xml

Source group: `group-029740-a698cd820fa7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/ah-ipv6-test.xml`
- **Purpose:** Canonicalization test for `ah-ipv6` rule serialization.
- **Important symbols/config:** IPv6 src/dst + masks, DSCP (`2`, `33`), IPv4-mapped IPv6 (`::ffff:10.1.2.3`), direction in/out.
- **Dependencies:** nwfilter XML parser/formatter, IPv6/address-mask validators.
- **Integration role:** Verifies AH-over-IPv6 attributes survive xml->xml roundtrip.
- **Risks:** IPv4-mapped IPv6 handling and mask edge behavior can drift.
- **Study notes:** Compare with `ah-test.xml` to isolate IPv6-specific parsing paths.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/ah-test.xml`
- **Purpose:** Baseline AH (IPv4-family) rule roundtrip test.
- **Important symbols/config:** `ah` element, dst/src IP + mask, DSCP, repeated inbound rule.
- **Dependencies:** nwfilter protocol element parser for AH.
- **Integration role:** Confirms non-IPv6 AH serialization and duplicate rule stability.
- **Risks:** Duplicate rule deduplication bugs could alter expected output.
- **Study notes:** Useful control file against `ah-ipv6` behavior.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/all-ipv6-test.xml`
- **Purpose:** Test generic `all-ipv6` matcher serialization.
- **Important symbols/config:** IPv6 masks including `/127` and `/128`, DSCP, mapped IPv6 address case.
- **Dependencies:** Generic protocol matching logic + IPv6 validators.
- **Integration role:** Ensures umbrella IPv6 rule type preserves optional attributes.
- **Risks:** Overbroad matcher semantics may mask missing protocol-specific checks.
- **Study notes:** Pair with `all-test.xml` to verify family split.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/all-test.xml`
- **Purpose:** Roundtrip for generic `all` matcher in IPv4-style rules.
- **Important symbols/config:** src/dst IP fields, DSCP, duplicate inbound entry.
- **Dependencies:** Base `all` rule serializer.
- **Integration role:** Regression anchor for least-specific protocol type.
- **Risks:** Canonicalizer may normalize away repeated identical rules.
- **Study notes:** Good baseline when debugging state/action/priority ordering.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/arp-test.xml`
- **Purpose:** ARP attribute coverage and numeric boundary parsing test.
- **Important symbols/config:** MAC/masks, `hwtype`/`protocoltype`/`opcode` symbolic+numeric values (up to `65535`), `gratuitous='true'`.
- **Dependencies:** ARP field range checks and enum/string mapping.
- **Integration role:** Validates mixed symbolic/decimal ARP values survive roundtrip.
- **Risks:** Off-by-one bounds (255/256/65535) and opcode format coercion.
- **Study notes:** Check behavior symmetry with `rarp-test.xml`.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/attr-value-test.xml`
- **Purpose:** Tests repeated `filterref` parameters plus normal rules in one filter.
- **Important symbols/config:** Multiple `<parameter>` entries with same name (`a`,`b`,`c`), `filter='clean-traffic'`.
- **Dependencies:** Filterref parameter list handling and variable plumbing.
- **Integration role:** Ensures multi-valued parameter sets are retained in output order.
- **Risks:** Flattening/last-write-wins bugs may drop repeated parameters.
- **Study notes:** Compare with `ref-rule-test.xml`/`ref-test.xml` for ref-only vs ref+rules.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/chain_prefixtest1.xml`
- **Purpose:** Exercises non-root chain naming + negative filter priority.
- **Important symbols/config:** `chain='arp-testme'`, filter `priority='-650'`, ARP payload similar to `arp-test.xml`.
- **Dependencies:** Chain-name validation and signed priority parsing.
- **Integration role:** Confirms chain prefix/priority are preserved in serialization.
- **Risks:** Sanitizers may reject non-root chain names or negative priorities.
- **Study notes:** Isolates top-level filter metadata behavior from rule-body parsing.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/comment-test.xml`
- **Purpose:** Stress test for `comment` attribute escaping/retention.
- **Important symbols/config:** Comments with quotes, backticks, shell-like fragments, XML entities.
- **Dependencies:** XML escaping/unescaping path, comment field sanitizer.
- **Integration role:** Prevents serializer from mangling or executing-like transforming comment text.
- **Risks:** Entity decode/encode regressions; unsafe normalization of special characters.
- **Study notes:** Cross-check with `hex-data-test.xml` to separate comment vs numeric parsing concerns.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/conntrack-test.xml`
- **Purpose:** Tests conntrack-related `connlimit-above` on protocol rules.
- **Important symbols/config:** Drop rules for `icmp`/`tcp` with thresholds `1`/`2`, then catch-all accept.
- **Dependencies:** Stateful match attribute parsing and rule ordering semantics.
- **Integration role:** Verifies conntrack knobs roundtrip and priority ordering remains intact.
- **Risks:** Misordered rules would invert policy intent.
- **Study notes:** Useful when debugging stateful extensions in nwfilter backend generation.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/esp-ipv6-test.xml`
- **Purpose:** ESP-over-IPv6 serialization coverage.
- **Important symbols/config:** `esp-ipv6`, IPv6 masks, mapped address, DSCP.
- **Dependencies:** IPsec ESP protocol element parser (IPv6 variant).
- **Integration role:** Mirrors AH coverage for ESP path.
- **Risks:** Family-specific field validation mismatches.
- **Study notes:** Compare directly with `esp-test.xml`.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/esp-test.xml`
- **Purpose:** ESP (non-IPv6 element) roundtrip baseline.
- **Important symbols/config:** src/dst IPv4-style addressing, DSCP, duplicate inbound rule.
- **Dependencies:** ESP serializer in generic IP family branch.
- **Integration role:** Baseline for ESP element canonical output.
- **Risks:** Duplicate rule handling/regression.
- **Study notes:** Serves as control for `esp-ipv6` differences.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/example-1.xml`
- **Purpose:** Minimal policy example validating priority-driven allowlist then drop-all.
- **Important symbols/config:** Priorities `100/200/300/1000`, `direction='in'` then `inout`.
- **Dependencies:** Rule sort/order stability.
- **Integration role:** Documentation-like sample used as regression fixture.
- **Risks:** Priority or direction normalization bugs alter effective policy.
- **Study notes:** Good starter fixture for understanding filter evaluation flow.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/example-2.xml`
- **Purpose:** Stateful firewall example with comments and mixed directions.
- **Important symbols/config:** `state='ESTABLISHED,RELATED/NEW'`, FTP+SSH ports, DNS UDP, final drop.
- **Dependencies:** State parser, comment handling, port-range parsing.
- **Integration role:** Realistic end-to-end policy expression fixture.
- **Risks:** State token normalization/order can change semantics.
- **Study notes:** Compare generated backend rules against expected connection-state logic.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/hex-data-test.xml`
- **Purpose:** Numeric literal parsing in hex-prefixed forms across protocols.
- **Important symbols/config:** `0x...` in protocol IDs, ports, DSCP, ARP fields.
- **Dependencies:** Generic integer parser supporting decimal+hex.
- **Integration role:** Ensures canonicalizer accepts/preserves hex input forms.
- **Risks:** Base-conversion errors and unexpected normalization to decimal.
- **Study notes:** Pair with `comment-test.xml` and standard numeric tests for parser boundaries.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/icmp-direction-test.xml`
- **Purpose:** Direction semantics for ICMP echo reply/request pattern.
- **Important symbols/config:** inbound `type='0'`, outbound `type='8'`, final `drop inout`.
- **Dependencies:** ICMP type parsing + direction handling.
- **Integration role:** Encodes common ping policy with explicit fallback deny.
- **Risks:** Direction inversion would silently break expected access.
- **Study notes:** Triangulate with `icmp-direction2/3`.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/icmp-direction2-test.xml`
- **Purpose:** Variant with request/reply directions swapped.
- **Important symbols/config:** inbound `type='8'`, outbound `type='0'`, same drop tail.
- **Dependencies:** Same as direction-test.
- **Integration role:** Confirms parser does not hardcode type-direction assumptions.
- **Risks:** Implicit policy assumptions in translators.
- **Study notes:** Useful for regression around auto-generated ICMP helper logic.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/icmp-direction3-test.xml`
- **Purpose:** Simplified outbound ICMP allow then deny all.
- **Important symbols/config:** `<icmp/>` outbound only; tail `<all/> drop`.
- **Dependencies:** Default ICMP match behavior without type/code.
- **Integration role:** Tests broad protocol match plus deny fallback.
- **Risks:** Empty protocol element interpretation inconsistencies.
- **Study notes:** Minimal fixture for direction-only ICMP logic.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/icmp-test.xml`
- **Purpose:** ICMP attribute parsing including max type/code and optional fields.
- **Important symbols/config:** type/code `12/11`, `255/255`, and omitted type/code case.
- **Dependencies:** ICMP range validator and optional attribute serializer.
- **Integration role:** Validates precise + wildcard ICMP representations.
- **Risks:** Upper-bound handling and absent-field canonicalization bugs.
- **Study notes:** Compare semantics with ICMPv6 counterpart.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/icmpv6-test.xml`
- **Purpose:** ICMPv6 variant of ICMP parsing coverage.
- **Important symbols/config:** IPv6 addressing/masks, type/code bounds, mapped IPv6 source.
- **Dependencies:** ICMPv6 parser + IPv6 field validators.
- **Integration role:** Ensures v6 path parity for ICMP attribute handling.
- **Risks:** Cross-family mismatch in allowed ranges/normalization.
- **Study notes:** Pair with `ipv6-test.xml` ICMPv6-in-`ipv6` protocol cases.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/igmp-test.xml`
- **Purpose:** IGMP protocol element roundtrip test.
- **Important symbols/config:** IGMP with DSCP and src/dst address combinations.
- **Dependencies:** IGMP token recognition in protocol parser.
- **Integration role:** Covers less-common IP protocol element path.
- **Risks:** Rarely used protocol support may regress unnoticed.
- **Study notes:** Similar structure to AH/ESP/UDPLite fixtures.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/ip-test.xml`
- **Purpose:** Broad IPv4 `ip` element validation with protocol/ports/masks/DSCP.
- **Important symbols/config:** MAC+IP fields, DSCP max (`63`), protocol by name and numeric (`255`), varied masks.
- **Dependencies:** IPv4 validator, protocol number/name parser, port-range checks.
- **Integration role:** Core regression fixture for generic IPv4 matching.
- **Risks:** Ambiguity in protocol numeric vs symbolic normalization.
- **Study notes:** One of the key “full-field” fixtures for parser correctness.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/ipset-test.xml`
- **Purpose:** Tests `ipset`/`ipsetflags` parsing, variable references, and state combinations.
- **Important symbols/config:** `ipset='test'`, special chars `test:_.-+`, `$IPSETNAME`, repeated flags `src,dst,src`.
- **Dependencies:** ipset extension parser and variable substitution layer.
- **Integration role:** Validates integration points with host ipset-based filtering.
- **Risks:** Invalid flag dedupe/validation and variable expansion edge cases.
- **Study notes:** Especially relevant for user-supplied ipset names and template-based rules.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/ipt-no-macspoof-test.xml`
- **Purpose:** Validates anti-mac-spoof style negative match expression.
- **Important symbols/config:** `match='no'` + `srcmacaddr`, drop actions, direction in vs inout.
- **Dependencies:** Match inversion semantics in parser/backends.
- **Integration role:** Guards correctness of negated match translation.
- **Risks:** Negation mishandling flips allow/deny logic.
- **Study notes:** Small but security-relevant fixture.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/ipv6-test.xml`
- **Purpose:** Comprehensive IPv6 rule fixture including TCP/ICMPv6 forms.
- **Important symbols/config:** IPv6 MAC/IP masks, protocol as name/number, port ranges, ICMPv6 type/code ranges and partial specs, mixed priority presence.
- **Dependencies:** IPv6 parser, protocol dispatch, ICMPv6 subfield validation.
- **Integration role:** Primary complex fixture for IPv6 canonicalization behavior.
- **Risks:** Partial ICMPv6 attributes (`type` without `code`, vice versa) can expose validation gaps.
- **Study notes:** High-value file for regression triage across many attribute families.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/iter-test1.xml`
- **Purpose:** Basic iterator/variable placeholder support test.
- **Important symbols/config:** `$A`, `$B` placeholders in IP and port fields.
- **Dependencies:** Filter parameter substitution syntax handling.
- **Integration role:** Ensures unresolved template tokens are serialized predictably.
- **Risks:** Premature expansion or escaping can break template workflows.
- **Study notes:** Entry-level fixture before indexed forms in iter-test2/3.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/iter-test2.xml`
- **Purpose:** Advanced iterator syntax coverage (`[@n]`) across multiple protocols.
- **Important symbols/config:** `$A[@1]`, `$B[@2]`, `$C[@3]`, mixed same-list and cross-list references.
- **Dependencies:** Indexed iterator expression parser.
- **Integration role:** Tests richer templating grammar used in parameterized filter generation.
- **Risks:** Index parsing ambiguity and inconsistent 1-based/0-based expectations.
- **Study notes:** Critical when debugging parameter-expansion engine behavior.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/iter-test3.xml`
- **Purpose:** Alternate iterator index notation (`[n]`) compatibility check.
- **Important symbols/config:** `$A[0]`, `$A[1]`, `$B[2]`, plus mixed `[@2]`.
- **Dependencies:** Legacy/alternate index syntax support.
- **Integration role:** Protects backward compatibility for older template forms.
- **Risks:** Mixed syntax may parse inconsistently across fields.
- **Study notes:** Compare outputs with iter-test2 to infer canonical index handling.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/mac-test.xml`
- **Purpose:** Ethernet/MAC layer rule serialization and protocol ID mapping.
- **Important symbols/config:** `protocolid` symbolic (`arp`, `ipv4`) and numeric (`1536`, `65535`), optional protocolid omission.
- **Dependencies:** L2 protocol ID parser and MAC mask validator.
- **Integration role:** Baseline fixture for non-IP rule family.
- **Risks:** Ethertype symbolic/numeric conversion mismatches.
- **Study notes:** Useful when backend behavior differs between symbolic and numeric Ethertype.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/quirks-invalid.xml`
- **Purpose:** Negative/invalid structure fixture.
- **Important symbols/config:** Single `<rule>` containing two `<tcp>` elements.
- **Dependencies:** Schema/validator error path in xml2xml testing.
- **Integration role:** Confirms invalid constructs are detected, not silently normalized.
- **Risks:** If parser tolerates this, policy meaning becomes ambiguous.
- **Study notes:** Important for strictness regression checks.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/rarp-test.xml`
- **Purpose:** RARP counterpart to ARP parsing and bounds testing.
- **Important symbols/config:** Same field family as ARP, with boundary numeric values and symbolic opcode.
- **Dependencies:** RARP token handling, shared ARP-style field validators.
- **Integration role:** Ensures ARP/RARP protocol split is preserved.
- **Risks:** Shared code paths may accidentally collapse protocol distinction.
- **Study notes:** Diff against `arp-test.xml` should be mostly element name + terminal rule differences.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/ref-rule-test.xml`
- **Purpose:** Combines `filterref` inclusion with local explicit rules.
- **Important symbols/config:** `<filterref filter='clean-traffic'/>` plus `mac`, `tcp`, `udp-ipv6` rules.
- **Dependencies:** Filter reference resolver + local rule serialization.
- **Integration role:** Validates composition behavior (referenced policy + appended rules).
- **Risks:** Order/merge mistakes can change final effective policy.
- **Study notes:** Compare with pure-ref file (`ref-test.xml`) and attr parameterized ref case.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/ref-test.xml`
- **Purpose:** Minimal filter-reference-only fixture.
- **Important symbols/config:** Only top-level metadata + one `filterref`.
- **Dependencies:** Reference element parser and serializer.
- **Integration role:** Baseline for inheritance-style filter chaining.
- **Risks:** Empty-rule filters with refs may be mishandled by tooling expecting rules.
- **Study notes:** Good sanity check for ref resolution pipeline entry point.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/sctp-ipv6-test.xml`
- **Purpose:** SCTP-over-IPv6 field coverage including port ranges.
- **Important symbols/config:** DSCP values up to `63`, optional/missing dst port end, mapped IPv6.
- **Dependencies:** SCTP parser, IPv6/port validators.
- **Integration role:** Verifies SCTP IPv6 element parity with TCP/UDP family tests.
- **Risks:** SCTP less-used code path may diverge on bounds handling.
- **Study notes:** Pair with `sctp-test.xml` for family-comparison debugging.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/sctp-test.xml`
- **Purpose:** SCTP (non-IPv6 element) serialization test.
- **Important symbols/config:** src/dst IP, DSCP, port range edges (`255/256`, `65535`).
- **Dependencies:** SCTP protocol parser.
- **Integration role:** Baseline SCTP fixture across inbound/outbound rule forms.
- **Risks:** Port boundary parsing issues.
- **Study notes:** Mirrors `tcp-test`/`udp-test` layout for cross-protocol consistency checks.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/stp-test.xml`
- **Purpose:** Spanning Tree Protocol rule and action coverage.
- **Important symbols/config:** non-root chain `stp-xyz`; actions `continue/return/reject`; many STP-specific fields and hi/lo pairs in hex/decimal.
- **Dependencies:** STP field parser and action enum handling.
- **Integration role:** Covers uncommon L2 control-plane matching path.
- **Risks:** Complex numeric field set prone to truncation/normalization bugs.
- **Study notes:** High-value for validating broad action vocabulary beyond accept/drop.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/tcp-ipv6-test.xml`
- **Purpose:** TCP-over-IPv6 rule serialization including ports and DSCP.
- **Important symbols/config:** IPv6 addresses/masks, port ranges, mapped IPv6 case.
- **Dependencies:** TCP field parser + IPv6 validators.
- **Integration role:** IPv6 transport-layer baseline for TCP.
- **Risks:** Missing/partial port attributes across rules may serialize inconsistently.
- **Study notes:** Compare with `udp-ipv6` and `sctp-ipv6` for parity.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/tcp-test.xml`
- **Purpose:** TCP feature-rich fixture including `statematch` and TCP flags.
- **Important symbols/config:** `statematch='false'`, `state='NONE'`, flags (`SYN/ALL`, `SYN/SYN,ACK`, `RST/NONE`, `PSH/NONE`), port boundaries.
- **Dependencies:** TCP flag grammar parser, state matching logic.
- **Integration role:** Core regression test for TCP-specific matching semantics.
- **Risks:** Flag-expression parsing regressions can materially change packet matching.
- **Study notes:** One of the most semantically dense protocol fixtures here.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/udp-ipv6-test.xml`
- **Purpose:** UDP-over-IPv6 serialization with optional address fields.
- **Important symbols/config:** One inbound rule has `srcipmask` without explicit `srcipaddr`; mapped IPv6 + port edge case.
- **Dependencies:** UDP IPv6 parser tolerant of optional fields.
- **Integration role:** Tests optional attribute combinations in IPv6 UDP rules.
- **Risks:** Validator might incorrectly require `srcipaddr` when mask is present.
- **Study notes:** Good edge fixture for field dependency validation.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/udp-test.xml`
- **Purpose:** UDP (non-IPv6 element) standard rule coverage.
- **Important symbols/config:** DSCP variants, inbound/outbound, port-range edge values.
- **Dependencies:** UDP parser and port validators.
- **Integration role:** Baseline UDP behavior for roundtrip tests.
- **Risks:** Port bound and DSCP normalization drift.
- **Study notes:** Structured parallel to TCP/SCTP fixtures.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/udplite-ipv6-test.xml`
- **Purpose:** UDPLite-over-IPv6 protocol support check.
- **Important symbols/config:** `udplite-ipv6`, IPv6 masks, mapped IPv6 address, DSCP.
- **Dependencies:** UDPLite token support in IPv6 protocol mapping.
- **Integration role:** Ensures uncommon transport protocol is not dropped in serializer.
- **Risks:** Rare protocol path may regress with protocol table refactors.
- **Study notes:** Parallel structure with AH/ESP/IGMP IPv6 tests.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/udplite-test.xml`
- **Purpose:** UDPLite (non-IPv6) baseline serialization test.
- **Important symbols/config:** src/dst IPv4-style fields, DSCP, repeated inbound rule.
- **Dependencies:** UDPLite parser.
- **Integration role:** Companion baseline for `udplite-ipv6`.
- **Risks:** Duplicate rule handling and protocol recognition stability.
- **Study notes:** Useful when validating full protocol-name coverage matrix.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmlout/vlan-test.xml`
- **Purpose:** VLAN matcher coverage across actions and optional VLAN attributes.
- **Important symbols/config:** actions `continue/return/reject/accept/drop`, `vlanid` (hex+decimal), optional `encap-protocol` (`arp`, `0x1234`).
- **Dependencies:** VLAN element parser, Ethertype parsing, action enum support.
- **Integration role:** Validates L2 tagging filters and encapsulated protocol matching.
- **Risks:** Hex/decimal VLAN ID coercion and encap protocol mapping errors.
- **Study notes:** Complements `mac-test`/`stp-test` for lower-layer rule coverage.

