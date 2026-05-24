## Chunk Notes: `sources/base-system/shadow/man/po/pl.po` (chunk 2/2)

- **Purpose**: This is a Polish gettext catalog for Shadow suite manpages. It maps English doc strings (`msgid`) to Polish translations (`msgstr`) for account/auth tools and file formats.

- **What this chunk covers**: Mainly entries for `shadow(3|5)`, `sg(1)`, `su(1)`, `suauth(5)`, `useradd(8)`, `userdel(8)`, `usermod(8)`, and `vipw/vigr(8)`, including option semantics, exit codes, environment behavior, and account-aging rules.

- **Important symbols/configuration surfaced in docs**:
  - Account/password data files: `/etc/shadow`, `/etc/shadow-`, `/etc/default/useradd`, `/etc/skel`, `/etc/suauth`.
  - Policy/config keys: `ENV_PATH`, `ENV_SUPATH`, `ENV_TZ`, `ENV_HZ`, `MAIL_DIR`, `MAIL_FILE`, `LOG_INIT`, `CREATE_HOME`, `GROUPS`, `HOME`, `EXPIRE`, `UMASK`, `SUB_UID_*`, `SUB_GID_*`.
  - Hook paths: `/etc/shadow-maint/useradd-pre.d/*`, `useradd-post.d/*`, `userdel-pre.d/*`, `userdel-post.d/*`.
  - SELinux integration mentions (`--selinux-user`, `--selinux-range`, `semanage`).

- **Dependencies and format constraints**:
  - Depends on gettext PO conventions (`msgid/msgstr`, `#, fuzzy`, `#~` obsolete entries).
  - References generated XML manpage sources via `#: *.xml.out`.
  - Uses inline XML placeholder tokens like `<_:option-1/>`; these must remain structurally correct in translations.

- **Integration role**:
  - Feeds localized manpage build/install for Polish docs in Shadow.
  - Couples directly to upstream option names and behavior docs; when CLI/options change, this PO must track those strings to keep localized help accurate.

- **Risks observed in this chunk**:
  - Many untranslated entries (`msgstr ""`) and fuzzy entries can ship partial English or stale Polish text.
  - Security/ops-sensitive docs (`su`, `suauth`, account expiry, password aging, forced deletion) are high-risk for mistranslation.
  - Placeholder-heavy strings are fragile; malformed token order can break rendering or meaning.
  - Large block of `#~` obsolete translations indicates drift between current docs and historical translations.

- **Study notes**:
  - Prioritize review of `su(1)` environment/reset semantics and `useradd/usermod/userdel` lifecycle options, especially SELinux/subuid/subgid and run-parts hooks.
  - Validate fuzzy translations where option semantics changed (`--login`, `--preserve-environment`, `--no-user-group`, subids flags).
  - Treat this file as documentation data, not code logic; correctness here impacts operator behavior and security posture.
