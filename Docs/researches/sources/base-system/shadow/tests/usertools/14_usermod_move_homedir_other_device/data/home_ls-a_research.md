# Research: sources/base-system/shadow/tests/usertools/14_usermod_move_homedir_other_device/data/home_ls-a

Source group: `group-007365-a23c049ca1cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/14_usermod_move_homedir_other_device/data/home_ls-a`

- **Purpose**: Golden-output fixture for a `ls -a`-style view of `foo`’s home after `usermod` moves it across devices.
- **Important symbols/config**: Captures inode types and metadata:
- Regular files: `.tata`, `toto`
- Char device: `null`
- Directories: `.`, `titi`, `..`
- Symlink: `tutu -> /tmp/home/foo2/toto`
- Ownership mostly `foo:foo`, with parent `..` as `root:root`.
- **Dependencies**: Used by the test harness as reference data; depends on deterministic ownership, permissions, and link target formatting in test environment.
- **Integration role**: Verifies move logic preserves mixed file types, hidden files, symlinks, and ownership in destination home.
- **Risks**: Brittle against formatting differences (`ls` output style, quoting/backticks), device-node creation constraints, or environment-specific UID/GID mapping.
- **Study notes**: This fixture emphasizes metadata fidelity, not just file presence; especially important for cross-device moves where copy/recreate behavior can silently alter attributes.

## `sources/base-system/shadow/tests/usertools/14_usermod_move_homedir_other_device/data/passwd`

- **Purpose**: Fixture `/etc/passwd` snapshot showing expected account database state for the same test scenario.
- **Important symbols/config**: Key line is `foo:x:1000:1000::/tmp/home/foo2:/bin/false`, indicating home was updated to new location.
- **Dependencies**: Consumed by user-management test logic that reads/parses passwd entries and validates post-`usermod` account fields.
- **Integration role**: Confirms account metadata update (home path) is consistent with filesystem fixture in `home_ls-a`.
- **Risks**: Static UID/GID and distro-style system account set can be environment-sensitive if reused outside this controlled test harness.
- **Study notes**: This file validates the identity-layer change (passwd record), while `home_ls-a` validates data-layer change (filesystem contents); both are needed for full move-home correctness.

