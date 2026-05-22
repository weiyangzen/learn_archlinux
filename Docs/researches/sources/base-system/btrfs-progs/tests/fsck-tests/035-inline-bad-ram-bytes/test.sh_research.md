# Research: sources/base-system/btrfs-progs/tests/fsck-tests/035-inline-bad-ram-bytes/test.sh

## Purpose
Entry script for btrfs-progs fsck test case `035-inline-bad-ram-bytes`. It documents the historical kernel regression and delegates actual validation to the shared image-driven test helper.

## Important Symbols / Config
- Shebang: `#!/bin/bash`
- `source "$TEST_TOP/common" || exit`
  - Imports shared test framework functions/env.
- `check_prereq btrfs`
  - Enforces btrfs tooling prerequisite before running.
- `check_all_images`
  - Executes standard fsck/check workflow for image fixtures in this case directory.
- Comments specify historical context:
  - Around 2014 regression created inline extent with ram_bytes offset by one.
  - Expected to be caught by tree-check code.
  - Test verifies detect-and-repair behavior in `btrfs check`.

## Dependencies
- Hard dependency on btrfs-progs test harness (`$TEST_TOP/common`).
- Depends on local fixture image(s), specifically `offset_by_one.img` in this directory.
- Requires executable bash environment.

## Integration Role
This script is the harness hook for the test runner. It does not implement case-specific commands itself; instead, it registers prerequisites and hands control to shared logic, ensuring this regression test stays consistent with other fsck image tests.

## Risks
- Reliance on `check_all_images` hides exact assertions here; behavior changes in common harness can alter test semantics.
- Historical comments mention repair expectations, but script itself does not pin explicit output strings or error codes.
- If additional images are added to the folder, they will be included automatically, potentially broadening scope unintentionally.

## Study Notes
- Minimal wrapper style is intentional in btrfs fsck-tests: test intent is mostly encoded in fixture image and naming.
- For deep debugging, inspect shared `tests/common` and fsck helper functions to trace exact pass/fail criteria.
