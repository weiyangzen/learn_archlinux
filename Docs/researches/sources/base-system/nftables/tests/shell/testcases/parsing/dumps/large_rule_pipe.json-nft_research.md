# Research: sources/base-system/nftables/tests/shell/testcases/parsing/dumps/large_rule_pipe.json-nft

Source group: `group-004243-106b44e58244`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/nftables/tests/shell/testcases/parsing/dumps/compat_xlate.nodump`
- **Purpose**: Empty marker file; likely used by the parsing test harness to indicate a special “no dump expected/checked” mode for a compatibility translation case.
- **Important symbols/config**: No content; signal comes from filename and extension (`.nodump`), not file body.
- **Dependencies**: Shell testcase driver logic that interprets `.nodump` artifacts.
- **Integration role**: Acts as control metadata in the dump fixture set rather than parser input/output data.
- **Risks / study notes**: Behavior is entirely convention-driven; if harness rules change, this file can silently lose effect.

## FILE: `sources/base-system/nftables/tests/shell/testcases/parsing/dumps/describe.json-nft`
- **Purpose**: Minimal expected JSON dump containing only `metainfo`.
- **Important symbols/config**: `json_schema_version: 1`, placeholder tokens `VERSION` and `RELEASE_NAME`.
- **Dependencies**: nft JSON emitter format (`nftables` top-level array + `metainfo` object).
- **Integration role**: Baseline/shape check that parsing + JSON dump pipeline works even without tables/chains/rules.
- **Risks / study notes**: Placeholder substitution/version handling must stay stable; schema bumps will break this fixture.

## FILE: `sources/base-system/nftables/tests/shell/testcases/parsing/dumps/describe.nft`
- **Purpose**: Empty textual dump counterpart for `describe` case.
- **Important symbols/config**: None in body.
- **Dependencies**: Harness behavior for empty `.nft` expected outputs.
- **Integration role**: Confirms no ruleset text is expected while JSON metainfo may still be validated.
- **Risks / study notes**: Empty-file semantics can be ambiguous (intentional empty vs missing generation).

## FILE: `sources/base-system/nftables/tests/shell/testcases/parsing/dumps/large_rule_pipe.json-nft`
- **Purpose**: Large canonical JSON dump fixture for a complex firewalld-style ruleset; stress-tests parser/serializer and pipe handling.
- **Important symbols/config**:
  - Families: `ip`, `ip6`, `inet`; table name `firewalld`.
  - Extensive chain graph (`nat_*`, `raw_*`, `mangle_*`, `filter_*`) with zone fan-out (`public`, `home`, `work`).
  - Hook/prio/policy coverage: `prerouting`, `postrouting`, `input`, `forward`; priorities like `-290`, `-140`, `10`, `110`.
  - Expression coverage: `jump`, `goto`, `match` on `meta`, `payload`, `ct`, `fib`, sets/ranges/prefixes, `accept/drop/reject`.
- **Dependencies**: nft JSON schema v1; consistent mapping from native nft syntax to JSON AST-like objects.
- **Integration role**: High-value regression fixture for round-trip fidelity and parser correctness across many constructs.
- **Risks / study notes**:
  - Very large fixture is brittle to formatting/schema ordering changes.
  - Heavy duplication across `ip`/`ip6`/`inet` can hide subtle divergence bugs.
  - Notable corner case: rule with `udp dport 137` + `ct helper "netbios-ns"` represented without explicit terminal verdict.

## FILE: `sources/base-system/nftables/tests/shell/testcases/parsing/dumps/large_rule_pipe.nft`
- **Purpose**: Text-form source/expected dump for the same large firewalld-style ruleset represented in JSON above.
- **Important symbols/config**:
  - Three tables: `table ip firewalld`, `table ip6 firewalld`, `table inet firewalld`.
  - Zone dispatch pattern via interface checks (`iifname/oifname "enp0s25"`) and `goto`.
  - Stateful filtering patterns (`ct state established,related`, invalid drop, icmpx reject).
  - Service allows (SSH 22, DHCPv6 546, mDNS 5353, KDE Connect range 1714-1764, SMB/NetBIOS ports).
- **Dependencies**: nft grammar/parser, especially chain type/hook/priority parsing and expression normalization.
- **Integration role**: Human-readable counterpart to JSON fixture; validates text parsing and dump generation for large piped input.
- **Risks / study notes**:
  - Parser must preserve semantics of `jump` vs `goto` (return behavior differs).
  - Complex chain fan-out is sensitive to ordering; minor reorder can change policy outcomes.
  - The `ct helper` line is a good candidate for focused semantic verification.

## FILE: `sources/base-system/nftables/tests/shell/testcases/parsing/dumps/log.json-nft`
- **Purpose**: Minimal JSON metainfo-only fixture for `log` testcase.
- **Important symbols/config**: Same schema skeleton as `describe.json-nft`.
- **Dependencies**: nft JSON dump metainfo emission.
- **Integration role**: Likely validates parse path for a `log` testcase where no persistent rules are expected in dump.
- **Risks / study notes**: If logging syntax should emit rule content, this minimal fixture could mask missing coverage.

## FILE: `sources/base-system/nftables/tests/shell/testcases/parsing/dumps/log.nft`
- **Purpose**: Empty textual dump fixture for `log` testcase.
- **Important symbols/config**: None.
- **Dependencies**: Test harness empty-output handling.
- **Integration role**: Paired with `log.json-nft` as “no textual rules expected” assertion.
- **Risks / study notes**: Low observability; failures may appear only as absence/presence checks.

## FILE: `sources/base-system/nftables/tests/shell/testcases/parsing/dumps/octal.json-nft`
- **Purpose**: Minimal JSON metainfo-only fixture for `octal` testcase.
- **Important symbols/config**: `json_schema_version: 1` plus version/release placeholders.
- **Dependencies**: JSON dump path and schema stability.
- **Integration role**: Sanity fixture for an octal-related parsing scenario where no rules are retained in expected dump.
- **Risks / study notes**: Does not directly assert octal literal rendering/normalization details.

## FILE: `sources/base-system/nftables/tests/shell/testcases/parsing/dumps/octal.nft`
- **Purpose**: Empty textual dump fixture for `octal` testcase.
- **Important symbols/config**: None.
- **Dependencies**: Empty expected-output conventions in parsing tests.
- **Integration role**: Works with `octal.json-nft` to represent expected no-op textual dump.
- **Risks / study notes**: Octal-specific behavior is not inspectable here; likely validated elsewhere in non-empty fixtures.

