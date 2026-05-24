# Research: sources/base-system/shadow/tests/chroot/groupmod/01_groupmod--root/data/gshadow

Source group: `group-004703-1715863082e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/groupmod/01_groupmod--root/data/group`

- **Purpose**: Static `/etc/group` fixture for a `groupmod --root` chroot test case in `shadow` tests. It provides a realistic baseline group database before mutation.
- **Important symbols/configuration**:
  - Standard system groups (`root`, `daemon`, `sudo`, `audio`, etc.) with fixed low GIDs.
  - `nogroup` uses `65534`, matching common sentinel behavior.
  - Test-relevant custom entries: `myuser:x:424242:` and `utilisateurs:x:100:`.
  - Format is canonical `name:passwd_placeholder:gid:members`, with empty member lists throughout.
- **Dependencies**:
  - Paired with matching `gshadow` fixture; tools under test typically expect both files to be coherent.
  - Consumed by the chroot test harness for `groupmod` behavior under `--root`.
- **Integration role**:
  - Acts as input state for group metadata edits (name/GID/password-field handling) and for verifying resulting file rewrites.
- **Risks/edge points**:
  - Any change in entry order, GID values, or presence of custom groups can break assertions in golden-file style tests.
  - High custom GID (`424242`) is intentional-looking and may target boundary/non-default handling paths.
- **Study notes**:
  - Compare post-test outputs against this baseline to isolate exactly what `groupmod` is expected to touch.
  - Pay attention to synchronization rules with `gshadow` for renamed or removed groups.

## FILE: `sources/base-system/shadow/tests/chroot/groupmod/01_groupmod--root/data/gshadow`

- **Purpose**: Companion `/etc/gshadow` fixture for the same chroot `groupmod` test, representing secure group metadata state.
- **Important symbols/configuration**:
  - Same group name set as `group` file, preserving one-to-one correspondence.
  - All admin/member fields are empty (`::`), simplifying mutation assertions.
  - Most password fields are `*`; a few are `x` (`crontab`, `Debian-exim`, `myuser`), giving mixed password-field states for parser/update coverage.
  - Format is `name:passwd:admins:members`.
- **Dependencies**:
  - Must remain aligned with `data/group` entry names for consistency checks by shadow utilities.
  - Used by test logic validating `groupmod` updates under chroot rootfs.
- **Integration role**:
  - Provides authoritative secure-group side of modifications so tests can verify cross-file consistency when groups are changed.
- **Risks/edge points**:
  - Name mismatches with `group` would create failure modes unrelated to target behavior.
  - Subtle password-field token differences (`*` vs `x`) may be semantically important to expected output diffs.
- **Study notes**:
  - When reviewing failures, check both structural sync (same group names) and token preservation in field 2.
  - This fixture is intentionally sparse in admins/members, so tests likely focus on identity/metadata transitions, not membership logic.

