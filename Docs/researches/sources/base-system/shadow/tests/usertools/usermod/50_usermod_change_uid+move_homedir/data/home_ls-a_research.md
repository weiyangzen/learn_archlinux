# Research: sources/base-system/shadow/tests/usertools/usermod/50_usermod_change_uid+move_homedir/data/home_ls-a

Source group: `group-008215-421f1bc08cea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/50_usermod_change_uid+move_homedir/data/home_ls-a`

### Purpose
Expected `ls -a`-style fixture for validating post-`usermod` home-directory state in the `change_uid + move_homedir` scenario.

### Important symbols / configuration
- Ownership/mode assertions for files under `/home/foo2`:
  - `toto` owned by `foo:foo`
  - `groot` owned by `foo:root`
  - `uroot` owned by `root:foo`
  - `.` owned by `foo:foo`
  - `..` owned by `root:root`
- Paths are quoted with backticks, implying exact string comparison in test tooling.

### Dependencies
- Depends on test harness comparing actual filesystem metadata (`mode`, `user`, `group`, path) against this fixture.
- Implicitly depends on user/group names (`foo`, `root`) existing in fixture account/group databases used by the test.

### Integration role
- Acts as the expected-output oracle for file ownership preservation/translation behavior when moving a home directory and changing user identity attributes.

### Risks
- Brittle to formatting differences if parser expects exact whitespace/quoting.
- Name-based ownership assertions can fail if NSS/user mapping in test env diverges from fixture expectations.
- Does not include numeric UID/GID, so test confidence depends on name resolution consistency.

### Study notes
- Mixed ownership matrix (`foo:root`, `root:foo`) is intentional: it checks selective chown semantics rather than blanket ownership rewrite.


## FILE: `sources/base-system/shadow/tests/usertools/usermod/50_usermod_change_uid+move_homedir/data/passwd`

### Purpose
Fixture `/etc/passwd` snapshot representing expected account database state for this test case after `usermod` operations.

### Important symbols / configuration
- Target user entry:
  - `foo:x:1001:1000::/home/foo2:/bin/false`
- Key fields under test:
  - Username: `foo`
  - UID: `1001`
  - Primary GID: `1000`
  - Home: `/home/foo2` (moved home)
  - Shell: `/bin/false`
- Includes many standard system users to provide a realistic passwd context.

### Dependencies
- Used by test harness components that seed or verify NSS/passwd state.
- Coupled with group/ownership fixtures in same test directory (including `home_ls-a`) to validate cross-file consistency.

### Integration role
- Defines authoritative identity metadata that should align with filesystem ownership checks in the companion fixture.

### Risks
- System-account list may vary across distros/releases; fixture assumes a Debian-like baseline.
- If test logic depends on full-file equality, unrelated account-order/content drift can cause false failures.
- Numeric IDs are hard-coded; collisions or environment leakage could invalidate assumptions.

### Study notes
- The critical assertion is not all system users, but the final `foo` record (`UID 1001`, home `/home/foo2`) matching the home-move + UID-change scenario.

