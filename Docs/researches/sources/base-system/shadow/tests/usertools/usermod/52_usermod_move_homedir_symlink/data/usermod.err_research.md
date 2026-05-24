# Research: sources/base-system/shadow/tests/usertools/usermod/52_usermod_move_homedir_symlink/data/usermod.err

Source group: `group-008223-05b949deaa4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/52_usermod_move_homedir_symlink/data/home_ls-a`
- **Purpose**: Captures expected `ls -a`-style state for `/home/foo` after the test action in the `usermod` symlink/move-homedir scenario.
- **Important symbols/config**: Ownership/mode tuples (`foo:foo`, `root:root`, `-rw-r--r--`, `drwxr-xr-x`) and quoted paths (notably `toto`, `.`, `..`).
- **Dependencies**: Depends on filesystem metadata produced by the test harness and deterministic listing formatting.
- **Integration role**: Serves as a golden output fixture for assertion/comparison in test `52_usermod_move_homedir_symlink`.
- **Risks**: Formatting-sensitive; differences in locale, `ls` implementation, or quoting style could cause false negatives.
- **Study notes**: Presence of `toto` owned by `foo` implies user-owned content existed in original home and is relevant to move behavior validation.

### `sources/base-system/shadow/tests/usertools/usermod/52_usermod_move_homedir_symlink/data/home_ls-a2`
- **Purpose**: Expected `ls -a` snapshot for `/home/foo2`, likely target/new location state after attempted move.
- **Important symbols/config**: Only `.` and `..` entries, both `root:root`; no user file entries.
- **Dependencies**: Filesystem state and ownership behavior from `usermod` + test setup/teardown.
- **Integration role**: Companion fixture to `home_ls-a`, used to prove what did or did not get moved.
- **Risks**: Ambiguity without harness script context; empty-directory expectations can mask partial move issues if assertions are too coarse.
- **Study notes**: Root-owned empty structure suggests move did not populate destination as user content, consistent with failure path.

### `sources/base-system/shadow/tests/usertools/usermod/52_usermod_move_homedir_symlink/data/passwd`
- **Purpose**: Test-local passwd database used as input/expected state for account metadata during `usermod` run.
- **Important symbols/config**: Entry `foo:x:1000:1000::/home/foo3:/bin/false` is the key test actor; standard system accounts provide realistic baseline.
- **Dependencies**: Parsed by shadow tools/libc account-resolution routines in the test environment.
- **Integration role**: Encodes expected final home directory (`/home/foo3`) despite move error, validating separation between account record update and filesystem move.
- **Risks**: If test assumes exact full-file equality, distro-specific default accounts could destabilize portability.
- **Study notes**: Critical inference is mismatch between passwd home (`/home/foo3`) and move error on `/home/foo`, indicating a scenario where metadata change may proceed while directory migration fails.

### `sources/base-system/shadow/tests/usertools/usermod/52_usermod_move_homedir_symlink/data/usermod.err`
- **Purpose**: Canonical stderr expectation for the failure condition under test.
- **Important symbols/config**: Exact diagnostic string: `usermod: directory /home/foo could not be moved`.
- **Dependencies**: `usermod` error-path wording and test harness stderr capture/comparison.
- **Integration role**: Confirms that the tested symlink/home-move path triggers a move failure and emits the correct user-facing error.
- **Risks**: Brittle against message text changes, localization, or punctuation changes across versions.
- **Study notes**: Strong signal that this test intentionally exercises non-fatal/partial-failure semantics around homedir relocation.

