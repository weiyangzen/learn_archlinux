# Research: sources/base-system/btrfs-progs/tests/fsck-tests/036-rescan-not-kicked-in/test.sh

## Purpose
Shell test entrypoint for fsck test case `036-rescan-not-kicked-in`. It verifies a known quota-rescan corner case does not trigger a false qgroup accounting difference error when running `btrfs check` on provided image fixtures.

## Important Symbols / Config
- Shebang: `#!/bin/bash`
- Harness import: `source "$TEST_TOP/common" || exit`
- Prerequisite gate: `check_prereq btrfs`
- Local function:
  - `check_image() { run_check "$TOP/btrfs" check "$1"; }`
- Execution driver: `check_all_images`

## Dependencies
- Test framework variables/functions from `common`:
  - `TEST_TOP`, `TOP`
  - `check_prereq`, `run_check`, `check_all_images`
- Local image fixture(s) in same directory (notably `no_rescan_kicked_in.img`).
- Built `btrfs` binary at `$TOP/btrfs`.

## Integration Role
- Participates in `btrfs-progs` fsck-tests suite as case `036`.
- Uses framework auto-discovery (`check_all_images`) so additional image fixtures in this directory would automatically be tested with the same `check_image` logic.
- Encodes historical issue context in comments (power-loss quota-tree init with missing rescan, related to fstests `btrfs/166`).

## Risks
- Implicit expectations: script does not check specific stderr text itself; correctness relies on harness interpretation of `run_check` outcomes.
- Tight coupling to environment variables and helper API from `common`; harness contract changes can break this test.
- Commented rationale references external scenario knowledge; without linked bug IDs, long-term maintainability can degrade.

## Study Notes
- This test is intentionally minimal because the heavy lifting is delegated to shared harness logic.
- The core behavior under test is *absence of false alert*, not broad filesystem consistency.
- When extending coverage, prefer adding new fixture images rather than complicating script logic.
