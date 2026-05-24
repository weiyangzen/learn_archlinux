# Research: sources/base-system/nftables/tests/shell/testcases/trace/0001simple

Source group: `group-004248-2be1b5f4dfa7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/nftables/tests/shell/testcases/trace/0001simple`

**Purpose**
- End-to-end shell test validating `nft monitor trace` output for a basic ICMP flow across network namespaces.
- Confirms trace events across `prerouting`, `input`, and `output` hooks, including conntrack metadata and rule traversal (`jump`/`return` behavior).

**Important symbols / configuration**
- `ns1`, `ns2`: temporary network namespaces (`mktemp -u`) used as isolated peers.
- `tracelog`: temp file capturing `nft monitor trace` output.
- `tracepid`: PID guard for monitor process lifecycle.
- `cleanup()`: removes namespaces, stops trace monitor, deletes temp file; bound with `trap ... EXIT`.
- `$NFT`: external executable variable (provided by harness) used for rule load and trace monitor.
- NFT ruleset:
  - `table inet t`
  - `chain pre` (`hook prerouting`): marks ICMP echo req/reply with `meta mark 0x42`; enables `meta nftrace set 1` for `ct state new,established`.
  - `chain foo`: contains TCP rules and `ct status != dying return`; used to exercise jump/return in trace.
  - `chain input` (`hook input`): jumps to `foo` when mark is `0x42`.
  - `chain output` (`hook output`): sets `nftrace` on echo-reply.
- `EXPECT`: multiline expected normalized trace transcript.
- `tracefilter()`: normalizes non-deterministic IDs (`trace/ip/icmp/ct id ...`) to `0` before comparison.

**Dependencies**
- Linux networking tools: `ip` with netns support.
- `nft` userspace with `monitor trace` support.
- Standard utilities: `mktemp`, `awk`, `sed`, `diff`, `ping`, `bash`.
- Kernel features implied: network namespaces, veth, nftables, conntrack, tracing.

**Integration role**
- Part of nftables shell test suite (`tests/shell/testcases/trace`), likely run by a broader harness that sets `$NFT` and aggregates pass/fail.
- Serves as a regression guard for trace formatting and hook/chain traversal semantics under simple ICMP traffic.

**Risks / fragility**
- Timing-sensitive monitor startup (`sleep 0.5` before/after ping) may be flaky on slow/busy systems.
- Strict full-text trace diff can break on benign formatting/output changes.
- Assumes specific conntrack state progression (`new` then `established`) and packet field defaults.
- `mktemp -u` pattern is race-prone in general (name chosen before creation), though used here for namespace names.

**Study notes**
- Good reference for expected `nft trace` event ordering: conntrack line, packet line, rule verdict, chain policy.
- Demonstrates practical normalization strategy for nondeterministic trace IDs prior to assertion.
- Shows how `meta mark` and `nftrace` interact to limit traced traffic to selected packets/paths.

