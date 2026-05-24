# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/config/etc/gshadow

Source group: `group-005692-98b41df12ef3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/config/etc/group)
**Purpose**
- Static `/etc/group` fixture for a `shadow` test case (`chgpasswd` invalid `-c` usage path).
- Provides a realistic baseline of system groups plus one regular-space style account group mapping (`users`, `nogroup`, `crontab`, `Debian-exim`).

**Important symbols/configuration**
- Canonical group format: `name:x:GID:members`.
- Broad Debian-like GID map (0..102 and 65534).
- No explicit member lists (all trailing fields empty).

**Dependencies**
- Must align with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/config/etc/passwd) primary GIDs.
- Companion privileged group metadata is in [`gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/config/etc/gshadow).

**Integration role**
- Baseline identity DB input for test sandbox before invoking `chgpasswd`.

**Risks**
- Any GID drift vs `passwd` can produce failures unrelated to `chgpasswd -c` option parsing.
- Empty member lists reduce coverage for member-update side effects.

**Study notes**
- Fixture appears intentionally minimal for option-validation flow rather than full group-management behavior.

---

### [config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/config/etc/gshadow)
**Purpose**
- Secure group metadata fixture paired with `group` for the same `chgpasswd` test.

**Important symbols/configuration**
- Format: `group:password:admins:members`.
- Most entries use `*` (non-usable/locked group password marker).
- `crontab` and `Debian-exim` use `x` instead of `*`, a notable variation in this fixture.

**Dependencies**
- Name-level parity required with [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/config/etc/group).
- Consumed by shadow-utils group password handling paths.

**Integration role**
- Ensures test environment has both public (`group`) and shadow (`gshadow`) group sources present.

**Risks**
- Mixed `*`/`x` markers could trigger behavior differences if code path unexpectedly reads/validates entries despite the test targeting usage error handling.

**Study notes**
- Admin/member lists are empty everywhere, reinforcing that this case is not about membership semantics.

---

### [config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/config/etc/passwd)
**Purpose**
- User account fixture for NSS-style identity resolution during test execution.

**Important symbols/configuration**
- Standard fields: `user:x:UID:GID:gecos:home:shell`.
- Includes system users and a regular test user: `foo:x:1000:1000::/nonexistent:/bin/sh`.
- `Debian-exim` uses `/bin/false`; many system accounts use `/bin/sh`.

**Dependencies**
- Primary GIDs should correspond to entries in [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/config/etc/group).
- Password state delegated to [`shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/config/etc/shadow).

**Integration role**
- Provides user context so test runtime resembles a normal system account database.

**Risks**
- `foo` has GID 1000, but this fixture’s `group` file does not show an explicit `1000` group entry; if strict consistency checks run, this can introduce unrelated noise.

**Study notes**
- Presence of one non-system user (`foo`) suggests fixture may be reused across multiple account/group tool tests.

---

### [config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/config/etc/shadow)
**Purpose**
- Secure password-aging fixture corresponding to `passwd` users.

**Important symbols/configuration**
- Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has a real hash (`$1$...`, MD5-crypt style).
- Most service users use `*` (disabled login), `Debian-exim` uses `!` (locked).

**Dependencies**
- Must stay username-synchronized with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/config/etc/passwd).
- Read by shadow-utils internals even when a test primarily validates CLI usage failure.

**Integration role**
- Completes the account DB quartet (`passwd`/`shadow` + `group`/`gshadow`) for deterministic test setup.

**Risks**
- If parser/validation touches shadow entries before option rejection, malformed or inconsistent records could mask the intended invalid-`-c` usage assertion.

**Study notes**
- Aging fields are mostly uniform (`0:99999:7`), indicating fixture stability is prioritized over password-policy edge coverage.

