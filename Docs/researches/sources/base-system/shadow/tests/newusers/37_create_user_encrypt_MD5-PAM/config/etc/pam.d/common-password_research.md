# Research: sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/config/etc/pam.d/common-password

Source group: `group-006735-df274ceccfde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/config/etc/pam.d/common-password`

**Purpose**
Defines the shared PAM password-change stack used by services that include `common-password`. In this test fixture, it is configured to allow MD5-based password hashing via `pam_unix`.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure md5`
  - `md5`: enables MD5 hashing in `pam_unix`.
  - `obscure`: enables additional password quality checks.
  - control syntax `[success=1 default=ignore]` changes flow on success/failure.
- `password requisite pam_deny.so`
  - hard-fail fallback if prior modules do not succeed.
- `password required pam_permit.so`
  - ensures a positive return path exists in stack flow.
- Comments indicate this layout matches `pam-auth-update` “Primary/Additional” block conventions.

**Dependencies**
- PAM framework and module loader.
- `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Included by service-specific PAM files (notably `newusers` in this work item).

**Integration role**
Acts as the central password policy/hash mechanism for the test case. Any service including this file inherits MD5 password behavior, which is the core condition being exercised by `37_create_user_encrypt_MD5-PAM`.

**Risks / caveats**
- MD5 is weak by modern standards; acceptable here only as a compatibility/regression test target.
- Control-flag flow (`success=1`, deny/permit ordering) is subtle; small edits can alter outcomes significantly.
- Fixture behavior may differ from modern distro defaults that prefer stronger hashes.

**Study notes**
- Trace PAM control semantics for each line to understand why `deny` and `permit` both appear.
- Compare this fixture with non-MD5 test variants to isolate hash-selection behavior.
- Cross-check with `pam_unix(8)` option behavior for `md5` and `obscure`.

---

## FILE: `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/config/etc/pam.d/newusers`

**Purpose**
Defines PAM policy for the Shadow `chpasswd`/`newusers` service in this fixture by delegating to shared password rules.

**Important symbols / configuration**
- `@include common-password`
  - pulls in the stack defined in `etc/pam.d/common-password` for password handling.

**Dependencies**
- PAM include mechanism.
- Availability of `common-password` file in the fixture path.
- Indirectly depends on all modules referenced by `common-password`.

**Integration role**
This is the service entry point: when `newusers`/`chpasswd` invokes PAM password processing, it lands here and inherits MD5-enabled `pam_unix` behavior from `common-password`.

**Risks / caveats**
- Extremely minimal file means all behavior is externalized; missing or altered include target breaks expectations.
- Any changes in `common-password` immediately affect this service.

**Study notes**
- Treat this file as wiring, not policy.
- For debugging test behavior, inspect `common-password` first, then verify include resolution path.

