# Research: sources/base-system/shadow/man/tr/man1/passwd.1

Source group: `group-004505-a849678e2529`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/man/tr/man1/chage.1`
- **Purpose**: Turkish man page for `chage`; documents password aging/account-expiry controls for a user.
- **Important symbols/config**:
  - Options: `-m` (min days), `-M` (max days), `-d` (last change date), `-E` (account expiry), `-I` (inactive days before lock), `-W` (warn days), `-l` (list aging info).
  - Date forms: days since `1970-01-01` or formatted date (`YYYY-AA-GG` in text).
  - Files: `/etc/shadow` (required), `/etc/passwd`.
- **Dependencies**: Shadow password backend (`/etc/shadow`) and privilege model (root required except `-l` for self-inspection).
- **Integration role**: User lifecycle policy tool; typically complements `passwd` by enforcing rotation/expiry windows rather than changing password content.
- **Risks/quirks**:
  - Incorrect aging values can force immediate password reset or lockout.
  - Explicitly states feature loss if passwords are stored only in `/etc/passwd`.
  - Duplicate section title typo: second “İLGİLİ DOYALAR” actually references related man pages.
- **Study notes**: Good reference for field semantics tied to shadow aging columns; useful when mapping CLI flags to account-state transitions.

### `sources/base-system/shadow/man/tr/man1/chfn.1`
- **Purpose**: Turkish man page for `chfn`; updates GECOS-like personal identity/contact fields shown by `finger`.
- **Important symbols/config**:
  - Options: `-f` full name, `-o` office, `-p` office phone, `-h` home phone, `-u` help, `-v` version.
  - Interactive behavior when fields are omitted; `none` clears a field.
  - Storage target: `/etc/passwd`.
- **Dependencies**: `finger` ecosystem for display; writable passwd account metadata.
- **Integration role**: Account profile metadata editor, not auth-control; sits alongside `passwd/chsh/chage` in user-management toolchain.
- **Risks/quirks**:
  - Data quality/privacy risk: phone/office data in globally readable account metadata on some systems.
  - No deep validation details documented for field format.
- **Study notes**: Primarily historical/legacy utility behavior; useful for understanding classic UNIX GECOS workflows.

### `sources/base-system/shadow/man/tr/man1/login.1`
- **Purpose**: Turkish man page for `login`; describes local/remote session authentication and session environment setup.
- **Important symbols/config**:
  - Options: `-p` preserve environment, `-f` skip second auth (limited), `-h <host>` remote host hint for `utmp/wtmp`.
  - Control files: `/etc/nologin`, `/etc/securetty`, `/etc/usertty`, `.hushlogin`, `/var/log/lastlog`, `/var/spool/mail`, `/etc/passwd`.
  - Mentions root tty restrictions, failed-attempt handling, syslog recording, and env vars (`HOME`, `PATH`, `SHELL`, `TERM`, `MAIL`, `LOGNAME`).
- **Dependencies**: PAM is mentioned as common modern mechanism; also legacy `utmp/wtmp/syslog` session accounting.
- **Integration role**: Entry point for authenticated shell sessions; bridges auth policy, terminal restrictions, accounting, and initial environment construction.
- **Risks/quirks**:
  - Mixture of legacy and modern behavior (`/etc/usertty` notes vs PAM reality).
  - Potentially stale defaults (e.g., `PATH` examples, package provenance).
  - Translation/maintenance inconsistencies (“TEMİNİ” claims e2fsprogs linkage).
- **Study notes**: Valuable for tracing legacy login flow and policy file interactions; cross-check with current PAM stack behavior in modern distros.

### `sources/base-system/shadow/man/tr/man1/passwd.1`
- **Purpose**: Turkish man page for `passwd`; password update/lock/unlock and aging-policy controls.
- **Important symbols/config**:
  - Options: `-k`, `-l`, `-u` (`-f` override note), `-d`, `-n`, `-x`, `-w`, `-i`, `-S`, `--stdin`.
  - PAM-centric operation via service config `/etc/pam.d/passwd`.
  - Example modules: `pam_cracklib.so`, `pam_unix.so use_authtok`.
- **Dependencies**: Linux-PAM stack; module paths (`/usr/lib/security` vs `/lib/security`) reflect era-specific filesystem layouts.
- **Integration role**: Core credential mutation command; enforces policy indirectly through PAM modules and shadow fields.
- **Risks/quirks**:
  - `-d`/unlock behavior can create weak or passwordless access if misused by root.
  - Doc typo: “passdw” appears instead of `passwd`.
  - Guidance section is policy/advice heavy; some security recommendations are timeless but wording is dated.
- **Study notes**: Strong source for PAM coupling and admin-facing password lifecycle flags; useful baseline when auditing account-hardening defaults.

### `sources/base-system/shadow/man/tr/man1/su.1`
- **Purpose**: Turkish man page for `su`; switch effective user/group and launch shell/command as target user.
- **Important symbols/config**:
  - Options: `-`/`-l` login shell, `-c` command, `-f` fast mode, `-m`/`-p` preserve environment, `-s` custom shell if allowed by `/etc/shells`.
  - Default target is `root` if user omitted.
- **Dependencies**: Shell availability policy via `/etc/shells`; underlying auth/account system implied but not detailed here.
- **Integration role**: Privilege/context transition utility for intra-session identity changes; complements `login` (session start) and `passwd/chage` (credential policy).
- **Risks/quirks**:
  - Environment preservation (`-m/-p`) can leak unsafe variables across privilege boundaries.
  - Typo in option long name: `--commmand` (extra `m`) in text.
  - Document appears from older GNU `sh-utils`, not modern `util-linux su` behavior.
- **Study notes**: Useful for historical semantics and option intent; verify against current implementation docs before operational use.

