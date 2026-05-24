# Research: sources/base-system/shadow/tests/failures/userdel/02_userdel_group_rename_failure/data/userdel.err

Source group: `group-005530-1f3aff22992a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/userdel/02_userdel_group_rename_failure/data/passwd`

- **Purpose**
  - Seed `/etc/passwd` fixture for a `userdel` failure-path test (`group_rename_failure` scenario).
  - Provides a realistic baseline account database so the test environment resembles a normal Debian-like system.

- **Important symbols / configuration**
  - Standard passwd fields: `name:x:uid:gid:gecos:home:shell`.
  - Mostly system/service accounts (`root`, `daemon`, `www-data`, `nobody`, `Debian-exim`), with locked/non-login style shells on some entries.
  - Includes UID/GID mappings that likely align with companion `group`/`shadow` fixtures in the same test dataset.

- **Dependencies**
  - Consumed by shadow-utils test harness and NSS/passwd parsing logic used by `userdel`.
  - Semantically coupled to sibling fixture files (`shadow`, likely `group`, `gshadow`) for consistency across account state.

- **Integration role**
  - Input state before invoking `userdel` in a controlled failure test where writing `/etc/group` changes fails.
  - Helps isolate failure behavior to group-file write path, not account lookup parsing.

- **Risks**
  - Fixture drift: if passwd entries diverge from other fixture files, tests may fail for the wrong reason.
  - Service-account distribution assumptions may reduce portability if tests expect distro-specific account sets.

- **Study notes**
  - Verify UID/GID coherence against `group` fixture in this case.
  - Confirm whether the target deleted user exists elsewhere in this test directory (not visible in provided snippet).

---

### FILE: `sources/base-system/shadow/tests/failures/userdel/02_userdel_group_rename_failure/data/shadow`

- **Purpose**
  - Seed `/etc/shadow` fixture paired with passwd data for the same failure-path test.

- **Important symbols / configuration**
  - Standard shadow fields: `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - Mix of password markers:
    - `*` for disabled logins on system accounts.
    - `!` on `Debian-exim` (locked).
    - Hash present for `root`.
  - Aging values (`12977`, `99999`, `7`) are consistent across many accounts to keep fixture simple and deterministic.

- **Dependencies**
  - Must align account names with `passwd` fixture.
  - Parsed by shadow-utils internals when `userdel` updates/removes account-related records.

- **Integration role**
  - Provides credential/aging side of account database so `userdel` execution path runs with complete auth files during the group rename failure injection.

- **Risks**
  - Name mismatch vs passwd would create unrelated errors.
  - Overly static dates may become confusing in debugging logs but are acceptable for deterministic tests.

- **Study notes**
  - Check whether this specific failure test expects no shadow modifications when group write fails (rollback/partial-write behavior).

---

### FILE: `sources/base-system/shadow/tests/failures/userdel/02_userdel_group_rename_failure/data/userdel.err`

- **Purpose**
  - Golden stderr output fixture asserting expected diagnostics for the failure scenario.

- **Important symbols / configuration**
  - Key lines:
    - `rename FAILURE /etc/group+ /etc/group`
    - `userdel: failure while writing changes to /etc/group`
  - Indicates failure occurs during atomic replace step (`/etc/group+` temp file rename).

- **Dependencies**
  - Compared by test harness against actual `userdel` stderr.
  - Tightly coupled to exact message wording from shadow-utils and the failure injection mechanism.

- **Integration role**
  - Encodes acceptance criteria for this negative test: proper error propagation and user-facing message on group-file write failure.

- **Risks**
  - Brittle to message wording changes, localization, or minor path-format differences.
  - If errno/context details change upstream, test may fail despite correct behavior.

- **Study notes**
  - Confirm whether harness uses exact match or regex; exact match implies higher maintenance cost.
  - Useful anchor for tracing error path from low-level rename failure to top-level `userdel` message.

