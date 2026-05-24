# Research: sources/base-system/nftables/tests/shell/testcases/nft-i/0001define_0

Source group: `group-004232-e2c107a977dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-i/0001define_0`

**Purpose**
- Verifies `nft -i` interactive mode correctly handles `define`, `redefine`, and `undefine` across commands in heredoc sessions.

**Important symbols / configuration**
- Uses `$NFT -i` (interactive mode) twice.
- First session:
  - Creates `inet` table `t` and chain `c`.
  - `define ports = { 22, 443 }`.
  - Uses `\$ports` in both TCP and UDP `dport` match rules.
- Second session:
  - `define port = 22`, `flush chain`, `redefine port = 443`, `delete chain`, `undefine port`, `delete table`.

**Dependencies**
- Bash with `set -e`.
- Test harness-provided `$NFT` binary/env.
- Working nftables kernel/userspace support for table/chain/rule lifecycle.

**Integration role**
- Part of shell regression tests for interactive parser/state behavior, specifically macro definition lifecycle and cleanup operations.

**Risks**
- No explicit assertions beyond exit success; semantic regressions could pass if commands remain syntactically accepted.
- Relies on prior command ordering and global nft state being clean enough for object names (`t`, `c`).

**Study notes**
- Escaped `\$ports` is essential so Bash does not expand it before nft receives it.
- Good example of testing both creation-time use and teardown-time macro ops in separate interactive sessions.

---

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-i/index_0`

**Purpose**
- Exercises rule insertion by index in interactive mode, including index `0` operations.

**Important symbols / configuration**
- Multi-line `RULESET` string sent via here-string: `$NFT -i <<< "$RULESET"`.
- Commands:
  - Add table `inet foo`.
  - Add chain `bar` with filter hook: `{ type filter hook input priority filter; }`.
  - Add accept rule.
  - `insert rule ... index 0 accept`.
  - `add rule ... index 0 accept`.

**Dependencies**
- Bash, `set -e`, `$NFT`.
- nftables support for rule index operations and chain with base-chain attributes.

**Integration role**
- Regression coverage for interactive command parsing/execution of indexed insert/add semantics.

**Risks**
- Success-only test (exit code) does not verify final rule order/content.
- Reuse of static object names (`foo`, `bar`) can conflict if environment is not isolated.

**Study notes**
- Includes both `insert` and `add` with `index 0`, likely targeting edge behavior at list head.

---

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-i/set_0`

**Purpose**
- Validates interactive creation of a set and adding elements, including interval-flagged IPv4 entries.

**Important symbols / configuration**
- `RULESET` includes:
  - `add table inet foo`
  - `add set inet foo bar { type ipv4_addr; flags interval; }`
  - `add element ... { 10.1.1.1/32 }`
  - `add element ... { 10.1.1.2/32 }`
- Executed via `$NFT -i <<< "$RULESET"`.

**Dependencies**
- Bash, `set -e`, `$NFT`.
- nftables set feature support (`type ipv4_addr`, `flags interval`).

**Integration role**
- Covers interactive-mode handling of set definitions and element insertion syntax in one streamed ruleset.

**Risks**
- No teardown in this script; may leave state if harness does not isolate/cleanup.
- No explicit validation of set contents/normalization, only command success.

**Study notes**
- Demonstrates compact “single stream” command style with semicolon-separated statements in the set-creation line.

