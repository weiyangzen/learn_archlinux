# Research: sources/base-system/linux-pam/ChangeLog.old/CHANGELOG-pam_unix

Source group: `group-003686-6d674a0d4247`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/ChangeLog.old/CHANGELOG`

**Purpose**
- Historical release/change narrative for Linux-PAM (1996–2005 era), now explicitly marked as deprecated for current tracking.
- Captures module evolution, portability work, security fixes, build-system transitions, and API behavior changes.

**Important symbols/configuration surfaced**
- API/return semantics: `PAM_INCOMPLETE`, `PAM_CONV_AGAIN`, `PAM_DATA_SILENT`, `PAM_DATA_REPLACE`, `PAM_NEW_AUTHTOK_REQD`, `PAM_AUTHTOK_EXPIRED`.
- Control syntax evolution: classic flags (`required`, `requisite`, etc.) plus bracket form like `[default=die success=ok]`.
- Core config paths and conventions: `/etc/pam.conf`, `/etc/pam.d/*`, module path defaults, include directives, `$ISA` support.
- Frequently referenced module options/features: `remember=`, `broken_shadow`, `noreap`, `promiscuous`, `debug`, `use_authtok`, and many module-specific flags.
- Major module set appears here: `pam_unix`, `pam_pwdb` (legacy), `pam_limits`, `pam_cracklib`, `pam_tally`, `pam_securetty`, `pam_access`, `pam_xauth`, etc.

**Dependencies and platform ties**
- External libs/features repeatedly mentioned: `libcrypt`, Cracklib dictionaries, DB/ndbm variants, gettext/i18n, SELinux, NIS/NIS+, syslog, rlimit kernel support.
- Portability footprint includes Linux, BSD, Solaris, HPUX, AIX, Darwin-era fixes.

**Integration role**
- Archival source for why behavior exists in legacy modules/config syntax.
- Useful when mapping old PAM stacks to newer behavior or interpreting old distro patches.
- Complements (but does not replace) active change sources (`NEWS`, active `ChangeLog`).

**Risks**
- Contains obsolete guidance and dead-era references (e.g., old SourceForge tracker workflow).
- Security posture and recommended defaults changed over time; historical entries can conflict with current best practices.
- Very noisy chronology; easy to misread one-off bugfix notes as present-day guarantees.

**Study notes**
- Key milestones to track while reading code history:
  - Early architecture/formats: `pam.conf` to `pam.d` transition.
  - API semantics and control-flag logic expansion.
  - `pam_unix` consolidation and `pam_pwdb` de-emphasis/removal trajectory.
  - Reentrancy/thread-safety and helper-binary hardening (`unix_chkpwd`).
  - 0.75 note about backward-incompatible libpam behavior changes.


## FILE: `sources/base-system/linux-pam/ChangeLog.old/CHANGELOG-pam_unix`

**Purpose**
- Narrow, module-specific change log for `pam_unix` around 1999, documenting the rewrite/consolidation phase and immediate follow-up fixes.

**Important symbols/configuration surfaced**
- Option and behavior markers: `likeauth` handling, `remember=XXX` (old password history), NULL `AUTHTOK` behavior, `DISALLOW_NULL_AUTHTOK` compatibility note.
- Files/data touched by behavior: `/etc/shadow` update path, `/etc/security/opasswd` (up to 400 stored old passwords).
- Helper hardening mention: signal handler added to `unix_chkpwd`.

**Dependencies**
- Explicit coupling to `pam_pwdb` code lineage (rewrite based on it).
- Integration with `pam_cracklib` during password-change flow.
- NIS+ support and uid-handling fixes.
- Crypto variants: MD5 fixes and temporary `crypt16` support/removal.

**Integration role**
- Explains why modern `pam_unix` has “single module” semantics and legacy-compatible option expectations.
- Provides provenance for auth/account/password behavior edge cases in old deployments.

**Risks**
- Notes include temporary or reversed decisions (`crypt16` added then removed due crypto/export concern).
- Historical bugfix context implies fragile areas: return-value restoration (`likeauth`), `seteuid` failure path, NIS+ uid handling, shadow updates with cracklib.
- Scope is incomplete (short window only), so it cannot stand alone for full module history.

**Study notes**
- Treat this file as a focused supplement to the main CHANGELOG.
- When auditing legacy auth behavior, prioritize entries on:
  - 1999-06-14 full rewrite/consolidation,
  - 1999-04-19 password history (`remember`/`opasswd`),
  - NIS+ and reentrancy fixes (June–August 1999),
  - shadow-update correctness with `pam_cracklib`.

