# Research: sources/base-system/shadow/tests/cktools/pwck/17_pwck_duplicate_entry_passwd_delete_second/data/passwd

Source group: `group-004984-ee9630c8577f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/17_pwck_duplicate_entry_passwd_delete_second/data/passwd`

- **Purpose**: Test fixture for `pwck` behavior around duplicate `/etc/passwd` entries; based on path naming, this appears to be the expected/pass-through passwd state where the duplicate “second” entry has been removed.
- **Important symbols/configuration**:
- `name:passwd:uid:gid:gecos:home:shell` format is standard `/etc/passwd`.
- System accounts are included (`root`, `daemon`, `bin`, `sys`, etc.) plus one regular-style account `foo` (`uid/gid 1000`).
- `foo` appears exactly once in this fixture.
- **Dependencies**:
- Consumed by shadow test tooling (`cktools`/`pwck` test harness) that reads fixture files as passwd input or expected output.
- Semantics depend on libc/passwd parsing rules and `pwck` validation logic.
- **Integration role**:
- Acts as deterministic test data in scenario `17_pwck_duplicate_entry_passwd_delete_second`.
- Likely paired with another input fixture containing duplicates and compared after auto-fix/deletion behavior (inference from directory name).
- **Risks**:
- Fixture realism: minimal user set may miss edge cases (NIS/LDAP markers, empty shell, locked/system-special entries).
- If test expectations rely only on textual equality, parser-normalization differences (ordering, whitespace, newline handling) can cause brittle failures.
- **Study notes**:
- Confirm adjacent files (`input`, `expected`, test script) to verify whether this file is pre-fix input or post-fix expected output.
- Check whether the tested rule is “delete second duplicate” by username only, or by full entry collision including UID/GID.

