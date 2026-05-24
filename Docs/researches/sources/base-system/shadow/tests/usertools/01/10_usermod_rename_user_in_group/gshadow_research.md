# Research: sources/base-system/shadow/tests/usertools/01/10_usermod_rename_user_in_group/gshadow

Source group: `group-007287-834906a48f80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/01/10_usermod_rename_user_in_group/group`

- **Purpose**: Group database fixture for the `usermod` rename-in-group test case.
- **Important symbols/config**:
  - `daemon:x:1:test2` is the key line: supplementary membership references `test2`.
  - `test1:x:1000:` group exists with no listed members.
- **Dependencies**:
  - Must align with `passwd` user names/UID/GID mapping.
  - Must align with `gshadow` member lists for the same groups.
- **Integration role**:
  - Verifies whether group member lists reflect the renamed login (`test1` → `test2`) in `/etc/group`-style data.
- **Risks**:
  - If harness expects pre-rename state, this fixture would represent post-rename state; interpretation depends on surrounding test driver.
  - Large baseline of distro groups can make fixture updates brittle.
- **Study notes**:
  - Focus on whether only member strings changed, not group name/GID.

## FILE: `sources/base-system/shadow/tests/usertools/01/10_usermod_rename_user_in_group/gshadow`

- **Purpose**: Secure group database companion fixture for the same rename scenario.
- **Important symbols/config**:
  - `daemon:*::test2` mirrors the membership rename in secure group data.
  - `test1:!::` indicates the `test1` group exists and is locked/no members listed.
- **Dependencies**:
  - Must stay consistent with `group` for membership lists and group names.
- **Integration role**:
  - Ensures `usermod`-related membership updates are propagated to both `group` and `gshadow`, not just one file.
- **Risks**:
  - Desync risk: tests may pass one DB but fail the other if update logic is incomplete.
- **Study notes**:
  - In shadow-utils flows, `group`/`gshadow` consistency is a core invariant; this fixture explicitly exercises that.

## FILE: `sources/base-system/shadow/tests/usertools/01/10_usermod_rename_user_in_group/passwd`

- **Purpose**: Account database fixture showing renamed login state.
- **Important symbols/config**:
  - `test2:x:1000:1000::/home/test1:/bin/sh` is the key account row.
  - Login name is `test2`, but home remains `/home/test1`.
  - Primary GID is `1000`; matching group name in `group` is `test1`.
- **Dependencies**:
  - Coupled to `group` (`gid 1000`) and `shadow` (`test2` entry).
- **Integration role**:
  - Demonstrates expected `usermod -l` behavior: rename login without automatically renaming home directory or primary group name.
- **Risks**:
  - Assumptions about automatic home/group renaming can cause false expectations in downstream tooling.
- **Study notes**:
  - This fixture is useful to distinguish “login rename” from “home/group rename” semantics.

## FILE: `sources/base-system/shadow/tests/usertools/01/10_usermod_rename_user_in_group/shadow`

- **Purpose**: Secure password-aging fixture for the renamed account.
- **Important symbols/config**:
  - `test2:!:@TODAY@:0:99999:7:::` is the key line.
  - `!` indicates locked password.
  - `@TODAY@` is a template token (likely substituted by harness at runtime).
- **Dependencies**:
  - Must match `passwd` login names exactly (`test2` exists, `test1` absent as user).
- **Integration role**:
  - Confirms rename handling includes shadow entry name transition and date-token normalization in test execution.
- **Risks**:
  - Token substitution failures (`@TODAY@`) can break deterministic comparisons.
- **Study notes**:
  - Check harness preprocessing rules for date placeholders before asserting raw file equality.

