# Research: sources/base-system/shadow/po/dz.po

Source group: `group-004517-1394386983c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/po/dz.po`

### Purpose
Dzongkha (`Language: dz`) gettext catalog for the `shadow` suite.  
It localizes CLI/help/error text used by account/authentication tools (`login`, `su`, `passwd`, `useradd`, `usermod`, `group*`, `chage`, `faillog`, `lastlog`, etc.).

### Important symbols and configuration
- PO metadata:
  - `Project-Id-Version: shadow 4.0.17`
  - `POT-Creation-Date: 2025-12-30`
  - `PO-Revision-Date: 2006-06-01` (very old vs template date)
  - `charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
- Translation mechanics present:
  - `msgid`/`msgstr`
  - `msgid_plural` with `msgstr[0]`, `msgstr[1]`
  - flags like `c-format`, `fuzzy`
  - obsolete entries prefixed `#~`
- Many entries are still untranslated (`msgstr ""`) and many are `fuzzy`, indicating partial/stale localization coverage.

### Dependencies and interfaces implied by strings
- Runtime i18n path: gettext/libintl-style lookup of message keys.
- Shadow stack integration points visible in messages:
  - PAM (`pam_start`, `pam_chauthtok`)
  - SELinux / `libsemanage`
  - `libcrypt`/hash methods (`ENCRYPT_METHOD`, SHA/BCRYPT/YESCRYPT rounds)
  - audit interface, `nscd`
  - subordinate ID mapping (`subuid`/`subgid`)
  - filesystem/TCB/BTRFS/chroot behaviors.

### Integration role in the repository
- Acts as a localization resource, not executable logic.
- Provides user-facing text consistency for system-account tooling in Dzongkha.
- Must track upstream POT updates to keep option descriptions/errors aligned with current binaries.

### Risks
- **Staleness risk:** 2006 translation revision against a 2025 POT suggests drift.
- **Behavioral UX risk:** empty `msgstr` causes fallback to English for critical auth/account flows.
- **Safety/clarity risk:** `fuzzy` translations may be semantically wrong for security-sensitive prompts.
- **Formatting risk:** `%` placeholders (`%s`, `%lu`, `%jd`, etc.) must exactly match `msgid`; mismatches can break output or crash formatting paths.
- **Operational risk:** obsolete `#~` entries can hide historical wording but are not active; maintainers may misread coverage.

### Study notes
- Prioritize review of:
  - `fuzzy` + empty translations first, especially auth prompts and destructive/account-modification messages.
  - all `c-format` entries for placeholder parity.
  - newer domains in this file (SELinux, subids, BTRFS, chroot) likely added long after original translation effort.
- Useful maintenance workflow: run gettext validation (`msgfmt --check`) and compare against current POT to quantify missing/obsolete coverage.

