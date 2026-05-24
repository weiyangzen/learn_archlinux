# Research: sources/base-system/nftables/tests/py/arp/arp.t.payload.netdev

Source group: `group-004193-8a20e907fb07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/nftables/tests/py/arp/arp.t`
- **Purpose**: Defines ARP expression parser/semantic tests across `arp` family and `netdev` family chains.
- **Important symbols/config**:
  - Chain/table setup:
    - `:input;type filter hook input priority 0`
    - `:ingress;type filter hook ingress device lo priority 0`
    - `:egress;type filter hook egress device lo priority 0`
    - `*arp;test-arp;input`
    - `*netdev;test-netdev;ingress,egress`
  - Exercises fields: `htype`, `ptype`, `hlen`, `plen`, `operation`, `saddr/daddr ip`, `saddr/daddr ether`.
  - Exercises operators/forms: `==`, `!=`, ranges (`33-45`), sets (`{...}`), combined predicates, and raw payload access/mangle (`@nh,... set ...`).
- **Dependencies**: Relies on nft test runner grammar and ARP keyword/value mappings (`request/reply/...`, `ptype ip` canonicalization).
- **Integration role**: Canonical source test vectors that corresponding `.json`, `.json.output`, `.payload`, `.payload.netdev` validate against.
- **Risks**:
  - Mixed symbolic/numeric forms may mask canonicalization regressions unless outputs are compared strictly.
  - Combined rule reordering expectations (see reversed predicate case) can fail if normalization changes.
  - Raw `@nh` offsets are brittle to parser/backend changes.
- **Study notes**:
  - This file is the “input language” layer; compare each case with IR (`.json*`) and VM payload codegen (`.payload*`) to trace full pipeline.

## FILE: `sources/base-system/nftables/tests/py/arp/arp.t.json`
- **Purpose**: Expected JSON IR for each rule in `arp.t`.
- **Important symbols/config**:
  - Match shape: `{"match": {"left": {"payload": {...}}, "op": "...", "right": ...}}`.
  - Set/range encodings: `"set": [...]`, `"range": [a,b]`.
  - Mixed typed fields: `"field": "saddr ip"`, `"field": "daddr ether"`.
  - Includes `meta iifname` match and `mangle` operation for raw payload write.
- **Dependencies**: Depends on nft JSON schema conventions used by tests; tightly coupled to parser normalization behavior.
- **Integration role**: Intermediate representation oracle before final canonical output adjustments in `.json.output`.
- **Risks**:
  - Some entries are non-canonical vs final output (`0x0800` vs `ip`, order differences), so direct consumer expectations must distinguish pre/post-normalized stages.
- **Study notes**:
  - Best used to understand parser AST/IR shape before optimizer/canonicalizer rewrites.

## FILE: `sources/base-system/nftables/tests/py/arp/arp.t.json.output`
- **Purpose**: Canonicalized JSON output expectations for selected rules where normalization changes occur.
- **Important symbols/config**:
  - `ptype 0x0800` normalized to `"ip"`.
  - `operation` set reordered to canonical enum order.
  - Combined predicate ordering normalized (`saddr ip` before `daddr ether` in one case).
  - Raw-offset rule converted into typed ARP fields (`daddr ip`, `daddr ether set ...`) in output.
- **Dependencies**: Depends on nft output canonicalization passes and stable ordering rules.
- **Integration role**: Regression guard for pretty-printer/canonical output stability, distinct from raw parser IR.
- **Risks**:
  - Ordering-sensitive comparisons may fail on benign internal ordering changes.
  - Canonicalization logic drift can desync `.json` and `.json.output`.
- **Study notes**:
  - Use this file to identify **intentional normalization behavior**, not raw parse behavior.

## FILE: `sources/base-system/nftables/tests/py/arp/arp.t.payload`
- **Purpose**: Expected low-level rule bytecode/pseudo-VM instructions for `arp` family chain rules.
- **Important symbols/config**:
  - Core ops: `payload load`, `cmp eq/neq`, `range eq/neq`, `lookup set`, `immediate`, `payload write`.
  - ARP field offsets from network header:
    - `+0 htype (2b)`, `+2 ptype (2b)`, `+4 hlen (1b)`, `+5 plen (1b)`, `+6 operation (2b)`.
    - `+8 saddr ether (6b)`, `+14 saddr ip (4b)`, `+18 daddr ether (6b)`, `+24 daddr ip (4b)`.
  - Set materialization via `__set%d`.
  - Combined field optimization: `payload load 10b @ ... +14` for `saddr ip + daddr ether`.
- **Dependencies**: Coupled to nft codegen backend and register/set instruction format.
- **Integration role**: Verifies parser+optimizer+codegen end-to-end for `arp` family path.
- **Risks**:
  - Offset/width assumptions are protocol-layout sensitive.
  - Instruction fusion (single 10-byte load) may be backend-version sensitive.
- **Study notes**:
  - Strong reference for mapping high-level ARP syntax to concrete payload offsets and opcodes.

## FILE: `sources/base-system/nftables/tests/py/arp/arp.t.payload.netdev`
- **Purpose**: Codegen expectations for identical ARP matches in `netdev` ingress context.
- **Important symbols/config**:
  - Adds protocol guard before ARP field loads:
    - `meta load protocol => reg 1`
    - `cmp eq reg 1 0x0806` (EtherType ARP)
  - Otherwise mirrors `arp.t.payload` field offsets and operations.
- **Dependencies**: Depends on `netdev` family semantics requiring L2 protocol discrimination.
- **Integration role**: Ensures family-specific compilation differences are preserved (`arp` vs `netdev`).
- **Risks**:
  - Missing or reordered protocol guard would broaden match scope incorrectly on netdev hooks.
- **Study notes**:
  - Key comparison artifact for understanding why same ARP expression compiles differently by family/hook.

## FILE: `sources/base-system/nftables/tests/py/arp/chains.t`
- **Purpose**: Minimal chain-availability fixture for `arp` family (`input`, `output` only).
- **Important symbols/config**:
  - `:input;type filter hook input priority 0`
  - `:output;type filter hook output priority 0`
  - `*arp;test-arp;input,output`
- **Dependencies**: Test harness chain validation logic.
- **Integration role**: Guards accepted chain/hook combinations for ARP tests.
- **Risks**:
  - If family hook support changes, this fixture must be updated or it becomes a false-negative.
- **Study notes**:
  - Serves as capability declaration test, not field/codegen semantics.

## FILE: `sources/base-system/nftables/tests/py/arp/chains.t.payload`
- **Purpose**: Placeholder payload expectation file for `chains.t`.
- **Important symbols/config**: Empty content.
- **Dependencies**: Likely only test harness file-presence/lookup conventions.
- **Integration role**: Indicates no payload-codegen assertions are defined for this chain fixture.
- **Risks**:
  - Empty oracle can hide missing validation if future logic expects concrete payload output.
- **Study notes**:
  - Treat as structural companion file, not behavioral test data.

