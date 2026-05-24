# Research: sources/base-system/nftables/tests/shell/testcases/owner/0001-flowtable-uaf

Source group: `group-004238-eb04d95a0ca2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/nftables/tests/shell/testcases/owner/0001-flowtable-uaf`

### Purpose
Regression test for an owner-flag + flowtable scenario that previously caused a use-after-free (UAF). It applies the same table definition twice to trigger the historical bug path.

### Important symbols / configuration
- `# NFT_TEST_REQUIRES(NFT_TEST_HAVE_table_flag_owner)`: test should run only when `owner` table flag support exists.
- `$NFT -f - <<EOF ... EOF`: feeds inline nftables config to the nft binary from the harness environment.
- Table config under test:
  - `table t { flags owner ... }`
  - `flowtable f { hook ingress priority 0; devices = { lo } }`

### Dependencies
- Bash, nft command via `$NFT`.
- Kernel/nftables support for `flowtable` ingress hook on `lo`.
- Test harness that interprets `NFT_TEST_REQUIRES` comments.

### Integration role
Acts as a crash/regression guard in owner-flag shell tests: repeated declaration should be safely handled (no UAF/crash).

### Risks / fragility
- Very minimal assertions: success is effectively “no failure/crash,” so subtle semantic regressions may pass.
- Depends on feature availability and behavior across nft/kernel versions.

### Study notes
- The second identical `nft -f` block is the core trigger.
- `set -e` makes any non-zero command fail test immediately.


## FILE: `sources/base-system/nftables/tests/shell/testcases/owner/0002-persist`

### Purpose
Validates interaction between `owner` and `persist` table flags:
1. Table persists when owner disconnects.
2. Ownership can be retaken.
3. Owned table survives global flush by non-owner.
4. Non-owner cannot steal owned table.
5. Owner process can delete it.

### Important symbols / configuration
- Requirements:
  - `NFT_TEST_HAVE_table_flag_owner`
  - `NFT_TEST_HAVE_table_flag_persist`
- `die()` helper: standardized failure exit.
- Table under test: `table ip t { flags owner, persist }`.
- Assertion style:
  - `grep` checks in `nft list ruleset`.
  - Exact ruleset comparisons with `diff -u` and process substitution.
- Ownership simulation:
  - `coproc $NFT -i` starts interactive nft process.
  - Sends commands through `${COPROC[1]}`.
  - Reads `/proc/${COPROC_PID}/comm` to match expected `# progname ...` annotation.
- Control actions:
  - `$NFT flush ruleset` should not remove owned table.
  - Direct add by another process should fail (`stole owned table` guard).
  - Deletion via owning coprocess should succeed.

### Dependencies
- Bash features: `coproc`, process substitution `<(...)`, arrays (`COPROC[...]`).
- External tools: `grep`, `diff`, `/proc` filesystem.
- nftables behavior/output formatting for flags and owner progname comments.

### Integration role
Comprehensive behavioral test for ownership lifecycle and persistence semantics in nftables shell test suite.

### Risks / fragility
- Output-format sensitive (`diff` against exact whitespace/flag formatting and `# progname` line).
- `sleep 1` introduces timing dependence; slow systems may still race.
- Relies on `/proc/.../comm` availability/format.
- Uses both spaced (`owner, persist`) and compact (`owner,persist`) flag forms in expected text, so parser/output changes may break test.

### Study notes
- Test intentionally covers both “orphaned persisted table” and “active owned table” states.
- Final cleanup closes coprocess FD and waits on PID to avoid leaking process state.

