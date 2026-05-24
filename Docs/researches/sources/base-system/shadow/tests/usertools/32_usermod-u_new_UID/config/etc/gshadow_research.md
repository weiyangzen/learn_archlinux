# Research: sources/base-system/shadow/tests/usertools/32_usermod-u_new_UID/config/etc/gshadow

Source group: `group-007435-44f8db4834c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/32_usermod-u_new_UID/config/etc/group`

- **Purpose**: Static `/etc/group` fixture for the `usermod -u` (change UID) test case; defines baseline supplemental group memberships before mutation.
- **Important symbols/configuration**:
  - Standard system groups (`root`, `daemon`, `adm`, etc.) with fixed GIDs.
  - Test user/group `foo:x:1000:` and user `foo` listed as member in multiple groups (`adm`, `lp`, `fax`, `floppy`, `users`).
  - Mixed membership patterns (empty member lists vs populated lists) to validate selective updates.
- **Dependencies**:
  - Must align with `passwd` user names (`foo`, `root`, service users).
  - Must stay consistent with `gshadow` group names and membership/admin fields.
- **Integration role**:
  - Used by shadow test harness as NSS-like local files input when running user/group modification commands.
- **Risks**:
  - Group↔gshadow drift (same group, different members) can cause false failures unrelated to UID logic.
  - Reusing distro-like IDs may hide assumptions if tests run with host-coupled tooling.
- **Study notes**:
  - `usermod -u` should not directly change `/etc/group` entries (name-based membership), so this file likely checks for non-regression/no unintended edits.

---

### FILE: `sources/base-system/shadow/tests/usertools/32_usermod-u_new_UID/config/etc/gshadow`

- **Purpose**: Companion `/etc/gshadow` fixture for group security/admin metadata during UID-change testing.
- **Important symbols/configuration**:
  - Format includes password/admin/member fields; mostly locked (`*`) entries.
  - Explicit admin/member examples: `adm:*::root,foo`, `fax:*:foo:foo`, `cdrom:*:foo:foo`.
  - Some groups use `x` instead of `*` (`crontab`, `Debian-exim`), covering variant lock markers.
- **Dependencies**:
  - Must mirror group names from `/etc/group`.
  - Member/admin usernames should exist in `/etc/passwd`.
- **Integration role**:
  - Ensures tools that read/write group state can handle both `group` and `gshadow` coherently under test.
- **Risks**:
  - Any mismatch with `/etc/group` can produce failures that look like UID-change bugs.
  - Different lock token styles (`*`, `x`) may create parser-compatibility edge cases across implementations.
- **Study notes**:
  - Since `usermod -u` is UID-centric, expected behavior is typically preservation of gshadow membership/admin lists (username-based).

---

### FILE: `sources/base-system/shadow/tests/usertools/32_usermod-u_new_UID/config/etc/passwd`

- **Purpose**: Primary account database fixture defining initial UIDs/GIDs for `usermod -u new UID` testing.
- **Important symbols/configuration**:
  - Target user likely `foo:x:1000:1000::/home/foo:/bin/false`.
  - Mix of system/service accounts (low UIDs) and special `nobody:65534`.
  - Shell diversity (`/bin/sh`, `/bin/false`, `/bin/bash`) and home paths to keep realistic account records.
- **Dependencies**:
  - Primary GIDs reference `/etc/group` GID entries (e.g., `foo` GID 1000).
  - Username set must align with `/etc/shadow` entries.
- **Integration role**:
  - Main file mutated by `usermod -u`; test likely asserts UID change for `foo` while preserving other fields/users.
- **Risks**:
  - If UID collision values are introduced in test steps, expected outcomes depend on flags (`-o` etc.), so fixture alone is not enough.
  - Realistic but legacy account set may carry distro-specific assumptions into portability tests.
- **Study notes**:
  - Key verification points after run: only intended UID changes, no username/home/shell corruption, no accidental edits to unrelated accounts.

---

### FILE: `sources/base-system/shadow/tests/usertools/32_usermod-u_new_UID/config/etc/shadow`

- **Purpose**: Password-aging/authentication fixture paired with `passwd` for UID change test.
- **Important symbols/configuration**:
  - `root` has a real hash; most system users are locked with `*`; `Debian-exim` and `foo` use `!`.
  - Aging fields are populated consistently (`lastchg`, `min`, `max`, `warn`).
- **Dependencies**:
  - One-to-one username mapping with `/etc/passwd`.
  - Tooling that rewrites passwd records must preserve shadow integrity/order/format.
- **Integration role**:
  - Provides control to ensure `usermod -u` does not unintentionally alter password hashes/lock states/aging metadata.
- **Risks**:
  - Distinct lock semantics (`*` vs `!`) are easy to normalize incorrectly in rewrites.
  - Field-position mistakes can silently change account policy behavior.
- **Study notes**:
  - Expected for UID-only operations: shadow entries remain semantically unchanged except possibly safe file rewrite side effects (ordering/whitespace should still be checked).

