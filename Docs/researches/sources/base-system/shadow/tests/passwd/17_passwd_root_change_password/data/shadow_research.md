# Research: sources/base-system/shadow/tests/passwd/17_passwd_root_change_password/data/shadow

Source group: `group-006886-0a473b2900c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/passwd/17_passwd_root_change_password/data/shadow`

**Purpose**
- Test fixture for Shadow’s `passwd` test case `17_passwd_root_change_password`.
- Represents a synthetic `/etc/shadow` snapshot before/after templating, used to validate root password-change behavior.

**Important symbols / configuration**
- `root:@PASS_MD5 rootpassword@:@TODAY@:0:99999:7:::`  
  - Contains template markers `@PASS_MD5 rootpassword@` and `@TODAY@` that are expected to be replaced by the test harness.
  - Password aging fields are set (`min=0`, `max=99999`, `warn=7`).
- Most system accounts use `*` (login disabled).
- `Debian-exim:!` indicates a locked password entry.
- `foo:$1$...` is a concrete MD5-hashed password fixture account.

**Dependencies**
- Depends on test harness/template substitution logic to resolve `@...@` placeholders.
- Consumed by shadow/passwd test scripts/binaries that parse canonical `shadow(5)` field format.

**Integration role**
- Provides deterministic account-state input for passwd root-password change test flow.
- Lets the test verify both hash handling (MD5 case) and shadow aging metadata updates.

**Risks / edge cases**
- The `root` hash placeholder appears to include an internal space (`@PASS_MD5 rootpassword@`), which could break parsing if not transformed exactly.
- If placeholder expansion fails, root entry becomes invalid and test failures may be misleading.
- MD5 hash fixture may be legacy-only; behavior can vary if build/runtime policy rejects weak hashes.

**Study notes**
- Confirm where `@PASS_MD5 ...@` and `@TODAY@` are expanded and whether whitespace is intentional.
- Cross-check expected post-test `shadow` output to see which fields should mutate (hash, last-change day, aging fields).
- Validate that parser behavior for `*`, `!`, and active hashes is explicitly covered across related passwd tests.

