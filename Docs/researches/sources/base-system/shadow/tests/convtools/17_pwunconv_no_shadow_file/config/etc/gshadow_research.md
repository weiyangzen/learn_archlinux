# Research: sources/base-system/shadow/tests/convtools/17_pwunconv_no_shadow_file/config/etc/gshadow

Source group: `group-005077-18dff92800c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
- Primary UNIX group database fixture for `convtools/17_pwunconv_no_shadow_file`.
- Supplies canonical group names/GIDs plus a few non-system entries (`users`, `crontab`, `Debian-exim`, `foo`) for conversion/consistency checks.

**Important symbols/configuration**
- Format: `name:passwd_placeholder:gid:members`.
- Most entries use `x` in password field (expecting secure data in `gshadow`).
- `users:x:100:foo` tests explicit supplementary membership.
- `foo:x:1000:` aligns with user `foo` in `passwd`.

**Dependencies**
- Parsed jointly with `gshadow` by shadow-utils/group tooling.
- Must stay UID/GID-consistent with `passwd`/`shadow` fixtures for realistic test behavior.

**Integration role**
- Baseline group state consumed by convtools test harness to validate account/group conversion behavior under the “no shadow file” scenario.

**Risks**
- Intentional or accidental drift vs `gshadow` can change test semantics.
- Debian-centric system group set may hide portability issues on non-Debian layouts.

**Study notes**
- Compare this file to `gshadow` for one-to-one group presence and membership handling.
- Track whether the test expects strict reconciliation or tolerance for mismatches.

---

### `config/etc/gshadow`
**Purpose**
- Secure group database companion fixture for group password/admin/member metadata.

**Important symbols/configuration**
- Format: `name:passwd:admins:members`.
- Most groups have `*` (no valid group password).
- `crontab` and `Debian-exim` use `x` instead of `*`, useful for parser edge behavior.
- Contains `bar:*::` even though `bar` is absent from `group` (intentional inconsistency candidate).

**Dependencies**
- Coupled to `group`; tools may expect same group namespace between both files.
- Consumed by shadow/group conversion utilities in tests.

**Integration role**
- Exercises how convtools handle secure group metadata when entries are missing/extra across `group` and `gshadow`.

**Risks**
- Extra `bar` entry may trigger warning/error paths depending on strictness.
- Ambiguous meaning of `x` in gshadow password field can produce tool-version-specific behavior.

**Study notes**
- Verify whether test assertions expect preservation, pruning, or failure for unmatched entries (`bar`).
- Confirm member/admin field handling when blank.

---

### `config/etc/passwd`
**Purpose**
- Main account database fixture with system users plus test user `foo`.

**Important symbols/configuration**
- Format: `name:passwd_placeholder:uid:gid:gecos:home:shell`.
- Password field is uniformly `x`, implying real credentials in `shadow`.
- `foo:x:1000:1000::/home/foo:/bin/false` provides non-login local user.
- Includes common service accounts and `nobody` (`65534`).

**Dependencies**
- Must correlate with `shadow` for password/aging and with `group` for primary GIDs.
- Used by `pwunconv`-related tooling that may merge or rewrite passwd/shadow state.

**Integration role**
- Core identity source in the convtools test case; likely baseline for conversion behavior under shadow-file edge conditions.

**Risks**
- If UID/GID mapping drifts from `group`, conversion tests may fail for unrelated reasons.
- Service-account shell/home defaults can affect tool behavior if logic filters “login-capable” users.

**Study notes**
- Check that every passwd user has corresponding shadow entry in this fixture (it does).
- Focus on how locked accounts (`foo`, `Debian-exim` in shadow) are represented after conversion.

---

### `config/etc/shadow`
**Purpose**
- Secure password/aging database fixture paired with `passwd`.

**Important symbols/configuration**
- Format: `name:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has MD5-crypt hash (`$1$...`), others mostly `*` or `!`.
- `!` for `Debian-exim` and `foo` indicates locked passwords.
- Aging values (`12977`, `12991`, `0:99999:7`) provide realistic defaults.

**Dependencies**
- Directly tied to `passwd` user list/order and password placeholders (`x`).
- Critical input for `pwunconv` behavior, especially when testing absent/invalid shadow-file flows.

**Integration role**
- Provides credential/aging ground truth for conversion tool tests; likely compared against expected passwd rewrite outcomes.

**Risks**
- Real-looking hash in fixture can trigger policy/tooling concerns in some environments.
- Tool-specific handling differences between `*` and `!` may alter expected output.

**Study notes**
- Distinguish semantics: `*` (non-usable) vs `!` (locked) in assertions.
- Confirm whether this file is initial state, oracle, or both within the test harness.

