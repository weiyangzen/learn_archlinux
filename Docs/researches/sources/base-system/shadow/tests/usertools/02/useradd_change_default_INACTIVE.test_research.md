# Research: sources/base-system/shadow/tests/usertools/02/useradd_change_default_INACTIVE.test

Source group: `group-007308-2d500e460a9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/02/config.txt`
- **Purpose**: Test fixture note listing known account passwords used by this test area.
- **Important symbols/config**: Commented entries for `root` and `myuser` passwords; “no testsuite password” indicates no global suite password variable in this file.
- **Dependencies**: Human/test-runner reference only; no executable logic.
- **Integration role**: Supports operators/debugging when tests need account auth context.
- **Risks**: Plaintext credential hints in-repo (even if test-only) can normalize unsafe handling.
- **Study notes**: Treat as documentation, not consumed config; verify elsewhere whether these users are actually provisioned in common setup scripts.

## `sources/base-system/shadow/tests/usertools/02/useradd_change_default_EXPIRE.test`
- **Purpose**: Verifies `useradd -D --expiredate` updates `/etc/default/useradd` correctly.
- **Important symbols/config**: `save_config`, `restore_config`, `change_config`, `trap ... 0`, expected file `useradd_change_default_EXPIRE/useradd.default`.
- **Dependencies**: `../../common/config.sh`, `../../common/log.sh`, `useradd`, `diff`, writable `/etc/default/useradd`.
- **Integration role**: Single-flag regression test for default expiry-date mutation path.
- **Risks**: Requires root-like privileges and host file mutation; fragile outside isolated test env.
- **Study notes**: Log string says “Change default shell” though operation is expire date (copy/paste artifact).

## `sources/base-system/shadow/tests/usertools/02/useradd_change_default_GROUP.test`
- **Purpose**: Verifies `useradd -D --gid nogroup` updates default group in `/etc/default/useradd`.
- **Important symbols/config**: Same harness pattern; expected fixture `useradd_change_default_GROUP/useradd.default`.
- **Dependencies**: Common scripts, `useradd`, `diff`; presence of group `nogroup`.
- **Integration role**: Tests name-based group resolution when setting useradd defaults.
- **Risks**: Portability issue if `nogroup` is absent or named differently on target distro.
- **Study notes**: Same misleading “Change default shell” echo text.

## `sources/base-system/shadow/tests/usertools/02/useradd_change_default_HOME.test`
- **Purpose**: Verifies `useradd -D --base-dir /tmp` updates default home base directory.
- **Important symbols/config**: Expected fixture `useradd_change_default_HOME/useradd.default`.
- **Dependencies**: Common scripts, `useradd`, `diff`.
- **Integration role**: Covers base-dir default mutation behavior.
- **Risks**: Assumes canonical serialization format in `/etc/default/useradd`; format changes can break diff-based assertions.
- **Study notes**: Echo text again says “shell” while changing base-dir.

## `sources/base-system/shadow/tests/usertools/02/useradd_change_default_INACTIVE.test`
- **Purpose**: Verifies `useradd -D --inactive 10` updates inactive days default.
- **Important symbols/config**: Expected fixture `useradd_change_default_INACTIVE/useradd.default`.
- **Dependencies**: Common scripts, `useradd`, `diff`.
- **Integration role**: Validates inactivity default write path.
- **Risks**: Same privileged file-write dependency and strict text-diff fragility.
- **Study notes**: Copy/paste echo mismatch (“shell”) persists.

## `sources/base-system/shadow/tests/usertools/02/useradd_change_default_SHELL.test`
- **Purpose**: Verifies `useradd -D --shell /bin/foobar` updates default shell.
- **Important symbols/config**: Expected fixture `useradd_change_default_SHELL/useradd.default`.
- **Dependencies**: Common scripts, `useradd`, `diff`.
- **Integration role**: Direct coverage of default shell mutation.
- **Risks**: Uses nonstandard shell path; acceptable for config-write testing, but could conflict if validation tightens.
- **Study notes**: Here the echo text matches operation.

## `sources/base-system/shadow/tests/usertools/02/useradd_change_defaults.test`
- **Purpose**: Verifies bulk default update via one command: `-b`, `-e`, `-f`, `-g`, `-s`.
- **Important symbols/config**: Expected fixture `useradd_change_defaults/useradd.default`; group provided as numeric `1`.
- **Dependencies**: Common scripts, `useradd`, `diff`; system must accept specified group id.
- **Integration role**: End-to-end check that multiple defaults can be set atomically and serialized as expected.
- **Risks**: Sensitive to per-system group mapping and output formatting.
- **Study notes**: Complements single-option tests by catching interaction/ordering issues in final config file.

## `sources/base-system/shadow/tests/usertools/02/useradd_default_default_values.test`
- **Purpose**: Verifies built-in `useradd -D` output when `/etc/default/useradd` is missing.
- **Important symbols/config**: Removes `/etc/default/useradd`; compares to `data/useradd-D_default_values.out`.
- **Dependencies**: Common scripts, `rm`, `useradd`, `diff`, writable `tmp/`.
- **Integration role**: Ensures fallback/default reporting behavior without config file.
- **Risks**: Highly environment-sensitive if compiled defaults differ by distro/build options.
- **Study notes**: Good sentinel for upstream default changes; expected output file likely needs updates across versions.

## `sources/base-system/shadow/tests/usertools/02/useradd_get_default_values.test`
- **Purpose**: Verifies normal `useradd -D` output with standard config present.
- **Important symbols/config**: Captures to `tmp/out`; compares against `data/useradd-D.out`.
- **Dependencies**: Common scripts, `useradd`, `diff`, writable `tmp/`.
- **Integration role**: Baseline read-path test for default-value reporting.
- **Risks**: Textual snapshot tests can fail on benign formatting or locale differences.
- **Study notes**: Pair with previous test forms “config present vs absent” coverage for `useradd -D` output behavior.

