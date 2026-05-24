# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/32_chpasswd_invalid_user/config/etc/gshadow

Source group: `group-007671-59096997b809`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/chpasswd-PAM/32_chpasswd_invalid_user/config/etc/group`

- **Purpose**: Test fixture for `/etc/group` in the `chpasswd-PAM` case `32_chpasswd_invalid_user`; provides baseline group database while `chpasswd` is exercised against an invalid username path.
- **Important symbols/config**:
  - Standard `name:x:GID:members` entries.
  - Local test principal group: `foo:x:1000:`.
  - Broad distro-like system groups (`root`, `daemon`, `adm`, `sudo`, `nogroup`, etc.) to emulate realistic host state.
- **Dependencies**:
  - Paired with `passwd` (user/GID ownership consistency) and `gshadow` (secure group metadata).
  - Indirectly used via libc/NSS lookups while tools validate identities.
- **Integration role**: Part of a full synthetic `/etc` tree mounted/used by this test so behavior is deterministic and isolated from host machine accounts.
- **Risks**:
  - Membership mismatches vs `gshadow` can create ambiguous expectations if assertions rely on exact group membership semantics.
  - Fixture drift from modern distro defaults could hide portability issues.
- **Study notes**:
  - Check GID consistency with `passwd` (`foo` uses GID `1000` in both).
  - Record non-empty member lists (`adm`, `lp`, `users`, etc.) since they may affect edge-paths in account validation code.

---

## `sources/base-system/shadow/tests/usertools/chpasswd-PAM/32_chpasswd_invalid_user/config/etc/gshadow`

- **Purpose**: Secure-group companion fixture for the same invalid-user `chpasswd` PAM test.
- **Important symbols/config**:
  - Format `group:passwd:admins:members`.
  - Mostly `*` (no group password), with a few `x` entries (`crontab`, `Debian-exim`), and explicit admin/member examples (`fax`, `cdrom`, `adm`).
- **Dependencies**:
  - Must align with `/etc/group` names for parser/lookup stability.
  - Consulted by shadow/group utilities when secure group metadata is needed.
- **Integration role**: Supplies realistic secure-group data so `chpasswd` test runs in a complete account database environment, not a minimal mock.
- **Risks**:
  - Potential divergence from `/etc/group` membership/admin fields can cause side effects in tools that cross-check both files.
  - Group-password markers (`*`, `x`) may alter behavior in utilities beyond `chpasswd` if reused.
- **Study notes**:
  - Validate only what this test needs: for invalid-user behavior, existence/format correctness matters more than full semantic parity.
  - Keep file synchronized with any future fixture edits to `group`.

---

## `sources/base-system/shadow/tests/usertools/chpasswd-PAM/32_chpasswd_invalid_user/config/etc/passwd`

- **Purpose**: User account fixture for test case `32_chpasswd_invalid_user`.
- **Important symbols/config**:
  - Standard `name:x:UID:GID:gecos:home:shell`.
  - Includes system users plus test user `foo:x:1000:1000::/home/foo:/bin/false`.
  - `foo` exists here, which helps isolate “invalid user” to test input rather than missing baseline data.
- **Dependencies**:
  - Links to `group` by GID.
  - Links to `shadow` by username.
  - Used by NSS/PAM-aware account tools during user resolution.
- **Integration role**: Canonical identity map for the fixture; ensures deterministic UID/GID/user existence conditions across runs.
- **Risks**:
  - Any username mismatch with `shadow` breaks intended test setup.
  - Shell/home choices (`/bin/false`, service homes) may influence unrelated tests if fixture is shared.
- **Study notes**:
  - Key entries to track: `root` (UID 0), `nobody` (65534), `Debian-exim` (service), `foo` (local test account).
  - Confirm no duplicate UIDs/GIDs that could complicate lookup behavior.

---

## `sources/base-system/shadow/tests/usertools/chpasswd-PAM/32_chpasswd_invalid_user/config/etc/shadow`

- **Purpose**: Password-aging/authentication fixture paired with `passwd` for the same `chpasswd` invalid-user scenario.
- **Important symbols/config**:
  - Format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual hash (`$1$...`, MD5-crypt style).
  - Most service users are locked with `*`; `Debian-exim` and `foo` use `!` (locked).
  - Common aging values: `12977/12991`, `0:99999:7`.
- **Dependencies**:
  - Username one-to-one mapping with `passwd`.
  - Consumed by PAM/shadow routines invoked by `chpasswd`.
- **Integration role**: Ensures authentication state is explicit during test execution so failures are attributable to invalid target username logic, not missing shadow data.
- **Risks**:
  - Legacy hash type for `root` may not match hardened modern defaults.
  - Inconsistent lock semantics (`*` vs `!`) can matter if tests later assert exact lock behavior.
- **Study notes**:
  - For this case, focus on user existence and lock-state presence, not password verification success.
  - If extending tests, document expected treatment of `*` vs `!` before adding assertions.

