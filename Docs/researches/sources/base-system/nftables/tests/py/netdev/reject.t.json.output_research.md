# Research: sources/base-system/nftables/tests/py/netdev/reject.t.json.output

Source group: `group-004201-bc005aeaf685`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/py/netdev/dup.t`
- Purpose: Declarative parser/semantic test cases for `dup` in `netdev` chains (`ingress`/`egress`) on loopback.
- Important symbols/configuration: Chain headers (`type filter hook ... device lo`), table declaration `*netdev;test-netdev;ingress,egress`, rules `dup to "lo"` and mark-based map form.
- Dependencies: nftables netdev family support, loopback device `lo`, test runner that interprets `;ok`.
- Integration role: Source-of-truth text syntax that should round-trip into JSON/payload representations in sibling files.
- Risks: Only positive (`ok`) cases; no invalid-device or missing-map negative coverage.
- Study notes: Shows two `dup` forms: constant device and dynamic device via `meta mark map`.

### `sources/base-system/nftables/tests/py/netdev/dup.t.json`
- Purpose: Expected JSON AST for `dup` rules from `dup.t`.
- Important symbols/configuration: `{"dup":{"addr":"lo"}}`; mapped variant uses `meta key mark` and `data.set` pairs `[1,"lo"]`, `[2,"lo"]`.
- Dependencies: nft JSON schema for expressions/statements, numeric normalization behavior.
- Integration role: Validates parser-to-JSON translation.
- Risks: Uses integer keys (not hex strings), which can hide formatting differences from CLI input.
- Study notes: Confirms `dup` target device is represented under `addr`, not `dev`.

### `sources/base-system/nftables/tests/py/netdev/dup.t.payload`
- Purpose: Expected low-level nf_tables VM payload for `dup` tests.
- Important symbols/configuration: `immediate reg 1 0x00000001` then `dup sreg_dev 1`; map path uses `meta load mark`, `lookup ... dreg 1`, then `dup`.
- Dependencies: Kernel bytecode op mapping for `dup`, register conventions, anonymous map materialization (`__map%d`).
- Integration role: Asserts backend codegen from high-level rule to netlink payload.
- Risks: `%d` map naming is placeholder-based; brittle if serializer naming format changes.
- Study notes: Device `lo` resolves to ifindex `1` in expected payload.

### `sources/base-system/nftables/tests/py/netdev/fwd.t`
- Purpose: Syntax/semantics tests for `fwd` statements in netdev ingress/egress chains.
- Important symbols/configuration: Basic device forwarding, mark-map device selection, and L3 forwarding form `fwd ip to 192.168.2.200 device "lo"`.
- Dependencies: `netdev` family support for `fwd`, loopback availability, parser for family-qualified address forwarding.
- Integration role: Coverage for `fwd` grammar variants before JSON/payload checks.
- Risks: No explicit fail cases; does not test IPv6 address forwarding variant.
- Study notes: Demonstrates both pure L2-ish device forward and family+address-aware forward form.

### `sources/base-system/nftables/tests/py/netdev/fwd.t.json`
- Purpose: Expected JSON AST for `fwd` rules.
- Important symbols/configuration: Constant form uses `{"fwd":{"dev":"lo"}}`; map form under `dev.map`; address form adds `addr`, `dev`, `family:"ip"`.
- Dependencies: JSON schema for `fwd`, parser normalization of hex literals.
- Integration role: Validates text-to-JSON conversion for all three `fwd` forms.
- Risks: Mixed numeric style in input (`"0x..."`) may differ from canonical output.
- Study notes: Device key is `dev` here (unlike `dup` JSON using `addr`).

### `sources/base-system/nftables/tests/py/netdev/fwd.t.json.output`
- Purpose: Canonicalized JSON output expectation for the map-based `fwd` case.
- Important symbols/configuration: Hex string keys become integers (`1`, `2`) after normalization.
- Dependencies: JSON pretty-printer/canonicalizer in nft test pipeline.
- Integration role: Confirms stable output normalization independent of input literal formatting.
- Risks: Only one case covered; canonicalization behavior for other fields is untested here.
- Study notes: Useful for distinguishing parser acceptance vs canonical printer behavior.

### `sources/base-system/nftables/tests/py/netdev/fwd.t.payload`
- Purpose: Expected nf_tables VM payload for `fwd` codegen.
- Important symbols/configuration: `fwd sreg_dev 1`; mapped device via `meta load mark` + `lookup`; IP forward includes `sreg_addr 2 nfproto 2` with immediate `0xc0a802c8`.
- Dependencies: Register assignment and nfproto constants in kernel/userspace ABI.
- Integration role: Backend verification that each `fwd` variant emits correct opcode sequence.
- Risks: Assumes fixed register usage; backend allocator changes could require expectation updates.
- Study notes: Encoded IPv4 address is big-endian hex for `192.168.2.200`.

### `sources/base-system/nftables/tests/py/netdev/reject.t`
- Purpose: Broad behavior matrix for `reject` in netdev ingress, including ICMP/ICMPv6/ICMPX/TCP reset/default and valid/invalid combinations.
- Important symbols/configuration: Many `;ok` rules plus explicit `;fail` negatives; protocol guards via `meta protocol` and `meta l4proto`.
- Dependencies: Parser/type checker for reject families, protocol-context validation, default reject expansion rules.
- Integration role: Primary semantic conformance suite for reject handling in netdev.
- Risks: Dense multi-case file can mask intent per case; failures may be harder to localize without per-case isolation.
- Study notes: Includes rewrites/expansions (e.g., bare `reject`) and illegal cross-family reject examples.

### `sources/base-system/nftables/tests/py/netdev/reject.t.json`
- Purpose: Expected JSON AST for all accepted `reject.t` rules.
- Important symbols/configuration: `reject` objects with `type`/`expr`; bare `reject: null`; explicit `match` nodes on `meta protocol`, `meta mark`, `meta l4proto`.
- Dependencies: JSON schema for match/reject nodes and literal typing.
- Integration role: Verifies high-level parse structure for accepted cases only.
- Risks: Invalid (`fail`) cases are absent by design, so parser rejection behavior is tested only in `.t` harness metadata.
- Study notes: Bare reject is represented as `null` pre-canonicalization.

### `sources/base-system/nftables/tests/py/netdev/reject.t.json.output`
- Purpose: Canonical output JSON for cases where parser/runtime inserts or simplifies constraints/defaults.
- Important symbols/configuration: TCP reset case gains `meta l4proto == 6`; bare `reject` becomes explicit `icmpx port-unreachable`; protocol-matched rejects collapse to concrete family reject.
- Dependencies: Rule normalization logic in nft output path.
- Integration role: Ensures emitted normalized rule view matches expected semantics.
- Risks: Canonicalization may surprise readers expecting source-preserving output.
- Study notes: Critical file for understanding implicit behavior, not just direct parse.

### `sources/base-system/nftables/tests/py/netdev/reject.t.payload`
- Purpose: Expected VM payload mapping each reject variant to protocol checks and reject type/code pairs.
- Important symbols/configuration: EtherType checks (`0x0800`, `0x86dd`), TCP proto check (`0x06`), reject op variants (`type 0/1/2`) with specific codes.
- Dependencies: nf_tables reject opcode encoding and protocol metadata loaders.
- Integration role: Backend correctness oracle for reject translation and inserted guards.
- Risks: Type/code tables are easy to regress; subtle mismatch can break wire behavior despite parse success.
- Study notes: Useful cheat-sheet linking textual reject forms to concrete opcode/code pairs.

### `sources/base-system/nftables/tests/py/netdev/tunnel.t`
- Purpose: Netdev tunnel expression tests for path presence and tunnel ID matching.
- Important symbols/configuration: Single ingress chain `tunnelchain`; cases `tunnel path exists/missing` and `tunnel id 10`.
- Dependencies: `tunnel` meta expression support in nftables netdev family.
- Integration role: Frontend semantic coverage for tunnel keys in rule language.
- Risks: Minimal scope; no negative/unsupported-key tests.
- Study notes: Demonstrates boolean and integer tunnel-key comparisons.

### `sources/base-system/nftables/tests/py/netdev/tunnel.t.json`
- Purpose: Expected JSON AST for tunnel match expressions.
- Important symbols/configuration: `{"tunnel":{"key":"path"}} == true/false` and `{"tunnel":{"key":"id"}} == 10`.
- Dependencies: JSON schema for tunnel expression nodes and typed right-hand literals.
- Integration role: Verifies parser output for tunnel-key matches.
- Risks: No canonical-output companion file, so normalization behavior is not explicitly checked here.
- Study notes: Confirms `path` is modeled as boolean, `id` as numeric.

### `sources/base-system/nftables/tests/py/netdev/tunnel.t.payload`
- Purpose: Expected backend payload for tunnel expression codegen.
- Important symbols/configuration: `tunnel load path/id => reg 1` then `cmp eq` against `0x01/0x00/0x0000000a`.
- Dependencies: Kernel support for `tunnel load` operation and register compare ops.
- Integration role: Ensures tunnel expression frontend compiles to correct VM instructions.
- Risks: Assumes stable numeric encoding for booleans and ID width.
- Study notes: Clear 1:1 mapping from high-level tunnel keys to load-and-compare bytecode pattern.

