# Research: sources/base-system/nftables/tests/py/tools/test-sanitizer.sh

Source group: `group-004202-bed2e5223629`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/py/tools/regen_payloads.sh`

**Purpose**  
Regenerates `*.payload*` records from test outputs while preserving prior command order to minimize diffs.

**Important symbols / behavior**
- `find_payload(payloadfile, cmd)`: scans a payload file and prints one command record block (`# ...` header + body). In this script version it is defined but not invoked.
- `./nft-test.py -f`: regenerates `.got` payload outputs, continuing even if some payloads are missing.
- Backup/restore cycle:
  - Copy each payload to `.bak`, clear original payload files, run tests, then restore backups.
- Reordering logic:
  - Reads old payload command headers (`# ...`) and reorders new `.got` blocks to match that order.
  - Writes temporary `${g}got`, then replaces `${g}`.
- Final replace:
  - Moves every `*.payload*.got` over its base payload file.

**Dependencies**
- Bash (`readarray`, arrays, pattern matching).
- Core tools: `rm`, `cp`, `mv`, `grep`, `head`.
- Test harness dependency: `nft-test.py`.

**Integration role**  
Acts as maintenance tooling for nftables Python tests: update payload fixtures deterministically so review noise is reduced.

**Risks / caveats**
- Assumes GNU-like `head -n -1`; weaker portability to non-GNU userlands.
- Unquoted/word-splitting patterns and glob-heavy loops assume simple filenames.
- Broad cleanup (`rm -f */*.got */*.gotgot`) can delete unexpected matching artifacts.
- `find_payload` being unused may indicate dead code or incomplete refactor.

**Study notes**
- Verify payload record format assumptions (`#`-delimited blocks) against current `nft-test.py` output.
- Check whether command extraction (`readarray ... <<< $(grep ...)`) should be hardened for edge cases (spaces/special chars).


### `sources/base-system/nftables/tests/py/tools/test-sanitizer.sh`

**Purpose**  
Performs sanity checks on nftables test definitions (`*.t`) and related fixture files (`*.payload*`, `*.json`).

**Important symbols / behavior**
- `report(file, msg)`: grouped reporter that prints one “In <file>:” header then findings.
- Test line extraction:
  - Uses `grep -v` to drop comments/metadata/blank lines.
  - Parses remaining lines as `cmd;rc;out` via `readarray -d ';'`.
- Checks on `.t` lines:
  - Reply equals command (`cmd == out`).
  - Non-`ok` exit with output present.
  - Duplicate commands within a `.t`.
- Checks on payload/json fixtures:
  - Detect duplicate `# ...` command headers.
  - Detect stale records whose header command no longer exists in `.t`.

**Dependencies**
- Bash (`readarray`, arrays).
- Core tools: `grep`, `sort`, `uniq`, `echo`, `while`.

**Integration role**  
Quality gate/helper for keeping test specs and derived fixture files synchronized and non-redundant.

**Risks / caveats**
- Semicolon-based splitting is fragile if commands/output can contain `;`.
- Uses variable `t` both as test filename and later as type label (`json`/`payload`), which is confusing and easy to break in edits.
- Reports findings but does not implement strict failure signaling policy (no explicit nonzero exit on findings).
- Similar shell robustness concerns with command substitutions and quoting.

**Study notes**
- Confirm `.t` grammar guarantees exactly `cmd;rc;out` with safe delimiter usage.
- Decide whether CI should treat findings as failures (and add explicit exit status if needed).
- Consider renaming internal vars and tightening quoting for maintainability.

