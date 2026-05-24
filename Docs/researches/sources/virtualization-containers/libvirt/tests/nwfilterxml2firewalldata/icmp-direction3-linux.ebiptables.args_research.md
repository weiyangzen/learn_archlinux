# Research: sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/icmp-direction3-linux.ebiptables.args

Source group: `group-029738-f39ab3ae95d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/ah-ipv6-linux.ebiptables.args`
- Purpose: Golden expected `ip6tables` translation for `ah-ipv6` rules.
- Key symbols/config: Chains `FJ/FP/HJ-vnet0`, `-p ah`, MAC/IP/mask filters, DSCP values `2/33`, conntrack `ctstate` + `ctdir`.
- Dependencies/integration: Consumed by nwfilter XML-to-firewall test harness; paired with `ah-ipv6.xml`.
- Risks/study notes: Validates IPv6 + IPv4-mapped IPv6 handling and direction/state inversion correctness.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/ah-ipv6.xml`
- Purpose: Input filter definition for AH over IPv6 translation tests.
- Key symbols/config: `<ah-ipv6>` with `srcmacaddr`, src/dst IPv6 masks, DSCP, `direction='in|out'`.
- Dependencies/integration: Parsed by libvirt nwfilter compiler; expected output in `ah-ipv6-linux.ebiptables.args`.
- Risks/study notes: Good reference for mask normalization and per-direction rule expansion.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/ah-linux.ebiptables.args`
- Purpose: Expected `iptables` output for IPv4 AH rules.
- Key symbols/config: `-p ah`, MAC + IPv4 CIDR conversion (`/32`, `/22`), DSCP and conntrack original/reply paths.
- Dependencies/integration: Paired with `ah.xml` for regression checks.
- Risks/study notes: Contains duplicated in-rules; useful for checking deterministic duplicate emission behavior.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/ah.xml`
- Purpose: Source XML for IPv4 AH rule translation.
- Key symbols/config: `<ah>` elements with IPv4 netmask forms (`255.255.255.255`, `22`), DSCP.
- Dependencies/integration: Feeds nwfilter translator; compared against `ah-linux...args`.
- Risks/study notes: Confirms numeric/prefix mask parsing and duplicate rule preservation.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/all-ipv6-linux.ebiptables.args`
- Purpose: Expected IPv6 rules for protocol wildcard `all-ipv6`.
- Key symbols/config: `-p all`, FJ/FP/HJ chain symmetry, DSCP + conntrack, mixed IPv6 and IPv4-mapped IPv6 addresses.
- Dependencies/integration: Output oracle for `all-ipv6.xml`.
- Risks/study notes: Ensures generic protocol selector still applies directional/conntrack scaffolding.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/all-ipv6.xml`
- Purpose: XML input testing generic IPv6 protocol matching.
- Key symbols/config: `<all-ipv6>` with MAC, src/dst IPv6/mask, DSCP.
- Dependencies/integration: Maps to `ip6tables` oracle file.
- Risks/study notes: Useful baseline when protocol-specific behavior should not alter expansion pattern.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/all-linux.ebiptables.args`
- Purpose: Expected IPv4 wildcard-protocol rules (`-p all`).
- Key symbols/config: MAC/IP selectors, DSCP, conntrack original/reply logic.
- Dependencies/integration: Paired with `all.xml`.
- Risks/study notes: Includes duplicate segments, so ordering/idempotence checks matter.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/all.xml`
- Purpose: Input for generic IPv4 “all traffic” rules.
- Key symbols/config: `<all>` with out/in directions, masks, DSCP.
- Dependencies/integration: Compiled and compared with `all-linux...args`.
- Risks/study notes: Verifies no protocol-specific match module is added.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/arp-linux.ebiptables.args`
- Purpose: Expected ARP rule translation to `ebtables`.
- Key symbols/config: EtherType `0x806`, ARP htype/opcode/ptype fields, gratuitous ARP, libvirt `J/P` chains.
- Dependencies/integration: Oracle for `arp.xml`.
- Risks/study notes: Covers symbolic opcode (`Request`) and boundary-like numeric values (255/256/65535).

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/arp.xml`
- Purpose: ARP XML test vectors.
- Key symbols/config: `<arp>` with MAC masks, `hwtype`, `protocoltype`, `opcode`, gratuitous flag.
- Dependencies/integration: Compiles to `ebtables` args file.
- Risks/study notes: Good source for symbolic-to-numeric opcode conversion validation.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/comment-linux.ebiptables.args`
- Purpose: Expected output for comment handling/escaping across `ebtables`, `iptables`, `ip6tables`.
- Key symbols/config: `-m comment --comment ...` with shell-sensitive characters, plus protocol-specific filters.
- Dependencies/integration: Golden file for `comment.xml`.
- Risks/study notes: High-value injection/escaping regression target; confirms literal preservation, not shell execution.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/comment.xml`
- Purpose: XML inputs stressing `comment` attribute serialization.
- Key symbols/config: Mixed `<mac>/<ip>/<ipv6>/<arp>/<udp>/<tcp-ipv6>/...` and escaped XML entities.
- Dependencies/integration: Translates to multi-backend args file.
- Risks/study notes: Critical for quote/backslash/entity correctness and prevention of malformed command strings.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/conntrack-linux.ebiptables.args`
- Purpose: Expected conntrack-oriented filtering with connection limits.
- Key symbols/config: `-m connlimit --connlimit-above`, `-m conntrack` with `ctstate`/`ctdir`.
- Dependencies/integration: Oracle for `conntrack.xml`.
- Risks/study notes: Combines action precedence (drop before accept) with directional state handling.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/conntrack.xml`
- Purpose: Input testing connlimit + default allow flow.
- Key symbols/config: `<icmp connlimit-above='1'>`, `<tcp connlimit-above='2'>`, `<all/>`.
- Dependencies/integration: Compiled to `iptables` connlimit rules.
- Risks/study notes: Priority `500` shared across rules, so stable ordering assumptions are important.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/esp-ipv6-linux.ebiptables.args`
- Purpose: Expected `ip6tables` output for ESP over IPv6.
- Key symbols/config: `-p esp`, DSCP, MAC/IP masks, conntrack direction inversion.
- Dependencies/integration: Paired with `esp-ipv6.xml`.
- Risks/study notes: Mirrors AH/all patterns; good for protocol-substitution correctness.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/esp-ipv6.xml`
- Purpose: ESP IPv6 source filter definitions.
- Key symbols/config: `<esp-ipv6>` with src/dst IPv6 and DSCP.
- Dependencies/integration: Should render to `esp-ipv6-linux...args`.
- Risks/study notes: Confirms no ESP-specific extra matches are incorrectly injected.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/esp-linux.ebiptables.args`
- Purpose: Expected IPv4 ESP iptables rules.
- Key symbols/config: `-p esp`, `/32` and `/22` masks, DSCP and conntrack.
- Dependencies/integration: Oracle for `esp.xml`.
- Risks/study notes: Duplicate entries again test deterministic expansion.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/esp.xml`
- Purpose: XML test input for IPv4 ESP rules.
- Key symbols/config: `<esp>` out/in rules with DSCP and masks.
- Dependencies/integration: Compiled to `esp-linux...args`.
- Risks/study notes: Straight protocol variant of AH/all suite.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/example-1-linux.ebiptables.args`
- Purpose: Expected rules for simple policy example (SSH+ICMP+allow+default drop).
- Key symbols/config: Port/type matches, conntrack stateful accept, final `DROP` on all chains.
- Dependencies/integration: Oracle for `example-1.xml`.
- Risks/study notes: Demonstrates priority-based layered policy and terminal deny behavior.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/example-1.xml`
- Purpose: Readable sample policy in nwfilter DSL.
- Key symbols/config: Commented rules with priorities 100/200/300/1000 and `direction='in'/'inout'`.
- Dependencies/integration: Functional example translated into previous args file.
- Risks/study notes: Text comment says “outgoing” for a direction `in` rule; useful to check docs vs semantics.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/example-2-linux.ebiptables.args`
- Purpose: Expected stateful ingress/egress policy with comments.
- Key symbols/config: `ESTABLISHED,RELATED`, FTP/SSH ports, ICMP NEW, DNS egress, final drop.
- Dependencies/integration: Oracle for `example-2.xml`.
- Risks/study notes: Validates `RELATED` handling and comment propagation.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/example-2.xml`
- Purpose: More realistic stateful policy example.
- Key symbols/config: `state=` attributes per rule, comments, direction split.
- Dependencies/integration: Compiles to `example-2-linux...args`.
- Risks/study notes: Good study case for connection lifecycle policy modeling.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/hex-data-linux.ebiptables.args`
- Purpose: Expected numeric conversion results from hex-form XML values.
- Key symbols/config: Hex to decimal ports/DSCP/protocols across `ebtables` + `iptables` + `ip6tables`.
- Dependencies/integration: Paired with `hex-data.xml`.
- Risks/study notes: Core regression for base conversion correctness and mixed-family handling.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/hex-data.xml`
- Purpose: Source rules encoded heavily in hex literals.
- Key symbols/config: `0x...` for ports, DSCP, protocol IDs, ARP fields.
- Dependencies/integration: Should normalize numerics in generated args.
- Risks/study notes: Detects parser bugs with radix handling and signed/overflow edge cases.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/icmp-direction-linux.ebiptables.args`
- Purpose: Expected directional ICMP echo policy translation.
- Key symbols/config: Incoming type `0`, outgoing type `8`, final protocol-specific drop.
- Dependencies/integration: Oracle for `icmp-direction.xml`.
- Risks/study notes: Confirms direction maps to opposite source/destination semantics in chain expansion.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/icmp-direction.xml`
- Purpose: XML policy for echo-reply-in / echo-request-out.
- Key symbols/config: `<icmp type='0|8'>`, priorities, final drop.
- Dependencies/integration: Generates previous args file.
- Risks/study notes: Useful sanity check for ping policy templates.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/icmp-direction2-linux.ebiptables.args`
- Purpose: Reverse-direction ICMP counterpart output.
- Key symbols/config: Incoming type `8`, outgoing type `0`, then drop.
- Dependencies/integration: Oracle for `icmp-direction2.xml`.
- Risks/study notes: Ensures the translator does not hardcode echo-request assumptions.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/icmp-direction2.xml`
- Purpose: XML for incoming echo request / outgoing reply.
- Key symbols/config: Same structure as direction1 with swapped types.
- Dependencies/integration: Compiles to `icmp-direction2-linux...args`.
- Risks/study notes: Pairwise comparison with direction1 is a good regression technique.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/icmp-direction3-linux.ebiptables.args`
- Purpose: Expected output for “allow outbound ICMP, drop everything else”.
- Key symbols/config: Conntrack `Original/Reply` expansion for ICMP + final all-protocol drops.
- Dependencies/integration: Oracle for `icmp-direction3.xml`.
- Risks/study notes: Demonstrates fallback deny not limited to ICMP.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/icmp-direction3.xml`
- Purpose: Minimal rule-set with outbound ICMP allow.
- Key symbols/config: `<icmp/>` accept + `<all/>` drop.
- Dependencies/integration: Compiles to previous args.
- Risks/study notes: Good baseline for default-deny behavior with one exception.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/icmp-linux.ebiptables.args`
- Purpose: IPv4 ICMP-specific translation with type/code and DSCP.
- Key symbols/config: `--icmp-type 12/11` and `255/255`, MAC/IP filters.
- Dependencies/integration: Oracle for `icmp.xml`.
- Risks/study notes: Checks max ICMP type/code acceptance and mask parsing.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/icmp.xml`
- Purpose: ICMP XML inputs for in/out rules.
- Key symbols/config: `<icmp type code>` plus dscp and src/dst addressing.
- Dependencies/integration: Converts to `icmp-linux...args`.
- Risks/study notes: Tests combined semantic of ICMP + DSCP + directional constraints.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/icmpv6-linux.ebiptables.args`
- Purpose: Expected IPv6 ICMP translation.
- Key symbols/config: `-p icmpv6`, `--icmpv6-type`, MAC filters, multiple source forms.
- Dependencies/integration: Oracle for `icmpv6.xml`.
- Risks/study notes: Includes IPv4-mapped IPv6 source case, important dual-stack edge.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/icmpv6.xml`
- Purpose: ICMPv6 source filter definitions.
- Key symbols/config: `<icmpv6>` with type/code and IPv6 masking.
- Dependencies/integration: Expected result in `icmpv6-linux...args`.
- Risks/study notes: Confirms ICMPv6 module selection and numeric range handling.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/igmp-linux.ebiptables.args`
- Purpose: IPv4 IGMP translation oracle.
- Key symbols/config: `-p igmp`, DSCP + conntrack direction, repeated in-rules.
- Dependencies/integration: Paired with `igmp.xml`.
- Risks/study notes: Useful for protocols without ports but still state-tracked.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/igmp.xml`
- Purpose: IGMP XML test inputs.
- Key symbols/config: `<igmp>` in/out, src/dst IP masks, DSCP.
- Dependencies/integration: Compiles to `igmp-linux...args`.
- Risks/study notes: Duplicate inbound rules verify stable duplication.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/ip-linux.ebiptables.args`
- Purpose: Expected `ebtables` L2+IPv4 matches for generic `<ip>`.
- Key symbols/config: EtherType `ipv4`, IP src/dst masks, protocol numbers, ports, `ip-tos`.
- Dependencies/integration: Oracle for `ip.xml`.
- Risks/study notes: Validates netmask-to-prefix conversion and protocol-name/number mapping.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/ip.xml`
- Purpose: Generic IPv4 rule source including MAC-layer constraints.
- Key symbols/config: `<ip>` with protocol as name (`udp`) and numeric (`17`,`255`), DSCP and masks.
- Dependencies/integration: Compiles to `ebtables` args.
- Risks/study notes: Good parser study for mixed representations in one file.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/ipset-linux.ebiptables.args`
- Purpose: Expected translation for ipset-based matching.
- Key symbols/config: `-m set --match-set`, varying flag order/case, conntrack-aware and state NONE cases.
- Dependencies/integration: Oracle for `ipset.xml`.
- Risks/study notes: Critical for ipset flag normalization (`src,dst` permutations) and variable expansion.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/ipset.xml`
- Purpose: XML test vectors for ipset name/flags behavior.
- Key symbols/config: `ipset='tck_test'` and `$IPSETNAME`, `ipsetflags` case variants, comments.
- Dependencies/integration: Emits `iptables` match-set rules.
- Risks/study notes: Verifies placeholder resolution and case-insensitive flag parsing.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/ipt-no-macspoof-linux.ebiptables.args`
- Purpose: Expected anti-spoof drop rules.
- Key symbols/config: `-m mac '!' --mac-source ... -j DROP` in `FP-vnet0`.
- Dependencies/integration: Oracle for `ipt-no-macspoof.xml`.
- Risks/study notes: Negated match syntax can be backend-sensitive; good compatibility check.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/ipt-no-macspoof.xml`
- Purpose: XML for `match='no'` MAC rules.
- Key symbols/config: `<all match='no' srcmacaddr=...>` with inout/in directions.
- Dependencies/integration: Must produce negated MAC iptables matches.
- Risks/study notes: Comments indicate deliberate avoidance of `$MAC` to keep tests deterministic.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/ipv6-linux.ebiptables.args`
- Purpose: Comprehensive `ebtables` IPv6 translation matrix.
- Key symbols/config: IPv6 masks, protocol numbers (`6`,`18`,`58`), port ranges, ICMPv6 type/code ranges.
- Dependencies/integration: Oracle for `ipv6.xml`.
- Risks/study notes: High coverage file for range-boundary formatting and inout dual-chain generation.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/ipv6.xml`
- Purpose: Rich IPv6 source rules including protocol/ICMPv6 variants.
- Key symbols/config: `<ipv6>` with MAC masks, mixed protocol identifiers, type/code range forms.
- Dependencies/integration: Compiles to previous long args file.
- Risks/study notes: Best single file to study IPv6 field grammar and optional-attribute interactions.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/iter1-linux.ebiptables.args`
- Purpose: Expected expansion of variable iteration (`$A`, `$B`) for one rule.
- Key symbols/config: Repeated tcp rules over multiple source IPs/ports with DSCP 2.
- Dependencies/integration: Oracle for `iter1.xml`.
- Risks/study notes: Demonstrates cartesian expansion semantics from variable lists.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/iter1.xml`
- Purpose: Minimal variable-substitution test source.
- Key symbols/config: `<tcp srcipaddr='$A' srcportstart='$B'>`.
- Dependencies/integration: Produces expanded sequence in `iter1-linux...args`.
- Risks/study notes: Useful entry point for understanding nwfilter iterator syntax.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/iter2-linux.ebiptables.args`
- Purpose: Large oracle for complex indexed iteration and multi-rule cartesian products.
- Key symbols/config: Indexed vars `$A[@1]`, `$B[@2]`, `$C[@3]`; tcp/udp/sctp variations and DSCP 1..6.
- Dependencies/integration: Paired with `iter2.xml`.
- Risks/study notes: High risk of off-by-one/index parsing bugs; ordering guarantees are crucial.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/iter2.xml`
- Purpose: Complex variable/index grammar test.
- Key symbols/config: Multiple rules with indexed and non-indexed variable references.
- Dependencies/integration: Drives massive expansion in `iter2-linux...args`.
- Risks/study notes: Key file for validating parser treatment of arrays and mixed index modes.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/iter3-linux.ebiptables.args`
- Purpose: Oracle for whitespace-tolerant index parsing.
- Key symbols/config: Similar to iter2 subset but normalized outputs from spaced index syntax.
- Dependencies/integration: Paired with `iter3.xml`.
- Risks/study notes: Confirms whitespace inside `$A[ 0]` forms is ignored appropriately.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/iter3.xml`
- Purpose: Input stressing variable index whitespace/formatting robustness.
- Key symbols/config: `$A[ 0]`, `$B[  @0 ]`, etc.
- Dependencies/integration: Should map cleanly to normalized args in `iter3-linux...args`.
- Risks/study notes: Parser-trim behavior is the central assertion.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/mac-linux.ebiptables.args`
- Purpose: Expected `ebtables` output for raw MAC/EtherType filters.
- Key symbols/config: EtherTypes by name and decimal (`arp`, `ipv4`, `1536`, `65535`) mapped to hex.
- Dependencies/integration: Oracle for `mac.xml`.
- Risks/study notes: Good for protocolid normalization and numeric conversion.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/mac.xml`
- Purpose: Source definitions for MAC-level rules.
- Key symbols/config: `<mac>` with src/dst mask and protocolid variants.
- Dependencies/integration: Compiles to `mac-linux...args`.
- Risks/study notes: Tests accepted protocolid syntaxes across symbolic and numeric inputs.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/rarp-linux.ebiptables.args`
- Purpose: Expected RARP handling in `ebtables`.
- Key symbols/config: EtherType `0x8035`, ARP-like field matches, explicit chain creation + PREROUTING jump.
- Dependencies/integration: Oracle for `rarp.xml`.
- Risks/study notes: Includes infrastructure commands (`-N`, PREROUTING hook), not only match lines.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/rarp.xml`
- Purpose: RARP XML vectors mirroring ARP attribute space.
- Key symbols/config: `<rarp>` with opcode/hwtype/protocoltype and MAC endpoints.
- Dependencies/integration: Emits `rarp-linux...args`.
- Risks/study notes: Useful to compare ARP vs RARP code paths and EtherType selection.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/ref-rule.xml`
- Purpose: Reference test combining `filterref` with local rules.
- Key symbols/config: `<filterref filter='clean-traffic'/>` plus `<mac>`, `<tcp>`, `<udp-ipv6>`.
- Dependencies/integration: Relies on external filter resolution in test environment.
- Risks/study notes: Integration-focused; behavior depends on referenced filter availability/version.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/ref.xml`
- Purpose: Minimal filter reference-only test.
- Key symbols/config: Single `<filterref filter='clean-traffic'/>`.
- Dependencies/integration: Checks inclusion mechanism independent of local rules.
- Risks/study notes: Failures here often indicate resolver/lookup issues, not match translation issues.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/sctp-ipv6-linux.ebiptables.args`
- Purpose: Expected SCTP IPv6 command generation.
- Key symbols/config: `-p sctp`, DSCP tiers, src/dst port ranges including boundary values.
- Dependencies/integration: Oracle for `sctp-ipv6.xml`.
- Risks/study notes: Validates port inversion between in/out directions and IPv4-mapped IPv6 address support.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/sctp-ipv6.xml`
- Purpose: SCTP-over-IPv6 source rules.
- Key symbols/config: `<sctp-ipv6>` with optional ports and DSCP.
- Dependencies/integration: Compiled to matching ip6tables args.
- Risks/study notes: Range endpoints (`255..256`, `65535`) are edge-sensitive.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/sctp-linux.ebiptables.args`
- Purpose: SCTP IPv4 expected output.
- Key symbols/config: `-p sctp`, stateful in/out patterns, DSCP and port ranges.
- Dependencies/integration: Oracle for `sctp.xml`.
- Risks/study notes: Similar to TCP/UDP suite but SCTP module differences make it a separate regression target.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/sctp.xml`
- Purpose: SCTP IPv4 rule definitions.
- Key symbols/config: `<sctp>` with src/dst IP, DSCP, bounded port ranges.
- Dependencies/integration: Generates `sctp-linux...args`.
- Risks/study notes: Includes exact `/32` masks; good for prefix vs dotted mask consistency checks.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/stp-linux.ebiptables.args`
- Purpose: Expected STP-specific `ebtables` chain orchestration.
- Key symbols/config: Custom chains `J-vnet0-stp-xyz`/`P-vnet0-stp-xyz`, bridge dest MAC `01:80:c2:00:00:00`, multiple STP field ranges.
- Dependencies/integration: Oracle for `stp.xml`.
- Risks/study notes: Includes chain flush/delete/create lifecycle; ordering is critical.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/stp.xml`
- Purpose: Source for STP field matching and actions.
- Key symbols/config: `<stp>` attributes for root/sender priorities, costs, timers; actions `continue/return/reject`.
- Dependencies/integration: Maps to STP-capable ebtables commands.
- Risks/study notes: Complex numeric ranges; good candidate for parser boundary tests.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/target-linux.ebiptables.args`
- Purpose: Action-mapping oracle for accept/drop/reject across in/out/inout and L2/L3 families.
- Key symbols/config: `-j ACCEPT|DROP|REJECT` plus comment propagation; includes mac and all-protocol rules.
- Dependencies/integration: Paired with `target.xml`.
- Risks/study notes: High-value for verifying action semantics and directional chain placements.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/target.xml`
- Purpose: Input matrix of actions + directions.
- Key symbols/config: `<all>` and `<mac>` rules with comments and varied directions.
- Dependencies/integration: Should produce full action matrix in args file.
- Risks/study notes: Spot-check mismatched direction labels in comments vs rule attributes to avoid test misread.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/target2-linux.ebiptables.args`
- Purpose: Expected precedence test with state NONE, protocol-specific reject, then global drop.
- Key symbols/config: tcp port 22/80 accepts, `REJECT` for tcp catch-all, `DROP` for all.
- Dependencies/integration: Oracle for `target2.xml`.
- Risks/study notes: Demonstrates layering and terminal rule precedence in chain evaluation.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/target2.xml`
- Purpose: Compact target-action precedence policy.
- Key symbols/config: `state='NONE'` on explicit port rules; reject tcp; drop all.
- Dependencies/integration: Compiled to `target2-linux...args`.
- Risks/study notes: Useful for understanding stateless exceptions before stateful defaults.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/tcp-ipv6-linux.ebiptables.args`
- Purpose: Expected TCP IPv6 translations with DSCP/ports/state.
- Key symbols/config: `-p tcp`, MAC/IP selectors, port ranges, conntrack original/reply.
- Dependencies/integration: Oracle for `tcp-ipv6.xml`.
- Risks/study notes: Covers normal and IPv4-mapped IPv6 source forms plus boundary ports.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/tcp-ipv6.xml`
- Purpose: TCP IPv6 source rules.
- Key symbols/config: `<tcp-ipv6>` with optional ports and DSCP levels.
- Dependencies/integration: Compiles to corresponding ip6tables args.
- Risks/study notes: Straight comparison file for protocol parity against UDP/SCTP IPv6 cases.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/tcp-linux.ebiptables.args`
- Purpose: Expected IPv4 TCP rule generation including statematch-disabled cases and flags.
- Key symbols/config: Standard conntrack-wrapped rules plus `--tcp-flags` rules for `state=NONE`.
- Dependencies/integration: Oracle for `tcp.xml`.
- Risks/study notes: Critical for `statematch='false'/'0'` behavior and explicit flag mask translation.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/tcp.xml`
- Purpose: TCP XML coverage for stateful, stateless, and flag-specific matching.
- Key symbols/config: `statematch='false|0'`, `state='NONE'`, `flags='SYN/ALL'` etc.
- Dependencies/integration: Feeds complex `tcp-linux...args` output.
- Risks/study notes: One of the main files for state-machine interpretation correctness.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/udp-ipv6-linux.ebiptables.args`
- Purpose: Expected UDP IPv6 command generation.
- Key symbols/config: `-p udp`, DSCP 2/33/63, port ranges, conntrack directions.
- Dependencies/integration: Oracle for `udp-ipv6.xml`.
- Risks/study notes: Includes non-canonical address form `::a:b:c`; verifies parser acceptance.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/udp-ipv6.xml`
- Purpose: UDP IPv6 input rules.
- Key symbols/config: `<udp-ipv6>` with srcip variants, ports, DSCP.
- Dependencies/integration: Compiles to prior args file.
- Risks/study notes: Useful for dual representation testing (`a:b:c::d:e:f` vs compressed forms).

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/udp-linux.ebiptables.args`
- Purpose: IPv4 UDP translation oracle.
- Key symbols/config: `-p udp`, DSCP tiers, conntrack ctdir, boundary ports.
- Dependencies/integration: Paired with `udp.xml`.
- Risks/study notes: Similar to TCP/SCTP but without flags, making it a clean transport baseline.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/udp.xml`
- Purpose: UDP IPv4 source filters.
- Key symbols/config: `<udp>` with src/dst IP masks, DSCP, and port range attributes.
- Dependencies/integration: Generates `udp-linux...args`.
- Risks/study notes: Confirms consistent field-to-argument mapping across transport families.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/udplite-ipv6-linux.ebiptables.args`
- Purpose: Expected UDPLite IPv6 translation.
- Key symbols/config: `-p udplite`, DSCP and conntrack patterns matching AH/ESP/all style.
- Dependencies/integration: Oracle for `udplite-ipv6.xml`.
- Risks/study notes: Ensures less-common protocol token is recognized in IPv6 backend.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/udplite-ipv6.xml`
- Purpose: UDPLite IPv6 XML inputs.
- Key symbols/config: `<udplite-ipv6>` with MAC/src/dst IPv6 and DSCP.
- Dependencies/integration: Compiles to udplite IPv6 args.
- Risks/study notes: Good coverage for protocol-name normalization of non-mainstream transports.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/udplite-linux.ebiptables.args`
- Purpose: Expected UDPLite IPv4 iptables rules.
- Key symbols/config: `-p udplite`, conntrack original/reply, DSCP and masks.
- Dependencies/integration: Paired with `udplite.xml`.
- Risks/study notes: Duplicate inbound entries again check stable output ordering.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/udplite.xml`
- Purpose: UDPLite IPv4 source rule definitions.
- Key symbols/config: `<udplite>` in/out with DSCP and source masks.
- Dependencies/integration: Generates `udplite-linux...args`.
- Risks/study notes: Mirrors AH/ESP/all test shape for protocol plug-in consistency.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/vlan-linux.ebiptables.args`
- Purpose: Expected VLAN match/action translation in `ebtables`.
- Key symbols/config: EtherType `0x8100`, `--vlan-id`, `--vlan-encap`, action mapping (`CONTINUE/RETURN/DROP/ACCEPT`).
- Dependencies/integration: Oracle for `vlan.xml`.
- Risks/study notes: Direction flips src/dst MAC placement between J/P chains; easy place for inversion bugs.

### `sources/virtualization-containers/libvirt/tests/nwfilterxml2firewalldata/vlan.xml`
- Purpose: VLAN XML test matrix for IDs, encapsulated protocol, and actions.
- Key symbols/config: `<vlan vlanid='0x123|1234' encap-protocol='arp|0x1234'>`.
- Dependencies/integration: Compiles to `vlan-linux...args`.
- Risks/study notes: Strong coverage of symbolic and numeric VLAN/encap conversions plus action semantics.

