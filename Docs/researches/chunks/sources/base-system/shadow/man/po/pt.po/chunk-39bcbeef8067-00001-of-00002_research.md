## Chunk Research Notes — `sources/base-system/shadow/man/po/pt.po` (chunk `39bcbeef8067-00001-of-00002`)

### Purpose
- GNU gettext `.po` localization file for **European Portuguese** translations of Shadow suite manpages.
- Maps DocBook-manpage source strings (`msgid`) to translated strings (`msgstr`) for many commands/files in account/password management (`vipw`, `usermod`, `userdel`, `useradd`, `su`, `passwd`, `pwck`, `pwconv`, etc.).
- This chunk is a **partial view** (starts at file header, ends mid-`newusers` option text).

### Important symbols / configuration captured in this chunk
- PO metadata: `Project-Id-Version: shadow 4.8.1-1`, `Language: pt`, plural rule `nplurals=2; plural=(n != 1);`.
- Heavily referenced config knobs from `login.defs` and related behavior:
  - `USE_TCB`, `TCB_SYMLINKS`, `TCB_AUTH_GROUP`
  - `UID_MIN/UID_MAX`, `SYS_UID_MIN/SYS_UID_MAX`
  - `GID_MIN/GID_MAX`, `SYS_GID_MIN/SYS_GID_MAX`
  - `SUB_UID_*`, `SUB_GID_*`
  - `PASS_MAX_DAYS`, `PASS_MIN_DAYS`, `PASS_WARN_AGE`
  - `ENCRYPT_METHOD`, `MD5_CRYPT_ENAB`, `SHA_CRYPT_*`
  - `USERGROUPS_ENAB`, `MAIL_DIR`, `MAIL_FILE`, `MAX_MEMBERS_PER_GROUP`, `CREATE_HOME`, `UMASK`
  - `ENV_PATH`, `ENV_SUPATH`, `ENV_TZ`, `ENV_HZ`, `ENVIRON_FILE`, `SU_WHEEL_ONLY`, `SYSLOG_SU_ENAB`, `SYSLOG_SG_ENAB`.
- Environment vars documented in translated manpages: `VISUAL`, `EDITOR`, `PATH`, `IFS`, `HOME`, `SHELL`, `USER`, `LOGNAME`, `TERM`, etc.
- Core managed files repeatedly referenced: `/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/gshadow`, `/etc/login.defs`, `/etc/default/useradd`, `/etc/subuid`, `/etc/subgid`, `/etc/suauth`, `/etc/porttime`.

### Dependencies / format characteristics
- Standard gettext PO structure with source references like `#: usermod.8.xml:...`.
- Content is coupled to upstream DocBook XML man sources (`*.xml`) and manpage generation pipeline.
- Translation includes XML-like inline tags (`<command>`, `<option>`, `<filename>`, `<citerefentry>`) that must remain syntactically valid.

### Integration role in repo
- Documentation/localization asset, not executable runtime logic.
- Influences generated Portuguese manpages for base-system/shadow packaging/docs.
- Provides user-facing guidance for critical account/security commands; accuracy affects admin behavior and safety.

### Risks observed in this chunk
- High density of inline markup and placeholders (`<placeholder-1/>`, entities, tag boundaries) makes breakage risk non-trivial during edits/merges.
- Some visible linguistic/typographic inconsistencies and minor grammar issues; low runtime risk but can reduce clarity.
- Security-sensitive semantics are translated (account lock/expiry, shadow conversion, password policy). Any mistranslation can cause operational mistakes.
- Chunk ends mid-entry (`newusers` section), so full consistency checks require chunk 2.

### Study notes
- Treat this file as **documentation-critical** for account/security tooling.
- If reviewing quality, prioritize:
  - placeholder/tag integrity,
  - option/flag fidelity (`-l/-L/-u/-U/-r/-R/-P` etc.),
  - correctness of expiry/lock semantics and date formats.
- For downstream validation, run gettext/manpage build checks on the complete file after combining both chunks.
