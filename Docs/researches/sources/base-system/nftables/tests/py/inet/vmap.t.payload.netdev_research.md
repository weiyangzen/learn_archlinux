# Research: sources/base-system/nftables/tests/py/inet/vmap.t.payload.netdev

Source group: `group-004196-b4be6e67b400`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/nftables/tests/py/inet/tcp.t.json.output`
- **Purpose:** Golden JSON rendering for selected TCP rules, validating parser/normalizer output (not payload bytecode).
- **Important symbols/config:** `match`, `payload.field` (`sport`, `dport`, `sequence`, `flags`), `op` (`==`), `set`, bitwise forms (`"&"`, `"|"`), terminal verdict (`accept`).
- **Dependencies:** Depends on nft JSON schema stability for expression trees and symbolic TCP flag names.
- **Integration role:** Acts as assertion target for textual rules in the paired TCP test corpus; catches regressions in JSON AST emission.
- **Risks:** Flag-expression canonicalization can change representation (`|` lists vs numeric constants), causing fragile snapshot diffs.
- **Study notes:** Good reference for how complex flag predicates and mixed scalar/set operands are serialized.

### FILE: `sources/base-system/nftables/tests/py/inet/tcp.t.payload`
- **Purpose:** Expected low-level rule translation for many TCP matches/actions (ports, sequence/ackseq, flags, window/checksum/urgptr/doff, sets/maps, verdicts).
- **Important symbols/config:**  
  - Protocol gate: `meta load l4proto` + `cmp eq ... 0x06`.  
  - Header offsets: sport `+0`, dport `+2`, seq `+4`, ackseq `+8`, doff/flags around `+12/+13`, window `+14`, checksum `+16`, urgptr `+18`.  
  - Operators: `cmp`, `range`, `lookup`, `bitwise`, `immediate`.
- **Dependencies:** Depends on nf_tables VM instruction format, register semantics, and automatic set/map materialization (`__set%d`, `__map%d`).
- **Integration role:** Main oracle for compiler/backend correctness from nft syntax to netlink-like payload instructions.
- **Risks:** Highly sensitive to optimizer/codegen changes (e.g., combined 4-byte loads for sport+dport), so legitimate backend improvements may require broad fixture updates.
- **Study notes:** Use this file to map high-level TCP syntax directly to byte offsets and instruction patterns.

### FILE: `sources/base-system/nftables/tests/py/inet/tproxy.t`
- **Purpose:** Source test cases for TPROXY syntax/validation across inet family with explicit pass/fail expectations.
- **Important symbols/config:** Chain declaration with `type filter hook prerouting priority -150`; rule status markers `;ok` / `;fail`; family-qualified forms `tproxy ip`, `tproxy ip6`, unqualified `tproxy`.
- **Dependencies:** Requires parser + semantic checks for L4 protocol constraints and address-family compatibility.
- **Integration role:** Front-door acceptance/rejection matrix for TPROXY grammar and semantic validation.
- **Risks:** Negative cases (`fail`) are regression-sensitive; relaxing validation may unintentionally flip expectations.
- **Study notes:** Includes dynamic port mapping expression example using `symhash mod 2 map`.

### FILE: `sources/base-system/nftables/tests/py/inet/tproxy.t.json`
- **Purpose:** Expected JSON AST for valid TPROXY rules.
- **Important symbols/config:** `tproxy` object fields: `family`, `addr`, `port`; map-valued `port` using `"symhash": {"mod": 2}` and set-pair mapping.
- **Dependencies:** JSON encoding rules for statements and map expressions.
- **Integration role:** Verifies structured export of TPROXY statements from parser/IR layer.
- **Risks:** Expression-shape changes (especially map-port encoding) can break snapshots without semantic changes.
- **Study notes:** Demonstrates optionality: TPROXY can carry only port, family+port, or addr+family(+port).

### FILE: `sources/base-system/nftables/tests/py/inet/tproxy.t.payload`
- **Purpose:** Expected backend instruction payload for valid TPROXY cases.
- **Important symbols/config:** `tproxy ip addr reg`, `tproxy ip6 addr reg`, `tproxy ... port reg`; immediates for IPv4/IPv6/port; `hash ... symhash() % mod 2` + lookup for dynamic port selection.
- **Dependencies:** nf_tables backend support for TPROXY statement emission and hash/map ops.
- **Integration role:** Confirms executable instruction generation after syntax and JSON stages.
- **Risks:** Register allocation and opcode form changes can cause widespread fixture churn.
- **Study notes:** Shows clear split between semantic match gating (`l4proto`) and action execution (`tproxy ...`).

### FILE: `sources/base-system/nftables/tests/py/inet/udp.t`
- **Purpose:** Source tests for UDP matching/mangling in multiple families/chains (`ip`, `ip6`, `inet`, `netdev`).
- **Important symbols/config:** Fields tested: `sport`, `dport`, `length`, `checksum`; operators: equality/inequality/range/set; writes via `udp checksum set` and `udp dport set`; explicit invalid case `udp dport set {1,2,3};fail`.
- **Dependencies:** Parser and semantic validator for UDP payload fields and mutation constraints.
- **Integration role:** Functional coverage for UDP rule language and action legality.
- **Risks:** Mutation semantics (especially checksum handling) are implementation-sensitive across hooks/families.
- **Study notes:** Includes loopback-scoped mutations (`iif "lo"`) to bound side effects in tests.

### FILE: `sources/base-system/nftables/tests/py/inet/udp.t.json`
- **Purpose:** JSON AST expectations for UDP tests, including match rules and mangle statements.
- **Important symbols/config:** `payload.protocol: "udp"` with field-specific keys; `mangle` with `key` payload selector and scalar `value`; `meta key iif` string match.
- **Dependencies:** Stable JSON schema for match, set/range, and mangle nodes.
- **Integration role:** Ensures parser/IR exports correct structured representation before backend lowering.
- **Risks:** Mangle representation is easy to regress if payload-write model changes.
- **Study notes:** Useful contrast of pure predicates vs state-changing statements in JSON form.

### FILE: `sources/base-system/nftables/tests/py/inet/udp.t.payload`
- **Purpose:** Expected instruction-level lowering for UDP tests.
- **Important symbols/config:** L4 gate `0x11`; offsets sport `+0`, dport `+2`, length `+4`, checksum `+6`; set lookups via `__set%d`; payload writes with checksum flags (`csum_flags 0x1`).
- **Dependencies:** Backend codegen for comparisons, ranges, lookups, verdict immediates, and payload write operations.
- **Integration role:** Primary oracle for UDP backend translation correctness.
- **Risks:** Packet-write/csum behavior is delicate; backend optimization or checksum strategy changes may invalidate fixtures.
- **Study notes:** Good template for how nftables encodes transport-header rewrites safely.

### FILE: `sources/base-system/nftables/tests/py/inet/udplite.t`
- **Purpose:** Source tests mirroring UDP-style coverage for UDPLite.
- **Important symbols/config:** Protocol keyword `udplite`; tested fields `sport`, `dport`, `checksum`; `csumcov` cases are present but disabled (prefixed with `-`).
- **Dependencies:** Parser support for UDPLite protocol and field set; test harness handling of disabled lines.
- **Integration role:** Validates UDPLite payload matching semantics and parity with UDP where applicable.
- **Risks:** Disabled `csumcov` lines indicate known gaps/instability; re-enabling may expose backend limitations.
- **Study notes:** Keep an eye on why `csumcov` is disabled before changing UDPLite support.

### FILE: `sources/base-system/nftables/tests/py/inet/udplite.t.json`
- **Purpose:** JSON AST expectations for active UDPLite tests.
- **Important symbols/config:** Same match/set/range structures as UDP but with `protocol: "udplite"`.
- **Dependencies:** JSON protocol discriminator handling for UDPLite.
- **Integration role:** Confirms front-end and IR preserve protocol-specific identity.
- **Risks:** Protocol aliasing bugs could accidentally serialize as UDP and still look superficially valid.
- **Study notes:** Compare directly with UDP JSON to spot intended differences (mostly protocol tag).

### FILE: `sources/base-system/nftables/tests/py/inet/udplite.t.payload`
- **Purpose:** Expected low-level payload for UDPLite matches/actions.
- **Important symbols/config:** L4 proto check `0x88` (UDPLite), same transport offsets used as UDP for tested fields; set lookups and verdict immediates.
- **Dependencies:** Backend awareness of UDPLite protocol number and payload extraction path.
- **Integration role:** Verifies final lowering for UDPLite expressions.
- **Risks:** Some generated set scopes vary (`test-ip4` vs `test-inet`), which may be brittle if allocator/scope logic changes.
- **Study notes:** Useful for confirming how much UDPLite reuses UDP codegen paths vs protocol-specific gating only.

### FILE: `sources/base-system/nftables/tests/py/inet/vmap.t`
- **Purpose:** Source tests for verdict maps (`vmap`) and concatenated keys, including raw payload slices.
- **Important symbols/config:** Key concatenation with `.` operator; mixed typed components (`iifname`, IP protocol, transport dport); payload slice syntax (`@ih,32,32`, `@th,160,128`).
- **Dependencies:** Parser support for concat keys, ranged concat elements, and verdict-map construction.
- **Integration role:** Exercises advanced lookup/key-composition semantics not covered by scalar matches.
- **Risks:** Concat width/alignment and raw-slice offsets are error-prone and architecture-sensitive.
- **Study notes:** Captures both plain set matching on concat and true verdict dispatch via vmap.

### FILE: `sources/base-system/nftables/tests/py/inet/vmap.t.json`
- **Purpose:** JSON AST expectations for concat/set/vmap expressions.
- **Important symbols/config:** `vmap` node with `key` and `data.set` pair tuples; `concat` nodes in keys and values; range inside concat key element.
- **Dependencies:** JSON schema for nested concat + map/set constructs.
- **Integration role:** Checks that high-level composite expressions serialize unambiguously.
- **Risks:** Nested structure ordering/canonicalization may drift and cause noisy snapshot updates.
- **Study notes:** Strong reference for machine-readable shape of multi-field dispatch rules.

### FILE: `sources/base-system/nftables/tests/py/inet/vmap.t.payload`
- **Purpose:** Expected instruction payload for inet-family vmap tests.
- **Important symbols/config:** Auto-created `__map%d`/`__set%d` with concatenated key material; protocol gating with `nfproto`; multi-register loads then `lookup ... dreg 0` for verdict.
- **Dependencies:** Backend concat packing rules and map lookup execution semantics.
- **Integration role:** Confirms runtime key construction matches map element encoding.
- **Risks:** Register packing order and string padding (`iifname`) are fragile; small backend changes can break expected hex blobs.
- **Study notes:** Inspect this when debugging unexpected verdict-map misses.

### FILE: `sources/base-system/nftables/tests/py/inet/vmap.t.payload.netdev`
- **Purpose:** Netdev-hook variant of vmap payload expectations.
- **Important symbols/config:** Uses `meta load protocol` (`0x0800`) in ingress context instead of inet `nfproto`; otherwise similar concat/map lookup pipeline.
- **Dependencies:** Netdev-family metadata model and hook-specific parser/backend handling.
- **Integration role:** Ensures equivalent vmap semantics across family/hook context differences.
- **Risks:** Family-specific meta-key selection (`protocol` vs `nfproto`/`l4proto`) can regress silently if refactored.
- **Study notes:** Compare side-by-side with inet payload to understand hook-dependent preconditions.

### FILE: `sources/base-system/nftables/tests/py/inet/vxlan.t`
- **Purpose:** Source tests for matching encapsulated VXLAN inner headers/fields.
- **Important symbols/config:** Requires outer `udp dport 4789` precondition for valid vxlan expressions; tests inner `vni`, inner IP/UDP/ICMP/Ether/VLAN/DSCP, concat of inner src/dst; includes invalid standalone/mutation cases.
- **Dependencies:** Tunnel expression parser and semantic validation for VXLAN context.
- **Integration role:** Defines accepted/denied syntax envelope for VXLAN-aware matching.
- **Risks:** Encapsulation assumptions (port 4789, inner protocol availability) are strict and may vary in future feature extensions.
- **Study notes:** Clear distinction between allowed read/match operations and forbidden set/write on tunnel fields.

### FILE: `sources/base-system/nftables/tests/py/inet/vxlan.t.json`
- **Purpose:** JSON AST expectations for valid VXLAN tunnel matches.
- **Important symbols/config:** Inner-field selectors carry `"tunnel": "vxlan"`; mixed protocols (`ip`, `udp`, `icmp`, `ether`, `vlan`) under tunnel context; concat inner address set representation.
- **Dependencies:** JSON support for tunnel-qualified payload expressions.
- **Integration role:** Verifies parser/IR can represent nested/encapsulated packet predicates correctly.
- **Risks:** If tunnel qualifier placement changes in schema, many tests fail despite equivalent semantics.
- **Study notes:** Best compact reference for how inner-packet matches are annotated in JSON.

### FILE: `sources/base-system/nftables/tests/py/inet/vxlan.t.payload`
- **Purpose:** Expected netdev payload instructions for VXLAN inner matching.
- **Important symbols/config:** Repeated `inner type 1 hdrsize 8 flags f [...]` blocks to access encapsulated headers; outer UDP 4789 gate (`0x12b5`); inner protocol checks before field reads; set lookup for inner concat pair.
- **Dependencies:** Backend support for tunnel decapsulation context transitions and nested payload loads.
- **Integration role:** Ground-truth for executable lowering of VXLAN tunnel expressions.
- **Risks:** Inner-header traversal is complex; offsets/ordering bugs can produce subtle false matches.
- **Study notes:** Use this file to understand exact instruction sequence required before touching inner fields.

