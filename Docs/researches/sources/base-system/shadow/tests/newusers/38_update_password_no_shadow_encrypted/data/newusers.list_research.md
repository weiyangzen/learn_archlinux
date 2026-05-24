# Research: sources/base-system/shadow/tests/newusers/38_update_password_no_shadow_encrypted/data/newusers.list

Source group: `group-006741-c2a46ed69d8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/38_update_password_no_shadow_encrypted/data/newusers.list`

**Purpose**
- Input fixture for the `newusers` test case `38_update_password_no_shadow_encrypted`.
- Provides one account record (`foo`) to drive password update behavior when shadow passwords are not used.

**Important symbols / configuration**
- Record format is `login:password:uid:gid:gecos:home:shell`.
- Entry: `foo:fozvMZd6F6hFU:::User Foo - Gecos Field::/bin/sh`
- `fozvMZd6F6hFU` appears to be an already-encrypted legacy hash (DES-crypt style length/pattern), not plain text.
- Empty UID/GID/home fields indicate `newusers` should preserve or default those values per tool logic.

**Dependencies**
- `newusers` parser/behavior from shadow utilities.
- Test harness files under the same test directory (not shown here), especially any “no shadow” environment setup.

**Integration role**
- Acts as the mutation request: update `foo`’s password/gecos/shell fields against an existing passwd database.

**Risks**
- Ambiguity if test code treats password as encrypted vs cleartext input.
- Legacy hash format can be policy-incompatible on modern systems if unexpectedly accepted outside test scope.

**Study notes**
- Compare this line directly with resulting `foo` record in fixture `passwd` to verify exactly which fields should be changed vs preserved.


### FILE: `sources/base-system/shadow/tests/newusers/38_update_password_no_shadow_encrypted/data/passwd`

**Purpose**
- `/etc/passwd` fixture for the same test, including standard system users and target user `foo`.
- Used to model the no-`/etc/shadow` path where encrypted password data lives in passwd field 2.

**Important symbols / configuration**
- Standard passwd format: `name:passwd:uid:gid:gecos:home:shell`.
- Most system accounts use `x` placeholder; target line is:
  - `foo:fozvMZd6F6hFU:65535:65535:User Foo - Gecos Field::/bin/sh`
- `foo` uses high UID/GID (`65535`) and empty home dir, matching edge-case style values often used in tests.

**Dependencies**
- POSIX/Linux passwd semantics.
- `newusers` behavior for updating existing entries without shadow backend.
- Test harness comparison logic (exact text/field matching).

**Integration role**
- Serves as the authoritative account database fixture to validate update behavior for encrypted password handling in passwd-only mode.

**Risks**
- `x` placeholders for other users imply mixed-style fixture; test must isolate `foo` behavior.
- High UID/GID and empty home can hide unrelated failures if assertions are too broad.

**Study notes**
- Key verification point is that `foo` password hash in passwd remains/updates correctly in passwd file (not shadow).
- Useful follow-up: confirm whether this file is pre-state or expected post-state in the test script to avoid misreading assertions.

