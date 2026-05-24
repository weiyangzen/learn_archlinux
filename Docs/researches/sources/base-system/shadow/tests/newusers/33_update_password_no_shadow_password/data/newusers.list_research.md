# Research: sources/base-system/shadow/tests/newusers/33_update_password_no_shadow_password/data/newusers.list

Source group: `group-006720-641dd324fb57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/33_update_password_no_shadow_password/data/newusers.list`

**Purpose**
- Input fixture for `newusers` in test case `33_update_password_no_shadow_password`.
- Describes a single account update/create record for user `foo` with a cleartext password field (`fooPass2`) and explicit GECOS/shell values.

**Important Symbols / Configuration**
- Record format is colon-delimited `login:passwd:uid:gid:gecos:home:shell`.
- `foo:fooPass2:::User Foo - Gecos Field::/bin/sh`
  - Empty `uid`/`gid` means allocator/default behavior is exercised.
  - Empty home field tests handling of missing home path.
  - Password provided in plaintext-like form to be consumed by test harness logic.

**Dependencies**
- Consumed by shadow test tooling around `newusers`.
- Interacts with site/password policy settings (e.g., hashing method macros used by expected outputs).

**Integration Role**
- Acts as the mutation request that should update `foo` in passwd-only mode (no shadow password entry expected in this scenario).
- Pairs with expected resulting `passwd` fixture to validate transformation.

**Risks**
- Ambiguity if parser behavior differs for empty fields across versions.
- Cleartext fixture values can be mistaken for production-safe patterns if reused outside tests.

**Study Notes**
- Compare this line directly against resulting `foo` entry in expected `passwd` to infer how password token substitution/hashing is represented.
- Verify whether account creation vs update branch is selected by presence of existing `foo` in baseline input set (not shown here).

---

## `sources/base-system/shadow/tests/newusers/33_update_password_no_shadow_password/data/passwd`

**Purpose**
- Expected `/etc/passwd` output fixture after running the `newusers` scenario.
- Validates that only target user `foo` is updated while system accounts remain unchanged.

**Important Symbols / Configuration**
- Standard passwd schema: `name:passwd:uid:gid:gecos:home:shell`.
- Key assertion line:
  - `foo:@PASS_DES fooPass2@:65535:65535:User Foo - Gecos Field::/bin/sh`
- `@PASS_DES fooPass2@` appears to be a test macro/token representing DES-style password handling expected in passwd when no shadow password is used.

**Dependencies**
- Depends on test harness token expansion/comparison rules for `@PASS_DES ...@`.
- Coupled with `newusers.list` fixture and likely `login.defs`/test config controlling crypt behavior.

**Integration Role**
- Golden file for regression checking in `shadow/tests/newusers`.
- Ensures passwd entry content (password token, uid/gid defaults, gecos, shell, blank home) matches expected semantics for “no shadow password” path.

**Risks**
- Macro-based expected password values may become brittle if crypt defaults/policies change.
- Inclusion of many static system users can hide minimal diffs; accidental fixture drift is possible during maintenance.

**Study Notes**
- Focus review on the `foo` line; other lines are mostly baseline context.
- UID/GID `65535` for `foo` is notable and should be cross-checked with test setup defaults to avoid misinterpreting as overflow/error behavior.

