# Research: sources/base-system/shadow/tests/usertools/usermod/49_usermod_change_gid+move_homedir_other_device/data/home_ls-a

Source group: `group-008211-7d91958a25a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/49_usermod_change_gid+move_homedir_other_device/data/home_ls-a`

**Purpose**
- Golden-output fixture for a `usermod` test case involving GID change plus home directory move across devices.
- Captures expected `ls -la`-style metadata (mode, owner:group, path, and symlink target) after operation.

**Important symbols / configuration**
- Ownership matrix is the key signal:
  - Files owned by `1000:1001` (user/group pair expected for most user files).
  - Edge ownership cases: `0:1001` (`uroot`), `1000:0` (`groot`), `0:0` parent `..`.
- Mixed node types are intentionally present:
  - Regular files, directory (`titi`), symlink (`tutu -> /tmp/home/foo2/toto`), and char device (`null`).
- Home path in listing is `/home/foo2/...`, while symlink target points into `/tmp/home/foo2/...`.

**Dependencies**
- Consumed by the shadow test harness/parser for `usermod` tool tests.
- Assumes deterministic UID/GID mapping in fixture context (not name-based).

**Integration role**
- Verifies preservation/correction of ownership and special-file handling during cross-device move logic.
- Helps detect regressions in recursive copy/chown behavior and symlink treatment.

**Risks**
- Fragile to formatting/parsing differences if test harness expects exact text.
- Device node and symlink behavior can vary by environment if test isolation is weak.
- Hard-coded numeric IDs reduce portability if fixtures are reused outside controlled test setup.

**Study notes**
- Cross-check expected ownership transitions against `passwd` fixture (`foo` UID 1000, GID 1001).
- Pay attention to whether symlink target rewriting is expected or intentionally unchanged.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/49_usermod_change_gid+move_homedir_other_device/data/passwd`

**Purpose**
- Fixture `/etc/passwd` snapshot for the same `usermod` test case.
- Defines baseline system accounts and the target test account `foo`.

**Important symbols / configuration**
- Critical line: `foo:x:1000:1001::/tmp/home/foo2:/bin/false`
  - UID `1000`, primary GID `1001`, home `/tmp/home/foo2`, shell disabled.
- Includes standard Debian-like service/system users; mostly context noise for realism.
- Numeric IDs are explicit and drive ownership assertions in paired fixtures.

**Dependencies**
- Parsed by test setup logic and/or mocked NSS/account-management code path in shadow tests.
- Coupled with filesystem fixture (`home_ls-a`) to validate ownership/home-move outcomes.

**Integration role**
- Supplies authoritative account metadata used by `usermod` invocation and post-state checks.
- Enables testing of GID/home updates without relying on host `/etc/passwd`.

**Risks**
- If UID/GID in this file drift from filesystem fixture expectations, test failures become misleading.
- Distribution-specific account lists can introduce unnecessary churn if compared too strictly.

**Study notes**
- Confirm whether `/tmp/home/foo2` is pre- or post-operation state relative to `/home/foo2` paths in `home_ls-a`.
- For debugging failures, first align `foo`’s UID/GID/home here with every ownership/path assertion in companion data files.

