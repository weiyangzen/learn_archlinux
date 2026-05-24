# Research: sources/base-system/shadow/tests/usertools/36_usermod_change_uid+move_homedir_other_device/data/home_ls-a

Source group: `group-007453-4253bd656f16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/36_usermod_change_uid+move_homedir_other_device/data/home_ls-a`

- Purpose: Golden fixture for the `usermod` test case that changes UID and moves home directory across devices; captures expected `ls -a`-style state of `/home/foo2`.
- Important symbols/config:
- `1001:1000` ownership on regular file (`.tata`, `toto`), char device (`null`), directory (`titi`), and symlink (`tutu`) verifies ownership preservation/retargeting after move.
- `drwxr-xr-x 0:0 /home/foo2/..` and `drwxr-xr-x 1001:1000 /home/foo2/.` separate parent vs home-dir ownership expectations.
- Symlink expectation: `/home/foo2/tutu -> /tmp/home/foo2/toto` indicates link target string is preserved as recorded (not rewritten to new base path).
- Dependencies/integration role: Consumed by shadow test harness as expected filesystem metadata/output for case `36_usermod_change_uid+move_homedir_other_device`.
- Risks:
- Device nodes (`crw-r--r-- ... null`) and symlink handling can vary by environment/container policy, making tests brittle across CI/runtime constraints.
- String-format dependence on `ls`-like output can fail on locale/tooling differences if parser is strict.
- Study notes: This fixture is strong evidence the test validates more than plain files (includes dotfiles, special files, directories, and symlinks), so behavioral coverage is around recursive metadata correctness during cross-device home moves.

### `sources/base-system/shadow/tests/usertools/36_usermod_change_uid+move_homedir_other_device/data/passwd`

- Purpose: Input/expected passwd database fixture for the same test scenario; defines system accounts plus target user state.
- Important symbols/config:
- Target entry: `foo:x:1001:1000::/tmp/home/foo2:/bin/false`.
- `foo` UID/GID (`1001:1000`) and home path (`/tmp/home/foo2`) encode the post-change account attributes under test.
- Standard system users (`root`, `daemon`, `nobody`, etc.) provide realistic baseline passwd context rather than isolated single-user input.
- Dependencies/integration role: Used by test setup/verification for user database state while filesystem fixtures validate on-disk move/chown side effects.
- Risks:
- Tight coupling to exact passwd line ordering/contents can cause false failures if distro defaults differ.
- Using `/bin/false` and `/tmp/...` paths is test-safe but may behave differently if environment enforces unusual NSS/PAM or path policies.
- Study notes: Combined with `home_ls-a`, this file suggests the test checks consistency between account metadata (`/etc/passwd`) and resulting home directory ownership/location after `usermod` operations across filesystems.

