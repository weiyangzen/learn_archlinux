# Research: sources/base-system/shadow/tests/convtools/20_pwunconv_usage_option/config/etc/gshadow

Source group: `group-005085-5037c84886dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/convtools/20_pwunconv_usage_option/config/etc/group`

- **Purpose**: Fixture group database for a `pwunconv`-related test case (`20_pwunconv_usage_option`), representing pre-conversion `/etc/group`.
- **Important symbols/config**:
  - Format: `group:passwd_field:gid:members`.
  - Mostly `x` in password field (indicates group password is in `/etc/gshadow`).
  - Includes standard system groups (`root`, `daemon`, `sudo`, `nogroup`) and service groups (`www-data`, `Debian-exim`).
  - GID mapping is explicit and should align with account primary groups in `passwd`.
- **Dependencies**:
  - Paired with `/etc/gshadow` for group password/admin/member metadata.
  - Referenced by `passwd` via each user’s primary GID.
- **Integration role**:
  - Baseline input to validate how convtools handle split group credential storage.
- **Risks**:
  - Any GID drift vs `passwd` can invalidate test semantics.
  - Missing/extra groups relative to `gshadow` may cause conversion/check failures.
- **Study notes**:
  - Compare 1:1 group name coverage with `gshadow` and check only intended credential fields differ.

## `sources/base-system/shadow/tests/convtools/20_pwunconv_usage_option/config/etc/gshadow`

- **Purpose**: Shadowed group credential fixture paired with `group`.
- **Important symbols/config**:
  - Format: `group:encrypted_passwd:admins:members`.
  - Most entries use `*` (group password disabled/locked).
  - `crontab` and `Debian-exim` use `x` here, which is notable because `x` is usually seen in `group` password fields.
- **Dependencies**:
  - Must stay synchronized by group name with `/etc/group`.
- **Integration role**:
  - Provides split secret/admin/member state that convtools may merge/remove depending on operation.
- **Risks**:
  - Unusual `x` values may intentionally test edge handling; changing them may weaken coverage.
  - Name/order mismatches with `group` can break deterministic test behavior.
- **Study notes**:
  - Treat `crontab`/`Debian-exim` as likely intentional corner cases for parser/usage-option behavior.

## `sources/base-system/shadow/tests/convtools/20_pwunconv_usage_option/config/etc/passwd`

- **Purpose**: Public account database fixture before `pwunconv`.
- **Important symbols/config**:
  - Format: `user:passwd_field:uid:gid:gecos:home:shell`.
  - Password field is `x` for all listed accounts, meaning hashes are expected in `/etc/shadow`.
  - Mix of login-capable and service users (`/bin/false`, `/bin/sh`), plus `root`.
  - Includes `nobody` and `Debian-exim`; primary GIDs should map to `group`.
- **Dependencies**:
  - Password/auth aging fields are delegated to `/etc/shadow`.
  - Primary GIDs depend on `/etc/group`.
- **Integration role**:
  - Core source file that `pwunconv` would rewrite by moving hash data from `shadow` into `passwd`.
- **Risks**:
  - UID/GID mismatches against group fixtures can mask or confound conversion assertions.
  - Service-account shell/homedir values may influence ancillary validation logic.
- **Study notes**:
  - For test expectations, focus on passwd field transitions (`x` -> hash/marker) after unshadowing.

## `sources/base-system/shadow/tests/convtools/20_pwunconv_usage_option/config/etc/shadow`

- **Purpose**: Shadow password/aging fixture paired with `passwd`.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:flag`.
  - `root` has an actual MD5-crypt style hash (`$1$...`), while many system users use `*` (non-login/locked).
  - `Debian-exim` uses `!` (locked password marker).
  - Aging defaults mostly `12977/12991:0:99999:7`.
- **Dependencies**:
  - Must align by username with `/etc/passwd`.
- **Integration role**:
  - Primary secret source that `pwunconv` consumes when collapsing shadowed auth back into `passwd`.
- **Risks**:
  - Username mismatch with `passwd` directly breaks conversion.
  - Marker semantics (`*` vs `!` vs real hash) are security-significant and likely assertion targets.
- **Study notes**:
  - Distinguish “no valid password” markers from real hashes when reasoning about expected post-conversion passwd content.

