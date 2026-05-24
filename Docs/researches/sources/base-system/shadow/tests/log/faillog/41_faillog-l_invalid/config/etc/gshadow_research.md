# Research: sources/base-system/shadow/tests/log/faillog/41_faillog-l_invalid/config/etc/gshadow

Source group: `group-006454-b51061d5fc25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
- Primary group database fixture for the `faillog/41_faillog-l_invalid` test case.
- Defines GID map and supplementary memberships used to resolve account/group relations during test execution.

**Important symbols/configuration**
- Standard `name:passwd:GID:members` format.
- Contains system groups (`root`, `daemon`, `adm`, etc.) plus local/test group `foo:x:1000:`.
- Membership-heavy lines (`adm`, `lp`, `users`) include `foo`, likely to exercise cross-file consistency checks.
- `nogroup:x:65534:` aligns with `nobody`-style account patterns in Debian-like setups.

**Dependencies**
- Paired with `passwd` (for user existence/UID/GID mapping).
- Paired with `gshadow` (secure group metadata for same group names).
- Consumed by shadow-utils/NSS-compatible parsers in test harness.

**Integration role**
- Acts as baseline group authority for the invalid faillog scenario; other files can deliberately diverge from it.

**Risks**
- Potential intentional inconsistencies vs `gshadow` (member/admin lists differ for some groups) can trigger parser or validation edge paths.
- Duplicate semantic expectations (members in one file but not the other) may produce tool-dependent behavior.

**Study notes**
- Compare line-by-line with `gshadow` to identify exact mismatch vectors used by this test.

---

### `config/etc/gshadow`
**Purpose**
- Secure group database fixture corresponding to `group`, likely used to test strict/edge parsing behavior.

**Important symbols/configuration**
- Format: `name:passwd:admins:members`.
- Mostly `*` locked password markers, but `crontab` and `Debian-exim` use `x`, which is atypical relative to neighboring entries.
- Several entries differ from `group` memberships/admins (for example `tty`, `fax`, `cdrom`, `users`), creating cross-file tension.

**Dependencies**
- Must be interpreted together with `group` for canonical group state.
- Indirectly tied to `passwd` users (`foo`, etc.) referenced in membership fields.

**Integration role**
- Supplies alternate/secure-side group metadata that can expose mismatch handling in test logic around account logging tools.

**Risks**
- Divergent member/admin fields vs `group` can produce undefined or implementation-specific outcomes if tools assume synchronization.
- Non-uniform password field markers (`*` vs `x`) may intentionally stress validation branches.

**Study notes**
- This file is likely central to the “invalid” aspect; focus on entries where `group` and `gshadow` disagree.

---

### `config/etc/passwd`
**Purpose**
- User account fixture defining login names, UID/GID pairs, home, and shell for faillog test setup.

**Important symbols/configuration**
- Format: `name:passwd:UID:GID:gecos:home:shell`.
- Includes system users and test/local users: `foo` (1000), `bar` (1001), `baz` (1002).
- Primary GIDs map to existing groups (`foo`→1000, `Debian-exim`→102, etc.).
- Uses mostly non-login/service shells for system accounts; regular `/bin/sh` for test users.

**Dependencies**
- Coupled with `shadow` for authentication/aging state.
- Coupled with `group` for supplementary group resolution and GID name mapping.

**Integration role**
- Provides identities targeted by faillog logic (`-l` likely references login/account lookup paths), including valid and edge-case-style users.

**Risks**
- Any lookup for users not represented in complementary files (or represented inconsistently) can trigger negative test paths.
- Service/system account mix can mask whether failures are account-state related or parser-related unless isolated carefully.

**Study notes**
- Track `foo/bar/baz` through all four files; they are probable focal identities for this case.

---

### `config/etc/shadow`
**Purpose**
- Password hash/lock and aging fixture paired with `passwd`, used to drive account-state behavior in the test.

**Important symbols/configuration**
- Format: `name:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- `root` has a real hash; many system accounts use `*` (disabled login).
- `bar`, `Debian-exim`, `foo`, `baz` use `!` (locked), useful for negative-path auth/account checks.
- Aging values are largely uniform (`12977/12991`, `0:99999:7`), reducing variance outside lock-state.

**Dependencies**
- Directly keyed by usernames in `passwd`.
- Indirectly influences faillog-related behavior when account validity/loginability is evaluated.

**Integration role**
- Encodes account accessibility states that, combined with passwd/group data, can trigger invalid/edge handling in the faillog test.

**Risks**
- Username mismatches between `passwd` and `shadow` would be high-impact; none obvious here, so risk centers on lock semantics (`!`/`*`) interpretation.
- Tool differences in treating locked vs disabled accounts may affect reproducibility across environments.

**Study notes**
- Distinguish semantic intent of `*` versus `!` when analyzing failing assertions; this test likely depends on that distinction.

