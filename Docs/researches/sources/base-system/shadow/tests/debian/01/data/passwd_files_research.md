# Research: sources/base-system/shadow/tests/debian/01/data/passwd_files

Source group: `group-005170-ff013ece2ae1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/debian/01/data/login_files`

- **Purpose**: Static expected file list for the Debian `login` package in shadow test `debian/01`; used to validate package split/contents at path level.
- **Important symbols/configuration**:
  - Core binaries: `/bin/login`, `/bin/su`, `/usr/bin/newgrp`, `/usr/bin/sg`, `/usr/sbin/nologin`.
  - Auth config touchpoints: `/etc/login.defs`, `/etc/pam.d/login`, `/etc/pam.d/su`, `/etc/securetty`.
  - Accounting tools/docs: `faillog`, `lastlog`, related manpages and docs.
  - Large i18n surface: many `shadow.mo` locales and translated manpages.
- **Dependencies implied by paths**:
  - PAM policy files under `/etc/pam.d`.
  - Shadow runtime/config behavior via `/etc/login.defs`.
  - Debian packaging metadata/docs (`/usr/share/doc/login`, lintian override).
- **Integration role**:
  - Acts as a golden manifest fixture for tests asserting which files belong to `login` vs other binary packages from the same source.
  - Helps catch packaging regressions (missing files, wrong package ownership, moved paths).
- **Risks**:
  - High churn risk from localization/manpage additions causing false negatives.
  - Path-level assertions can break across distro policy/path changes (`/bin` vs merged-usr expectations).
  - If test does strict equality, optional docs/translations can make builds brittle.
- **Study notes**:
  - Verify whether test treats order as significant or just set membership.
  - Check companion manifests (like `passwd_files`) to understand intended package boundary.
  - Confirm whether generated docs/locales are version-pinned or allowed to vary.

### `sources/base-system/shadow/tests/debian/01/data/passwd_files`

- **Purpose**: Static expected file list for Debian `passwd` package in the same test suite; validates admin/account-management tool packaging.
- **Important symbols/configuration**:
  - User/group management executables: `useradd/usermod/userdel`, `groupadd/groupmod/groupdel`, `passwd`, `chage`, `chfn`, `chsh`, `gpasswd`.
  - Conversion/check tools: `pwck`, `pwconv`, `pwunconv`, `grpck`, `grpconv`, `grpunconv`, `newusers`, `chpasswd/chgpasswd`.
  - Config/policy files: `/etc/default/useradd`, PAM files for password/account change flows, `/etc/cron.daily/passwd`, `/sbin/shadowconfig`.
  - Manpages include `subuid`/`subgid`, indicating subordinate ID documentation is packaged here.
- **Dependencies implied by paths**:
  - PAM integration for account/password utilities.
  - Cron integration for periodic passwd-related maintenance policy.
  - Debian-specific helper/config artifacts (`shadowconfig`, lintian override, Debian README).
- **Integration role**:
  - Golden manifest for the `passwd` binary package, complementary to `login_files`.
  - Encodes package responsibility for account DB manipulation and related docs.
- **Risks**:
  - Debian-specific tools (`shadowconfig`, cron script) may vary by release, increasing fixture fragility.
  - Localization/manpage matrix is broad and likely to drift over time.
  - Any tool relocation/renaming in upstream shadow or Debian policy can break tests even if behavior is fine.
- **Study notes**:
  - Compare against Debian packaging rules to see whether this list is auto-generated or hand-maintained.
  - Check if tests tolerate extra files or require exact match.
  - Review overlap boundaries with `login_files` to ensure no accidental ownership duplication/regression.

