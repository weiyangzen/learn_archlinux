# Research: sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/data/newusers.list

Source group: `group-006752-0884f003be61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/data/group`
- **Purpose:** Baseline `/etc/group` fixture for the test environment, including a precreated `foo` group (`GID 1000`).
- **Important symbols/config:** Standard Debian-like system groups; `foo:x:1000:` is the key expected non-system group.
- **Dependencies:** Must stay consistent with `gshadow` group names and with `passwd` primary GIDs.
- **Integration role:** Lets `newusers` run against realistic group state and verifies user creation does not break group mappings.
- **Risks:** Drift between `group` and `gshadow` or mismatched `foo` GID vs `passwd` can cause false failures unrelated to password hashing logic.
- **Study notes:** Focus on name/GID parity and presence of `foo` before/after user provisioning semantics.

### FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/data/gshadow`
- **Purpose:** Baseline `/etc/gshadow` fixture paired with `group`.
- **Important symbols/config:** Most entries use `*` (no usable group password); `crontab` and `Debian-exim` use `x`; `foo:*::`.
- **Dependencies:** Requires one-to-one group-name alignment with `group`.
- **Integration role:** Ensures shadow-group metadata exists so test exercises `newusers` in a complete group+gshadow setup.
- **Risks:** Any missing/extra group entry relative to `group` can fail account tooling before SHA256/PAM assertions are reached.
- **Study notes:** This file is mostly structural in this case; no special membership/admin lists are under test.

### FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/data/newusers.list`
- **Purpose:** Input record consumed by `newusers`.
- **Important symbols/config:** `foo:fooPass:::User Foo - Gecos Field::/bin/sh` supplies username, plaintext password, GECOS, shell; empty fields leave UID/GID/home defaults to tool policy.
- **Dependencies:** Parsed by `newusers`; expected outputs checked in `passwd`/`shadow`.
- **Integration role:** Core stimulus for this test case, specifically password handling under SHA256+PAM mode.
- **Risks:** Field-order mistakes or delimiter issues would test parser behavior instead of encryption behavior.
- **Study notes:** The plaintext `fooPass` is intentional test input; encryption verification happens via transformed value in `shadow`.

### FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/data/passwd`
- **Purpose:** Expected `/etc/passwd` state after applying `newusers.list`.
- **Important symbols/config:** `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh`; password placeholder `x` indicates hash is in `shadow`.
- **Dependencies:** Must align with `group` (`foo` GID 1000) and `shadow` (`foo` password entry).
- **Integration role:** Validates non-secret account attributes: UID/GID assignment, GECOS propagation, shell, and passwd/shadow split model.
- **Risks:** Empty home field for `foo` is atypical and could be environment-sensitive if tooling expects defaults.
- **Study notes:** Confirms account creation metadata, not hash algorithm details.

### FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/data/shadow`
- **Purpose:** Expected `/etc/shadow` state after user creation with SHA256+PAM.
- **Important symbols/config:** `foo:@PASS_SHA256 fooPass@:@TODAY@:0:99999:7:::` uses test macros/placeholders for deterministic comparison.
- **Dependencies:** Relies on test harness expansion for `@PASS_SHA256 ...@` and `@TODAY@`; tied to `newusers.list` plaintext password.
- **Integration role:** Primary assertion target for this scenario: password is stored hashed with SHA256 and date fields are set.
- **Risks:** If macro expansion/harness differs, failures may look like crypto regressions; PAM stack differences can also affect produced hashes.
- **Study notes:** This is the decisive file for the test intent; inspect macro-resolution logic when debugging failures.

