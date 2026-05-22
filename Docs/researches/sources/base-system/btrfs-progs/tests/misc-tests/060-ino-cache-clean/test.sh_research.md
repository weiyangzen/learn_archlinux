# Research: sources/base-system/btrfs-progs/tests/misc-tests/060-ino-cache-clean/test.sh

## Purpose
This shell test validates that `btrfs rescue clear-ino-cache` removes inode-cache-related items from a prepared filesystem image and leaves checksum-tree state empty afterward.

## Important Symbols and Config
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.
- `check_prereq btrfs`: skips/fails early if `btrfs` tool prerequisites are not present.
- `setup_root_helper`: prepares privileged execution wrapper required for filesystem operations.
- `image=$(extract_image "./ino-cache-enabled.raw.xz")`: expands the fixture image into a temporary raw file.
- `run_check "$TOP/btrfs" rescue clear-ino-cache "$image"`: operation under test.
- `run_check "$TOP/btrfs" check "$image"`: structural consistency check after cleanup.
- `run_check_stdout ... dump-tree -t <tree>`: introspection path for postconditions.
- `_fail "..."`: hard failure with message when assertions fail.

## Core Validation Flow
1. Clear inode cache and run filesystem check.
2. Assert no `FREE_INO` items in:
   - `-t fs` (toplevel subtree context)
   - `-t 256` (subvolume)
   - `-t 257` (snapshot)
3. Assert no `FREE_SPACE` bitmap entries in the same tree scopes.
4. Assert csum tree item count is `0` by parsing `dump-tree -t csum` output.
5. Remove extracted image (`rm -f -- "$image"`).

## Dependencies
- Local fixture: `ino-cache-enabled.raw.xz`.
- Btrfs test harness functions from `$TEST_TOP/common` (`extract_image`, `run_check`, `run_check_stdout`, `_fail`, prereq helpers).
- Runtime tools: `btrfs`, `grep`, `sed`, shell arithmetic/tests.

## Integration Role
- Located under `tests/misc-tests/060-ino-cache-clean`, this is a targeted regression/invariant check for cleanup behavior.
- Exercises both command behavior (`rescue clear-ino-cache`) and resulting on-disk metadata invariants via internal tree dumps.
- Complements broader btrfs-progs test suite by asserting metadata absence, not just command success.

## Risks
- Output-fragility risk: grep/sed parsing depends on `dump-tree` textual format stability.
- Potential typo risk in comment (`clearning`) is harmless but signals light editorial drift.
- Tree ID assumptions (`256`, `257`) are fixture-specific; fixture regeneration without script updates can cause false failures.
- Strict zero-item csum expectation may need adjustment if future implementations retain unrelated checksum items.

## Study Notes
- This test is assertion-heavy and intentionally black-boxes internals through CLI inspection.
- Failures should be triaged by checking whether behavior regressed or output/fixture expectations changed.
- The csum-tree emptiness assertion is a strong invariant and likely the most brittle check across format evolution.
