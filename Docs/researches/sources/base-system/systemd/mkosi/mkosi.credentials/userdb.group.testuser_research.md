# Research: sources/base-system/systemd/mkosi/mkosi.credentials/userdb.group.testuser

Source group: `group-008483-9db6a739046a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/mkosi/mkosi.credentials/keyfile`

**Purpose**
- Plaintext credential payload file containing `test`.
- Likely used as a minimal fixture to verify credential loading/plumbing rather than semantic content.

**Important symbols/configuration**
- Single token: `test` (no key/value structure, no JSON envelope).

**Dependencies**
- No intrinsic format dependencies shown in-file.
- External consumer must know how to interpret raw credential blobs.

**Integration role**
- Acts as a simple credential input in mkosi/systemd test flows where “presence and transport” matter more than schema.

**Risks**
- If reused outside test scope, ambiguous content can cause misconfiguration.
- Plaintext secret-like material in repo (even test-only) can normalize unsafe handling patterns.

**Study notes**
- Trace where this filename is referenced to confirm whether parser expects raw bytes vs structured fields.
- Check whether this fixture is tied to specific systemd credential import APIs.

---

### FILE: `sources/base-system/systemd/mkosi/mkosi.credentials/userdb.group.testuser`

**Purpose**
- Test group record for userdb-style provisioning.

**Important symbols/configuration**
- `groupName`: `testuser`
- `gid`: `4711`
- `disposition`: `regular` (non-system/special account classification)

**Dependencies**
- JSON consumer for user/group database records.
- Assumes downstream accepts this schema and `disposition` enum value.

**Integration role**
- Provides group identity backing for the matching user fixture (`testuser`, gid/uid alignment context).

**Risks**
- Static `gid` may collide if used in non-isolated environments.
- Schema drift risk if userdb field names/enums change.

**Study notes**
- Verify expected schema version and whether additional fields (members, description) are optional/required in other paths.
- Cross-check tests asserting `disposition: regular` behavior.

---

### FILE: `sources/base-system/systemd/mkosi/mkosi.credentials/userdb.user.testuser`

**Purpose**
- Test user record defining login identity and password hash for `testuser`.

**Important symbols/configuration**
- `userName`: `testuser`
- `uid`: `4711`
- `disposition`: `regular`
- `enforcePasswordPolicy`: `false`
- `shell`: `/bin/bash`
- `privileged.hashedPassword`: `["$1$kqp7NF1f$tNnQcshPX53CSfRKTQD0R1"]` (MD5-crypt style hash prefix `$1$`)

**Dependencies**
- JSON userdb parser.
- Authentication stack that can read `privileged.hashedPassword`.
- Shell path availability (`/bin/bash`) in target image/runtime.

**Integration role**
- Complements the group fixture to create a complete test principal for credentialed login/userdb resolution scenarios.

**Risks**
- Uses weak/legacy hash format (`$1$` MD5-crypt) if interpreted as real auth material.
- Password policy disabled, which may hide policy-enforcement regressions.
- Fixed UID may collide outside isolated tests.

**Study notes**
- Confirm this is test-only and not used in production image recipes.
- Inspect consumers to see precedence among password sources and how `privileged` is validated.
- Check whether tests intentionally cover legacy hash support vs modern hashes (e.g., yescrypt/sha512).

