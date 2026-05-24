## `sources/base-system/shadow/man/po/uk.po` (chunk `262144-524288`, partial)

**Purpose**
- Ukrainian localization catalog (`.po`) for Shadow suite man pages, mapping English `msgid` strings from generated XML (`*.xml.out`) to `msgstr` translations.
- This chunk is documentation-heavy around account/auth tooling: `newusers`, `passwd`, `pwck`, `pwconv`, `shadow(3|5)`, `su`, `suauth`, `useradd`, `userdel`, `usermod`, `vipw/vigr`, `porttime`, `nologin`.

**Important symbols/configuration present**
- Many security/account config keys appear verbatim and must stay exact: `UID_MIN/MAX`, `SYS_UID_MIN/MAX`, `SUB_UID_*`, `SUB_GID_*`, `UMASK`, `CREATE_HOME`, `MAIL_DIR`, `ENV_TZ`, `ENV_HZ`, `ENVIRON_FILE`, `LOG_INIT`, etc.
- File paths and PAM hooks are central doc anchors: `/etc/passwd`, `/etc/shadow`, `/etc/login.defs`, `/etc/default/useradd`, `/etc/pam.d/passwd`, `/etc/pam.d/newusers`, `/etc/subuid`, `/etc/subgid`.
- Placeholder/XML tokens are pervasive (`<_:command-1/>`, `<_:filename-2/>`) and structurally significant.
- Multiple `#, fuzzy` entries and some empty `msgstr ""` indicate unfinished/outdated translation units.
- `#~` obsolete blocks preserve historical strings/options and show prior semantics.

**Dependencies**
- Gettext PO processing and `itstool` XML extraction flow (seen via `(itstool) path:` and `*.xml.out` references).
- Upstream Shadow manpage XML sources and option names; translation fidelity depends on those source strings.
- Runtime subject matter dependencies documented in text: PAM, NIS/LDAP, SELinux (`semanage`), TCB, shadow/passwd databases.

**Integration role**
- Feeds localized manpage output for Ukrainian docs in Shadow/base-system packaging.
- Acts as a non-code but high-impact interface for sysadmin behavior in account/password lifecycle operations.

**Risks**
- Fuzzy/untranslated entries in security-sensitive docs can mislead admins (password policy, lock/expire semantics, subid handling).
- Placeholder corruption (`<_:.../>`) can break rendering or produce malformed localized man pages.
- Terminology drift vs upstream (new options like `--add-subids-for-system`, YESCRYPT/BCRYPT round limits) may leave inaccurate guidance.
- Obsolete strings (`#~`) can cause confusion during maintenance if mistakenly revived.

**Study notes**
- Prioritize review of fuzzy/empty translations in `passwd`, `newusers`, and `useradd/usermod` sections first (highest operational/security impact).
- Validate all option/file/config identifiers remain untranslated and exact.
- Compare new crypto-related text (YESCRYPT/BCRYPT/SHA rounds) against current upstream English to catch stale Ukrainian phrasing.
- Treat this chunk as mid-file context only; final conclusions need adjacent chunks for header metadata and completion state.
