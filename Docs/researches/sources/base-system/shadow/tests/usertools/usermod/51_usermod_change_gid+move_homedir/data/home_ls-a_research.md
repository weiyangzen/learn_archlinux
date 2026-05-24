# Research: sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/data/home_ls-a

Source group: `group-008219-7048826739ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/data/home_ls-a`

**Purpose**
- Fixture snapshot of `ls -a`-style metadata for `/home/foo2` in test `51_usermod_change_gid+move_homedir`.
- Encodes expected ownership/permissions after a `usermod` operation that changes group and moves home.

**Important symbols / configuration**
- `foo:bar` ownership on:
  - file ``/home/foo2/toto``
  - directory ``/home/foo2/.``
- `root:root` ownership on parent ``/home/foo2/..``.
- Permissions shown:
  - `toto`: `-rw-r--r--`
  - home dir: `drwxr-xr-x`
  - parent: `drwxr-xr-x`

**Dependencies**
- Consumed by test harness assertions that compare expected filesystem state.
- Logically tied to account/group fixtures (notably user `foo`, group `bar`) from sibling data files.

**Integration role**
- Validates that moving home directory preserves/sets correct ownership for moved content and target home directory, without altering parent ownership.

**Risks / edge cases**
- If `ls` output formatting differs across environments (quoting, locale), strict text comparison can be brittle.
- Relies on group-name resolution (`bar`) matching numeric GID mapping elsewhere.

**Study notes**
- This file is a golden-output artifact, not executable logic.
- Best read together with `passwd` (and likely `group`) fixture to understand expected identity mapping.


### FILE: `sources/base-system/shadow/tests/usertools/usermod/51_usermod_change_gid+move_homedir/data/passwd`

**Purpose**
- `/etc/passwd` fixture used by the same `usermod` test scenario.
- Defines baseline/expected account database including test user `foo`.

**Important symbols / configuration**
- Key entry: `foo:x:1000:1001::/home/foo2:/bin/false`
  - UID `1000`
  - primary GID `1001`
  - home `/home/foo2`
  - shell `/bin/false`
- Standard system users are present to simulate realistic passwd content.

**Dependencies**
- Used by test tooling that runs `usermod` against fixture files instead of live system databases.
- Depends on corresponding group database fixture (not shown) to resolve GID `1001` to name `bar` used in filesystem listing fixture.

**Integration role**
- Establishes account identity and home path that should align with filesystem fixture (`home_ls-a`) after group-change + home-move workflow.

**Risks / edge cases**
- Inconsistency risk if passwd `foo` entry and filesystem ownership fixture diverge (e.g., GID/name mismatch).
- Tests may fail noisily if toolchain expects extra passwd fields or different ordering.

**Study notes**
- Presence of `/home/foo2` in passwd indicates fixture likely represents post-move state (or expected end state) rather than pure pre-state.
- Cross-check with command script/assertions in test directory is needed to confirm pre/post semantics.

