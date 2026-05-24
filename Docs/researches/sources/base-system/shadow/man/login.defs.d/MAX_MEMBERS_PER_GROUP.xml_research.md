# Research: sources/base-system/shadow/man/login.defs.d/MAX_MEMBERS_PER_GROUP.xml

Source group: `group-004495-dca97534e2c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### BCRYPT_MIN_ROUNDS.xml
- **Purpose:** Documents bcrypt work-factor controls for password hash generation defaults.
- **Important symbols/config:** `BCRYPT_MIN_ROUNDS`, `BCRYPT_MAX_ROUNDS`; valid range `4..31`; if one is set, it is used; if min > max, higher value wins.
- **Dependencies:** Effective when `ENCRYPT_METHOD=BCRYPT`; PAM note says user-password hashing may be controlled elsewhere.
- **Integration role:** `login.defs` policy knob for shadow tools when CLI rounds are omitted.
- **Risks/study notes:** Higher rounds improve brute-force resistance but raise auth CPU cost; keep in sync with PAM stack.

### CHFN_AUTH.xml
- **Purpose:** Controls whether `chfn` requires authentication before profile-field edits.
- **Important symbols/config:** `CHFN_AUTH` (`yes` => auth required except superuser).
- **Dependencies:** `condition="no_pam"`; only relevant in non-PAM flow.
- **Integration role:** Local hardening switch for user self-service account metadata edits.
- **Risks/study notes:** If disabled, lower friction but weaker protection against unattended terminal misuse.

### CHFN_RESTRICT.xml
- **Purpose:** Limits which GECOS subfields regular users may edit via `chfn`.
- **Important symbols/config:** `CHFN_RESTRICT` letters: `f` full name, `r` room, `w` work phone, `h` home phone; `yes`=`rwh`, `no`=`frwh`.
- **Dependencies:** Operates with `/etc/passwd` GECOS handling and `chfn` SUID model.
- **Integration role:** Fine-grained policy for account metadata mutability.
- **Risks/study notes:** “Not specified” means only superuser can edit; docs recommend strongest restriction by not shipping `chfn` SUID.

### CHSH_AUTH.xml
- **Purpose:** Controls whether `chsh` requires auth for shell changes.
- **Important symbols/config:** `CHSH_AUTH` (`yes` => prompt auth unless superuser).
- **Dependencies:** `condition="no_pam"`.
- **Integration role:** Authentication gate around login-shell changes.
- **Risks/study notes:** With PAM systems this knob may be irrelevant; ensure policy lives in PAM where applicable.

### CONSOLE.xml
- **Purpose:** Restricts root login devices.
- **Important symbols/config:** `CONSOLE` can be file path (devices per line) or `:`-delimited device list, without `/dev/`.
- **Dependencies:** `condition="no_pam"`.
- **Integration role:** Legacy terminal access control for root in login program.
- **Risks/study notes:** If unset, root allowed on any device; mis-specified list can lock out intended maintenance path.

### CONSOLE_GROUPS.xml
- **Purpose:** Adds supplementary groups for users logging in on console.
- **Important symbols/config:** `CONSOLE_GROUPS` list.
- **Dependencies:** `condition="no_pam"` and console detection via `CONSOLE`.
- **Integration role:** Privilege elevation-by-context at local console login.
- **Risks/study notes:** Explicit warning: users may retain durable access to those groups beyond console session.

### CREATE_HOME.xml
- **Purpose:** Sets default behavior for creating home directories for new users.
- **Important symbols/config:** `CREATE_HOME` boolean.
- **Dependencies:** Applies to `useradd`-like account creation; excluded for system users; CLI can override.
- **Integration role:** Baseline account provisioning policy.
- **Risks/study notes:** Inconsistent defaults can produce accounts without writable homes or unexpected filesystem growth.

### DEFAULT_HOME.xml
- **Purpose:** Decides login behavior when `cd $HOME` fails.
- **Important symbols/config:** `DEFAULT_HOME`; default `no`; `yes` falls back to `/`.
- **Dependencies:** Login runtime behavior.
- **Integration role:** Fallback path for broken/missing home directories.
- **Risks/study notes:** Allowing `/` login may mask account provisioning errors and broaden accidental write scope.

### ENCRYPT_METHOD.xml
- **Purpose:** Chooses default password hash algorithm for shadow tooling.
- **Important symbols/config:** `ENCRYPT_METHOD` values include `DES`, `MD5`, `SHA256`, `SHA512`, optionally `BCRYPT`, `YESCRYPT`; docs warn against new DES/MD5.
- **Dependencies:** Crypt backend support; PAM note limits effect mainly to group passwords on PAM systems.
- **Integration role:** Core crypt-policy default in `login.defs`.
- **Risks/study notes:** Security posture heavily depends on this; ensure PAM and `login.defs` are aligned.

### ENVIRON_FILE.xml
- **Purpose:** Loads login environment variables from file.
- **Important symbols/config:** `ENVIRON_FILE`; format `name=value`; `#` comments ignored.
- **Dependencies:** `condition="no_pam"`; file must exist and be readable.
- **Integration role:** Centralized env injection for login sessions.
- **Risks/study notes:** Misconfigured env file can affect all sessions and tool behavior.

### ENV_HZ.xml
- **Purpose:** Sets `HZ` environment variable at login.
- **Important symbols/config:** `ENV_HZ` expects value like `HZ=100`.
- **Dependencies:** `condition="no_pam"`.
- **Integration role:** Legacy environment tuning.
- **Risks/study notes:** Contains TODO noting parser may set arbitrary variable; potential policy bypass if interpreted broadly.

### ENV_PATH.xml
- **Purpose:** Defines default `PATH` for regular user logins.
- **Important symbols/config:** `ENV_PATH`; colon-separated paths; optional `PATH=` prefix; default `/bin:/usr/bin`.
- **Dependencies:** Login/session initialization.
- **Integration role:** Command-resolution baseline for non-root shells.
- **Risks/study notes:** Weak `PATH` hygiene can enable command hijacking or missing admin tooling.

### ENV_SUPATH.xml
- **Purpose:** Defines default `PATH` for superuser logins.
- **Important symbols/config:** `ENV_SUPATH`; optional `PATH=` prefix; default `/sbin:/bin:/usr/sbin:/usr/bin`.
- **Dependencies:** Root login/session setup.
- **Integration role:** Root command-resolution policy.
- **Risks/study notes:** Missing `sbin` paths can break admin workflows; extra unsafe paths are high risk.

### ENV_TZ.xml
- **Purpose:** Sets `TZ` at login.
- **Important symbols/config:** `ENV_TZ` can be `TZ=...` or path to timezone file; fallback `TZ=CST6CDT` if path unreadable.
- **Dependencies:** `condition="no_pam"`.
- **Integration role:** Session time-zone defaults for login.
- **Risks/study notes:** Fallback is legacy US-centric; may cause inconsistent timestamps if misconfigured.

### ERASECHAR.xml
- **Purpose:** Configures terminal erase character for login TTY.
- **Important symbols/config:** `ERASECHAR`; supports decimal/octal (`0` prefix)/hex (`0x`); examples `010`, `0177`.
- **Dependencies:** TTY line discipline interaction.
- **Integration role:** Usability compatibility for interactive login prompts.
- **Risks/study notes:** Wrong value degrades input editing and can confuse password entry UX.

### FAILLOG_ENAB.xml
- **Purpose:** Enables faillog tracking display.
- **Important symbols/config:** `FAILLOG_ENAB` boolean; `/var/log/faillog`.
- **Dependencies:** `condition="no_pam"`.
- **Integration role:** Failed-login telemetry and user feedback.
- **Risks/study notes:** Disabled setting reduces forensic visibility.

### FAIL_DELAY.xml
- **Purpose:** Adds delay after failed login attempts.
- **Important symbols/config:** `FAIL_DELAY` seconds.
- **Dependencies:** Login auth loop.
- **Integration role:** Basic brute-force throttling.
- **Risks/study notes:** Too low weakens defense; too high can harm UX/support load.

### FAKE_SHELL.xml
- **Purpose:** Forces `login` to run a configured shell instead of user’s passwd shell.
- **Important symbols/config:** `FAKE_SHELL` path/string.
- **Dependencies:** Login execution path and `/etc/passwd`.
- **Integration role:** Override hook for restricted/managed session launch.
- **Risks/study notes:** Misuse can silently subvert expected shell policy.

### FTMP_FILE.xml
- **Purpose:** Logs login failures in utmp format to custom file.
- **Important symbols/config:** `FTMP_FILE`.
- **Dependencies:** `condition="no_pam"`.
- **Integration role:** Alternate/extra failure audit sink.
- **Risks/study notes:** File integrity/permissions become security-critical.

### GID_MAX.xml
- **Purpose:** Defines regular group ID allocation range.
- **Important symbols/config:** `GID_MIN`, `GID_MAX` (defaults `1000..60000`).
- **Dependencies:** Used by `groupadd`, `useradd`, `newusers`.
- **Integration role:** Namespace partitioning between regular/system groups.
- **Risks/study notes:** Overlap with system ranges causes ownership ambiguity.

### HMAC_CRYPTO_ALGO.xml
- **Purpose:** Selects HMAC algorithm for `pam_timestamp` keyed-hash operations.
- **Important symbols/config:** `HMAC_CRYPTO_ALGO`; references `hmac(3)` for valid algorithms.
- **Dependencies:** `condition="no_pam"` tag is notable even though text references PAM module.
- **Integration role:** Crypto-policy pin for timestamp auth feature.
- **Risks/study notes:** Invalid/weak algorithm choice can break or weaken timestamp-based auth semantics.

### HOME_MODE.xml
- **Purpose:** Sets mode for newly created home directories.
- **Important symbols/config:** `HOME_MODE`; fallback uses `UMASK` if unset.
- **Dependencies:** Used by `useradd` and `newusers`.
- **Integration role:** Filesystem permission baseline for user homes.
- **Risks/study notes:** Overly permissive mode leaks user data; too restrictive breaks tooling.

### HUSHLOGIN_FILE.xml
- **Purpose:** Controls suppression of login “chatter” output.
- **Important symbols/config:** `HUSHLOGIN_FILE`; absolute path mode checks entries by username/shell; relative mode checks presence in home.
- **Dependencies:** Login banner/status display path.
- **Integration role:** UX/privacy noise control at login.
- **Risks/study notes:** Can hide useful security/account notices if overused.

### ISSUE_FILE.xml
- **Purpose:** Configures pre-login banner file.
- **Important symbols/config:** `ISSUE_FILE`.
- **Dependencies:** `condition="no_pam"`.
- **Integration role:** Legal notice / host-identification messaging before prompt.
- **Risks/study notes:** Wrong content may expose unnecessary system details.

### KILLCHAR.xml
- **Purpose:** Configures terminal line-kill character.
- **Important symbols/config:** `KILLCHAR`; octal/hex prefixes supported; example `025` (`Ctrl+U`).
- **Dependencies:** TTY behavior during login input.
- **Integration role:** Input editing ergonomics.
- **Risks/study notes:** Nonstandard values reduce operator usability.

### LASTLOG_ENAB.xml
- **Purpose:** Enables last-login timestamp logging/display.
- **Important symbols/config:** `LASTLOG_ENAB`; `/var/log/lastlog`.
- **Dependencies:** `condition="no_pam"`.
- **Integration role:** Account activity auditing and user-facing “last login” info.
- **Risks/study notes:** Disabled tracking reduces incident-response signal.

### LASTLOG_UID_MAX.xml
- **Purpose:** Caps UID for which lastlog entries are written.
- **Important symbols/config:** `LASTLOG_UID_MAX`; absent means no UID cap.
- **Dependencies:** lastlog file behavior with high UIDs.
- **Integration role:** Sparse-file growth control for environments with large remote UID spaces.
- **Risks/study notes:** Too low skips auditing for legitimate local users.

### LOGIN_RETRIES.xml
- **Purpose:** Sets max password retries during login.
- **Important symbols/config:** `LOGIN_RETRIES`.
- **Dependencies:** PAM may override (noted fallback if auth module lacks maxtries enforcement).
- **Integration role:** Lockdown behavior in auth loop.
- **Risks/study notes:** Drift from PAM settings can create false expectations.

### LOGIN_STRING.xml
- **Purpose:** Customizes password prompt string.
- **Important symbols/config:** `LOGIN_STRING`; `%s` replaced with username; disables translation when set.
- **Dependencies:** `condition="no_pam"`.
- **Integration role:** Prompt branding/localization control.
- **Risks/study notes:** Non-localized or confusing prompts can increase user error.

### LOGIN_TIMEOUT.xml
- **Purpose:** Maximum allowed time to complete login.
- **Important symbols/config:** `LOGIN_TIMEOUT` seconds.
- **Dependencies:** Login interaction timer.
- **Integration role:** Session initiation hardening vs abandoned prompts.
- **Risks/study notes:** Too short impacts slow links/assistive use; too long leaves attack window.

### LOG_OK_LOGINS.xml
- **Purpose:** Enables logging of successful logins.
- **Important symbols/config:** `LOG_OK_LOGINS` boolean.
- **Dependencies:** Auth logging pipeline.
- **Integration role:** Complements failure logs for full auth trail.
- **Risks/study notes:** More logs aid forensics but increase log volume/privacy exposure.

### LOG_UNKFAIL_ENAB.xml
- **Purpose:** Controls logging/display of unknown usernames on failed logins.
- **Important symbols/config:** `LOG_UNKFAIL_ENAB` boolean.
- **Dependencies:** Failure logging path.
- **Integration role:** Troubleshooting signal for typo vs attack attempts.
- **Risks/study notes:** Doc warns users may type password as username, leaking secrets into logs.

### MAIL_CHECK_ENAB.xml
- **Purpose:** Enables mailbox status check/message on login.
- **Important symbols/config:** `MAIL_CHECK_ENAB` boolean.
- **Dependencies:** `condition="no_pam"`; interacts with shell startup checks.
- **Integration role:** Legacy login UX integration with local mail spool.
- **Risks/study notes:** Redundant checks add overhead/noise.

### MAIL_DIR.xml
- **Purpose:** Defines mail spool base and related account-mail operations; also documents `MAIL_FILE`.
- **Important symbols/config:** `MAIL_DIR`, `MAIL_FILE`; `CREATE_MAIL_SPOOL` in `/etc/default/useradd` affects creation.
- **Dependencies:** Used by `useradd`, `usermod`, `userdel`; `MAIL_CHECK_ENAB` also ties into `MAIL` env var.
- **Integration role:** Mailbox lifecycle during user create/rename/delete.
- **Risks/study notes:** Includes FIXME that `MAIL_FILE` is not used in `useradd`; potential doc/implementation mismatch.

### MAX_MEMBERS_PER_GROUP.xml
- **Purpose:** Controls split-group behavior when `/etc/group` line grows large.
- **Important symbols/config:** `MAX_MEMBERS_PER_GROUP`; `0` = unlimited; suggested `25` for strict length control.
- **Dependencies:** Group-file parsing compatibility across tools/NIS constraints.
- **Integration role:** Data-format interoperability knob.
- **Risks/study notes:** Explicit warning that split groups are not universally supported, including parts of shadow toolset.

### MOTD_FILE.xml
- **Purpose:** Configures message-of-the-day files shown at login.
- **Important symbols/config:** `MOTD_FILE`; `:`-delimited file list.
- **Dependencies:** `condition="no_pam"`.
- **Integration role:** Login-time informational messaging.
- **Risks/study notes:** Excessive/slow file list can degrade login experience.

### NOLOGINS_FILE.xml
- **Purpose:** Defines lockout trigger file for non-root logins.
- **Important symbols/config:** `NOLOGINS_FILE`; file contents provide explanatory message.
- **Dependencies:** `condition="no_pam"`.
- **Integration role:** Maintenance-mode control for interactive logins.
- **Risks/study notes:** Misplaced stale file can cause accidental user lockout.

### NONEXISTENT.xml
- **Purpose:** Marks intentional non-existent homes for system accounts.
- **Important symbols/config:** `NONEXISTENT` string token used in `/etc/passwd`.
- **Dependencies:** `pwck` validation behavior.
- **Integration role:** Reduces false-positive account integrity warnings.
- **Risks/study notes:** Must be used intentionally; can hide real provisioning errors if overapplied.

### OBSCURE_CHECKS_ENAB.xml
- **Purpose:** Enables additional password-quality checks on change.
- **Important symbols/config:** `OBSCURE_CHECKS_ENAB` boolean.
- **Dependencies:** `condition="no_pam"`.
- **Integration role:** Password policy enforcement in non-PAM path.
- **Risks/study notes:** In PAM-heavy setups, effective policy likely elsewhere.

### PASS_ALWAYS_WARN.xml
- **Purpose:** Makes root receive weak-password warnings while still permitting change.
- **Important symbols/config:** `PASS_ALWAYS_WARN` boolean.
- **Dependencies:** `condition="no_pam"`.
- **Integration role:** Soft guardrail for privileged password operations.
- **Risks/study notes:** Warning-only behavior does not enforce strength.

### PASS_CHANGE_TRIES.xml
- **Purpose:** Limits retries during password change when candidate is rejected as weak.
- **Important symbols/config:** `PASS_CHANGE_TRIES` number.
- **Dependencies:** `condition="no_pam"`.
- **Integration role:** Bounds interactive password-change attempts.
- **Risks/study notes:** Low values may frustrate users; high values reduce friction for weak-password guessing attempts.

### PASS_MAX_DAYS.xml
- **Purpose:** Sets max password age before forced change.
- **Important symbols/config:** `PASS_MAX_DAYS`; unspecified implies `-1` (disabled restriction).
- **Dependencies:** Password aging subsystem.
- **Integration role:** Core credential rotation policy.
- **Risks/study notes:** Disabled or very high value can violate rotation requirements.

### PASS_MAX_LEN.xml
- **Purpose:** Documents legacy crypt-character significance limits (`PASS_MAX_LEN` / `PASS_MIN_LEN`).
- **Important symbols/config:** `PASS_MAX_LEN` default `8`; only relevant to DES and with `OBSCURE_CHECKS_ENAB=yes`.
- **Dependencies:** DES `crypt()` semantics; user-password generation path.
- **Integration role:** Historic password validation behavior.
- **Risks/study notes:** Mostly obsolete outside DES; relying on it for modern hashes is a policy mistake.

### PASS_MIN_DAYS.xml
- **Purpose:** Sets minimum interval between password changes.
- **Important symbols/config:** `PASS_MIN_DAYS`; unspecified defaults `0`.
- **Dependencies:** Password aging checks.
- **Integration role:** Prevents immediate repeated changes (e.g., history bypass patterns).
- **Risks/study notes:** Too high blocks urgent recovery after compromise.

### PASS_WARN_AGE.xml
- **Purpose:** Controls warning lead time before password expiration.
- **Important symbols/config:** `PASS_WARN_AGE`; `0` warn day-of, `-1` no warning, unspecified = none.
- **Dependencies:** Password aging warning logic.
- **Integration role:** User notification for credential expiry.
- **Risks/study notes:** No warning increases lockout/helpdesk incidents.

### PORTTIME_CHECKS_ENAB.xml
- **Purpose:** Enables login time restrictions from `/etc/porttime`.
- **Important symbols/config:** `PORTTIME_CHECKS_ENAB` boolean.
- **Dependencies:** `condition="no_pam"` and presence/format of `/etc/porttime`.
- **Integration role:** Temporal access control in legacy login flow.
- **Risks/study notes:** Complex schedules can cause accidental denial and operational confusion.

### QUOTAS_ENAB.xml
- **Purpose:** Enables resource limits and selected per-user tunables from `/etc/limits` and GECOS.
- **Important symbols/config:** `QUOTAS_ENAB` boolean.
- **Dependencies:** `condition="no_pam"`; integrates with limits/ulimit/niceness handling.
- **Integration role:** Session resource-governance hook.
- **Risks/study notes:** Parsing policy from GECOS is fragile and potentially surprising.

### SHA_CRYPT_MIN_ROUNDS.xml
- **Purpose:** Sets SHA256/SHA512 default rounds when not explicitly provided.
- **Important symbols/config:** `SHA_CRYPT_MIN_ROUNDS`, `SHA_CRYPT_MAX_ROUNDS`; valid `1000..999999999`; libc default `5000` called too low in docs.
- **Dependencies:** Active when `ENCRYPT_METHOD` is SHA-based; PAM note limits scope for user passwords.
- **Integration role:** Hash-cost hardening for SHA crypt schemes.
- **Risks/study notes:** High rounds increase security and CPU; conflicting min/max resolves to higher value.

### SUB_GID_COUNT.xml
- **Purpose:** Defines subordinate GID allocation policy, including deterministic and unsafe wrap modes.
- **Important symbols/config:** `SUB_GID_MIN/MAX/COUNT`; `SUB_GID_DETERMINISTIC`; `UNSAFE_SUB_GID_DETERMINISTIC_WRAP`; deterministic formula uses `UID_MIN`.
- **Dependencies:** `condition="subids"`; requires `/etc/subuid` existence per text for allocation flow; tools: `useradd`, `newusers`, `usermod`.
- **Integration role:** Container/user-namespace ID mapping governance.
- **Risks/study notes:** Strong warnings on overlap/conflict when mixing allocation methods or enabling wrap mode; capacity planning formula provided and should be validated for fleet size.

### SUB_GID_STORE_BY_UID.xml
- **Purpose:** Chooses key format for `/etc/subgid` entries.
- **Important symbols/config:** `SUB_GID_STORE_BY_UID` (`yes` => store numeric UID, default `no` username).
- **Dependencies:** `condition="subids"`.
- **Integration role:** Impacts identity mapping stability across renames/federated naming differences.
- **Risks/study notes:** Switching representation mid-deployment may require migration tooling/compat checks.

### SUB_UID_COUNT.xml
- **Purpose:** Defines subordinate UID allocation policy, deterministic mode, and unsafe wrap toggle.
- **Important symbols/config:** `SUB_UID_MIN/MAX/COUNT`; `SUB_UID_DETERMINISTIC`; `UNSAFE_SUB_UID_DETERMINISTIC_WRAP`; deterministic formula and capacity examples included.
- **Dependencies:** `condition="subids"`; `/etc/subuid`; tools `useradd`, `newusers`, `usermod`.
- **Integration role:** Core for rootless/container namespace UID assignment.
- **Risks/study notes:** Same critical overlap/privilege-escalation warnings as GID counterpart; avoid mixing deterministic and linear allocation.

### SUB_UID_STORE_BY_UID.xml
- **Purpose:** Chooses whether `/etc/subuid` entries are stored by numeric UID vs username.
- **Important symbols/config:** `SUB_UID_STORE_BY_UID` (`yes` numeric UID, default `no`).
- **Dependencies:** `condition="subids"`.
- **Integration role:** Affects portability of subordinate-ID records across naming changes.
- **Risks/study notes:** Representation changes can break assumptions in external parsers/scripts.

### SULOG_FILE.xml
- **Purpose:** Configures file logging sink for all `su` activity.
- **Important symbols/config:** `SULOG_FILE`.
- **Dependencies:** `su` logging implementation.
- **Integration role:** Audit trail for privilege transition attempts.
- **Risks/study notes:** Ensure secure permissions/rotation; sensitive auth metadata may be present.

### SU_NAME.xml
- **Purpose:** Sets displayed command name for `su -` sessions (process title style).
- **Important symbols/config:** `SU_NAME` (e.g., `-su` vs shell name).
- **Dependencies:** `su` process naming behavior and `ps` display.
- **Integration role:** Cosmetic/operational clarity for process inspection.
- **Risks/study notes:** Mostly observability semantics; low direct security impact.

### SU_WHEEL_ONLY.xml
- **Purpose:** Restricts `su` to uid 0 accounts to members of first gid-0 group.
- **Important symbols/config:** `SU_WHEEL_ONLY`; if target group missing/empty, nobody can `su` to uid 0.
- **Dependencies:** `condition="no_pam"`; `/etc/group` structure.
- **Integration role:** Access-control gate for root elevation in non-PAM path.
- **Risks/study notes:** Misconfigured gid-0 group can cause total root-elevation lockout.

### SYSLOG_SG_ENAB.xml
- **Purpose:** Enables syslog logging of `sg` activity.
- **Important symbols/config:** `SYSLOG_SG_ENAB` boolean.
- **Dependencies:** Syslog facility and `sg` instrumentation.
- **Integration role:** Group-switch auditing.
- **Risks/study notes:** Disabled logging loses traceability of privilege-context changes.

### SYSLOG_SU_ENAB.xml
- **Purpose:** Enables syslog logging of `su` activity in addition to `sulog`.
- **Important symbols/config:** `SYSLOG_SU_ENAB` boolean.
- **Dependencies:** `su` logging plus syslog backend.
- **Integration role:** Dual-channel auditing for privilege escalation commands.
- **Risks/study notes:** Inconsistent file/syslog retention can fragment incident timelines.

### SYS_GID_MAX.xml
- **Purpose:** Defines system-group allocation range.
- **Important symbols/config:** `SYS_GID_MIN/MAX`; defaults `101..(GID_MIN-1)`.
- **Dependencies:** `useradd`, `groupadd`, `newusers`, and `GID_MIN`.
- **Integration role:** Separates system vs regular group namespaces.
- **Risks/study notes:** Range overlap with regular GIDs complicates ownership semantics.

### SYS_UID_MAX.xml
- **Purpose:** Defines system-user allocation range.
- **Important symbols/config:** `SYS_UID_MIN/MAX`; defaults `101..(UID_MIN-1)`.
- **Dependencies:** `useradd`, `newusers`, and `UID_MIN`.
- **Integration role:** Namespace partition for service accounts.
- **Risks/study notes:** Misaligned boundaries can collide with human user IDs.

### TCB_AUTH_GROUP.xml
- **Purpose:** Sets group ownership behavior for newly created TCB shadow files.
- **Important symbols/config:** `TCB_AUTH_GROUP` (`yes` => group owned by `auth`).
- **Dependencies:** `condition="tcb"` and TCB shadowing scheme.
- **Integration role:** Fine-grained permission model within TCB deployments.
- **Risks/study notes:** Requires correct `auth` group provisioning and ACL expectations.

### TCB_SYMLINKS.xml
- **Purpose:** Enables UID-based computed TCB directory layout with symlink strategy.
- **Important symbols/config:** `TCB_SYMLINKS` and documented UID-tier algorithm (`<1000`, `<1000000`, otherwise multi-level).
- **Dependencies:** `condition="tcb"`; filesystem/symlink handling.
- **Integration role:** Scalability layout for large UID spaces in TCB.
- **Risks/study notes:** Complexity raises risk of path/symlink management errors during account operations.

### TTYGROUP.xml
- **Purpose:** Sets login TTY group ownership and permissions.
- **Important symbols/config:** `TTYGROUP`, `TTYPERM` (default permission `0600` when unspecified); supports group name or numeric GID.
- **Dependencies:** Login TTY setup and optional setgid `write` tooling.
- **Integration role:** Terminal device security and inter-user messaging model.
- **Risks/study notes:** `0620` patterns require careful group design; over-permissive tty modes leak keystroke/output privacy.

### TTYTYPE_FILE.xml
- **Purpose:** Maps tty lines to `TERM` values from file.
- **Important symbols/config:** `TTYTYPE_FILE`; line format like `vt100 tty01`.
- **Dependencies:** Login terminal initialization and file correctness.
- **Integration role:** Terminal capability compatibility for legacy tty setups.
- **Risks/study notes:** Wrong mapping breaks terminal behavior/app rendering.

### UID_MAX.xml
- **Purpose:** Defines regular user ID allocation range.
- **Important symbols/config:** `UID_MIN`, `UID_MAX` (defaults `1000..60000`).
- **Dependencies:** `useradd`, `newusers`; interacts with system UID range and deterministic subid formulas.
- **Integration role:** Primary human-account namespace policy.
- **Risks/study notes:** Changing `UID_MIN` has downstream impact on deterministic `SUB_UID/GID_*` calculations.

### ULIMIT.xml
- **Purpose:** Sets default `ulimit` value in login flow.
- **Important symbols/config:** `ULIMIT`.
- **Dependencies:** `condition="no_pam"`.
- **Integration role:** Baseline process resource cap for sessions.
- **Risks/study notes:** Too restrictive breaks workloads; too permissive weakens multi-user isolation.

### UMASK.xml
- **Purpose:** Sets default file creation mask and contributes to home directory mode calculation.
- **Important symbols/config:** `UMASK`; default `022`; interacts with `HOME_MODE`.
- **Dependencies:** `useradd`, `newusers`, `login` (no_pam), and `pam_umask` (pam condition).
- **Integration role:** Fundamental permission-default policy across accounts.
- **Risks/study notes:** Security-sensitive baseline; inconsistent PAM/login handling can create surprising effective umasks.

### USERDEL_CMD.xml
- **Purpose:** Defines hook command run on user deletion for cleanup tasks.
- **Important symbols/config:** `USERDEL_CMD`; user name passed as arg1; return code ignored.
- **Dependencies:** External script tools (`crontab`, `find`, `lprm`, etc.) and userdel lifecycle.
- **Integration role:** Extensibility point for site-specific deprovisioning cleanup.
- **Risks/study notes:** Ignored exit status can hide cleanup failures; hook scripts need robust idempotent error handling.

### USERGROUPS_ENAB.xml
- **Purpose:** Controls user-private-group behavior and related user/group lifecycle semantics.
- **Important symbols/config:** `USERGROUPS_ENAB`; non-PAM note on umask group-bit mirroring; useradd/userdel group create/remove behavior.
- **Dependencies:** Account/group management commands; optional non-PAM umask logic.
- **Integration role:** Core convention switch (UPG model).
- **Risks/study notes:** Disabling/enabling midstream changes expectations for permissions and group cleanup.

### USE_TCB.xml
- **Purpose:** Enables TCB password shadowing scheme.
- **Important symbols/config:** `USE_TCB` boolean.
- **Dependencies:** `condition="tcb"` and `tcb(5)` environment.
- **Integration role:** Major auth-storage architecture toggle.
- **Risks/study notes:** Switching schemes is high-impact and requires complete operational compatibility validation.

### YESCRYPT_COST_FACTOR.xml
- **Purpose:** Sets default yescrypt cost when unspecified.
- **Important symbols/config:** `YESCRYPT_COST_FACTOR`; valid range `1..11`.
- **Dependencies:** `condition="yescrypt"` and `ENCRYPT_METHOD=YESCRYPT`; PAM note limits user-password impact.
- **Integration role:** Modern password hash cost tuning.
- **Risks/study notes:** Higher factor improves resistance but increases authentication CPU latency; align with PAM policy.

