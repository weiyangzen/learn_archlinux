# Research: sources/base-system/util-linux/login-utils/lslogins.1.adoc

Source group: `group-009274-26507309a6bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/login-utils/Makemodule.am`
- **Purpose:** Automake wiring for all `login-utils` binaries, manpages, tests, install hooks, and feature-gated sources/libs.
- **Important symbols/config:** `BUILD_*` toggles (`BUILD_LOGIN`, `BUILD_SU`, `BUILD_CHFN_CHSH`, etc.), optional feature flags (`HAVE_SELINUX`, `HAVE_PTY`, `HAVE_LIBCRYPT`, `HAVE_SYSTEMD`, `CHFN_CHSH_PASSWORD`), and install hooks for symlinks (`lastb`, `vigr`) and setuid/chown on `su`.
- **Dependencies:** Links core binaries to `libcommon.la` plus optional PAM, SELinux, audit, libuser, systemd, realtime, util, crypt.
- **Integration role:** Central legacy build manifest for autotools path; controls what codepaths are compiled and which docs/tests are shipped.
- **Risks:** Security-sensitive packaging behavior here (`su` ownership/mode); wrong flags can silently drop authentication/SELinux/libuser behavior.
- **Study notes:** Compare this with `meson.build` to detect feature drift between build systems.

### FILE: `sources/base-system/util-linux/login-utils/auth.c`
- **Purpose:** Shared PAM authentication routine used by `chfn`/`chsh` when password verification is enabled.
- **Important symbols/config:** `auth_pam(service_name, uid, username)`, helper `pam_fail_check()`, conditional conversation function (`misc_conv` vs `openpam_ttyconv`), skips auth when `uid==0`.
- **Dependencies:** `<security/pam_appl.h>`, optional PAM misc/OpenPAM headers, util-linux `warnx`/`FALSE`/`TRUE`.
- **Integration role:** Small reusable auth gate called before account modifications.
- **Risks:** Root bypass is intentional but security-critical; failures call `pam_end()` immediately, so caller must handle only boolean outcome.
- **Study notes:** Track which callers compile this in via `CHFN_CHSH_PASSWORD`.

### FILE: `sources/base-system/util-linux/login-utils/auth.h`
- **Purpose:** Public declaration for shared PAM auth helper.
- **Important symbols/config:** `auth_pam(const char *service_name, uid_t uid, const char *username)`.
- **Dependencies:** `sys/types.h`.
- **Integration role:** Included by `chfn.c`, `chsh.c`, and `libuser.c` paths.
- **Risks:** None by itself; behavior risk is in caller assumptions about return semantics.
- **Study notes:** Return type is `int` with util-linux boolean conventions, not `pam` error codes.

### FILE: `sources/base-system/util-linux/login-utils/ch-common.c`
- **Purpose:** Shared validation utility for `chfn`/`chsh`.
- **Important symbols/config:** `illegal_passwd_chars()` rejects `",:=\"\n"` and control chars.
- **Dependencies:** C string/ctype + util-linux headers.
- **Integration role:** Common input sanitizer for fields persisted to passwd/gecos/shell contexts.
- **Risks:** Uses `iscntrl(str[i])` without unsigned cast; locale/signed-char edge cases are possible.
- **Study notes:** Central check used before writes via `setpwnam`/libuser.

### FILE: `sources/base-system/util-linux/login-utils/ch-common.h`
- **Purpose:** Header for shared `chfn/chsh` validators.
- **Important symbols/config:** `illegal_passwd_chars(const char *str)`.
- **Dependencies:** None beyond standard inclusion.
- **Integration role:** Shared contract across `chfn.c` and `chsh.c`.
- **Risks:** None standalone.
- **Study notes:** Keep synced with any future additional field validators.

### FILE: `sources/base-system/util-linux/login-utils/chfn.1.adoc`
- **Purpose:** Manpage for `chfn` behavior, options, and `CHFN_RESTRICT` policy.
- **Important symbols/config:** Documents `-f/-o/-p/-h`, interactive mode, and login.defs `CHFN_RESTRICT` semantics.
- **Dependencies:** AsciiDoc manpage includes common footer/bugreport snippets.
- **Integration role:** User-facing contract for code in `chfn.c`.
- **Risks:** If implementation diverges from documented restrict behavior, admin policy expectations break.
- **Study notes:** Explicitly notes short `-V` change in v2.39 and deprecated `-v`.

### FILE: `sources/base-system/util-linux/login-utils/chfn.c`
- **Purpose:** Implements finger/gecos field updates with policy checks, optional PAM/libuser/SELinux paths.
- **Important symbols/config:** `struct chfn_control`, `get_login_defs()` for `CHFN_RESTRICT`, `parse_argv_basic()` early help/version pass, `ask_info()`, `save_new_data()`.
- **Dependencies:** passwd APIs, util-linux helpers (`logindefs`, `setpwnam`, `pwdutils`, `xalloc`), optional libuser, SELinux, PAM auth helper.
- **Integration role:** Main mutable account-metadata editor; delegates storage to libuser or direct passwd rewrite.
- **Risks:** Security-sensitive path around uid/privilege checks, SELinux fscreate context, and passwd file writes; interactive input normalization affects stored identity data.
- **Study notes:** Two-pass CLI parse is deliberate so help/version bypass restriction errors.

### FILE: `sources/base-system/util-linux/login-utils/chsh.1.adoc`
- **Purpose:** Manpage for login shell changes and shell validity policy.
- **Important symbols/config:** `-s`, `-l`, help/version option history, `/etc/shells` policy notes.
- **Dependencies:** AsciiDoc includes common snippets.
- **Integration role:** Specifies expected behavior for checks in `chsh.c`.
- **Risks:** Mismatch between compile-time `ONLY_LISTED_SHELLS` behavior and docs can confuse admins.
- **Study notes:** Clarifies root warning vs hard deny policy variants.

### FILE: `sources/base-system/util-linux/login-utils/chsh.c`
- **Purpose:** Changes user login shell with checks for ownership, allowed shells, optional PAM/libuser/SELinux paths.
- **Important symbols/config:** `check_shell()`, `parse_argv()`, old-shell validation against `/etc/shells`, optional `auth_pam("chsh", ...)`.
- **Dependencies:** passwd/group APIs, util-linux `shells.h`, `setpwnam`, optional libuser + SELinux.
- **Integration role:** Sister tool to `chfn`; writes shell field via backend selected at build time.
- **Risks:** Privilege/identity checks are critical; shell validation policy compile-time dependent; non-local account behavior differs with/without libuser.
- **Study notes:** Refuses non-root users whose current shell is not known, preventing bypass via restricted accounts.

### FILE: `sources/base-system/util-linux/login-utils/islocal.c`
- **Purpose:** Determines whether a username exists in local `/etc/passwd` (not remote NSS sources).
- **Important symbols/config:** `is_local_in_file()` character-stream parser, `is_local()` wrapper using `_PATH_PASSWD`, `TEST_PROGRAM` harness.
- **Dependencies:** stdio + util-linux path/nls/close helpers.
- **Integration role:** Gate used by `chfn/chsh` non-libuser mode to reject non-local identity edits.
- **Risks:** Parsing relies on colon-delimited first field; malformed passwd lines are tolerated but may hide data quality issues.
- **Study notes:** Implementation avoids fixed-line-size assumptions; includes unit-test mode.

### FILE: `sources/base-system/util-linux/login-utils/islocal.h`
- **Purpose:** Header for local-account detection utility.
- **Important symbols/config:** `is_local(const char *user)`.
- **Dependencies:** None special.
- **Integration role:** Shared include for login-utils needing local-only checks.
- **Risks:** None standalone.
- **Study notes:** API hard-exits on passwd-open failure via `err()` in implementation.

### FILE: `sources/base-system/util-linux/login-utils/last.1.adoc`
- **Purpose:** Manpage for `last/lastb` session history from wtmp/btmp.
- **Important symbols/config:** Time filters (`-s/-t/-p`), format options (`--time-format`, `-F`, `-T`), hostname/IP flags.
- **Dependencies:** AsciiDoc includes standard sections.
- **Integration role:** Documents output/filters implemented in `last.c`.
- **Risks:** Time-format and truncation semantics must match code for operator scripts.
- **Study notes:** Notes empty/zeroed utmp entries are valid, not errors.

### FILE: `sources/base-system/util-linux/login-utils/last.c`
- **Purpose:** Full `last`/`lastb` implementation parsing utmpx records backward and classifying session end states.
- **Important symbols/config:** `struct last_control`, `process_wtmp_file()`, `list()`, `uread()` reverse chunk reader, state enums (`R_NOW`, `R_PHANTOM`, etc.), `--time-format` parser.
- **Dependencies:** utmpx, networking (`getnameinfo`), util-linux time/file helpers, optional fuzz target path.
- **Integration role:** Core historical login reporting tool; used by ops/security investigations.
- **Risks:** Complex state machine around reboot/shutdown/dead-process matching can misclassify sessions; DNS lookups may be slow/unreliable; large-file reverse parsing must stay robust.
- **Study notes:** Has dedicated fuzz entrypoint (`LLVMFuzzerTestOneInput`) and `test_last_fuzz` build integration.

### FILE: `sources/base-system/util-linux/login-utils/libuser.c`
- **Purpose:** Abstracts user-attribute updates through libuser backend (for LDAP/Kerberos/non-local environments).
- **Important symbols/config:** `set_value_libuser()`, internal `auth_lu()` privilege-drop vs PAM auth path based on `lu_uses_elevated_privileges()`.
- **Dependencies:** libuser APIs, PAM auth helper, uid/gid setters.
- **Integration role:** Alternate write backend for `chfn/chsh` when `libuser` is available.
- **Risks:** Privilege dropping and auth branch correctness are security-critical; errors are fatal via `errx/err`.
- **Study notes:** Always looks up and modifies libuser entity by username before commit.

### FILE: `sources/base-system/util-linux/login-utils/libuser.h`
- **Purpose:** Declares libuser-backed setter API.
- **Important symbols/config:** `set_value_libuser(service_name, username, uid, attr, val)`.
- **Dependencies:** `sys/types.h`.
- **Integration role:** Shared interface for account-edit tools.
- **Risks:** None standalone.
- **Study notes:** API design is attribute-key-based (`LU_GECOS`, `LU_LOGINSHELL` from callers).

### FILE: `sources/base-system/util-linux/login-utils/login.1.adoc`
- **Purpose:** Comprehensive manpage for `login` session creation, PAM interaction, environment, and login.defs controls.
- **Important symbols/config:** Options `-p/-f/-h/-H/-s`; many config keys (`LOGIN_TIMEOUT`, `LOGIN_RETRIES`, `MOTD_FILE`, `HUSHLOGIN_FILE`, `LOGIN_SHELL_FALLBACK`, etc.); systemd credential `login.noauth`.
- **Dependencies:** AsciiDoc includes shared sections.
- **Integration role:** Behavioral contract for one of the most security-sensitive binaries in this module.
- **Risks:** Docs are policy-heavy; drift from code has high operational/security impact.
- **Study notes:** Explicitly distinguishes local `login` behavior vs PAM modules providing similar features.

### FILE: `sources/base-system/util-linux/login-utils/login.c`
- **Purpose:** PAM-only `login(1)` implementation handling tty takeover, auth/account/session, environment setup, logging, and shell exec.
- **Important symbols/config:** `struct login_context`, `init_tty()`, `init_loginpam()/loginpam_auth()/loginpam_session()`, `fork_session()`, `motd()` handling, `load_credentials()` for `login.noauth`.
- **Dependencies:** PAM, utmp/wtmp/lastlog, syslog, optional audit/lastlog headers, util-linux env/path/pwd/time helpers.
- **Integration role:** Primary console/network login entrypoint; orchestrates identity switch and session accounting.
- **Risks:** Very high security surface: tty ownership/races, signal handling around child lifecycle, PAM failure paths, environment sanitization, privilege drop ordering.
- **Study notes:** Preserves selected env vars (`TERM`, `COLORTERM`, `NO_COLOR`), then merges PAM env; supports shell fallback when configured.

### FILE: `sources/base-system/util-linux/login-utils/lslogins.1.adoc`
- **Purpose:** Manpage for `lslogins` user-account inspection/reporting tool.
- **Important symbols/config:** Filters (`-u/-s/-l/-g`), output formats (`--json`, `--raw`, `--export`, `--output`), time format, alt files for wtmp/btmp/lastlog.
- **Dependencies:** AsciiDoc + smartcols metadata.
- **Integration role:** Documents forensic/admin reporting capabilities implemented in `lslogins.c`.
- **Risks:** Format stability matters for scripts; option interactions and defaults are complex.
- **Study notes:** Explains password-state columns semantics in detail (locked/empty/deny).

### FILE: `sources/base-system/util-linux/login-utils/lslogins.c`
- **Purpose:** Aggregates passwd/group/shadow/wtmp/btmp/lastlog(/lastlog2)/proc/SELinux/systemd-journal data into tabular or structured output.
- **Important symbols/config:** `struct lslogins_control`, column descriptor table `coldescs[]`, output mode enum, `get_user_info()`, `parse_utmpx()`, `setup_table()`, `fill_table()`.
- **Dependencies:** libsmartcols, shadow/group/passwd APIs, optional SELinux/systemd/lastlog2, util-linux helpers.
- **Integration role:** Data-rich introspection command used for auditing and account inventory.
- **Risks:** Many optional backends and privilege-dependent reads; subtle interpretation of password hashes/states; large user bases/logs affect performance.
- **Study notes:** Uses `tsearch` tree keyed by UID; default columns are expanded unless explicitly overridden.

### FILE: `sources/base-system/util-linux/login-utils/meson.build`
- **Purpose:** Meson-side source/dependency manifests for login-utils components and manpages.
- **Important symbols/config:** `chfn_chsh_password`, `lib_user.found()`, `lib_selinux.found()` gate source/dependency inclusion; lists source sets for `last`, `login`, `sulogin`, tests.
- **Dependencies:** Meson `files()` objects plus project dependency variables (PAM/libuser/SELinux/readline/etc.).
- **Integration role:** Parallel to `Makemodule.am` for Meson builds; defines compile graph inputs.
- **Risks:** Feature parity drift vs autotools file can produce different binaries/tests depending on build system.
- **Study notes:** Good diff target against `Makemodule.am` in portability/build bug investigations.

### FILE: `sources/base-system/util-linux/login-utils/newgrp.1.adoc`
- **Purpose:** Manpage for `newgrp` group-switch behavior and optional command execution.
- **Important symbols/config:** Syntax with optional `_group_` and `-c command`; references group/passwd files.
- **Dependencies:** AsciiDoc shared includes.
- **Integration role:** User contract for `newgrp.c`.
- **Risks:** Short manpage; security behavior details (group password checks) are mostly implicit.
- **Study notes:** Mentions login-like semantics while keeping same logged-in identity.

### FILE: `sources/base-system/util-linux/login-utils/newgrp.c`
- **Purpose:** Implements group-ID switch with membership or group-password authorization, then execs user shell/command.
- **Important symbols/config:** `allow_setgid()`, `get_gshadow_pwd()`, `xgetpass()` with echo suppression, optional `crypt()`, fallback `_PATH_BSHELL`.
- **Dependencies:** passwd/group APIs, optional gshadow/crypt, util-linux helpers.
- **Integration role:** Legacy compatibility command for runtime group context changes.
- **Risks:** Password handling path is sensitive (memory wiping depends on `explicit_bzero` availability); group-password mechanisms are legacy and often weak.
- **Study notes:** Root bypasses checks; non-root can always return to primary group.

### FILE: `sources/base-system/util-linux/login-utils/nologin.8.adoc`
- **Purpose:** Manpage for `nologin` deny-shell behavior.
- **Important symbols/config:** Always exits `1`; optional message from `/etc/nologin.txt`; ignores many shell-like CLI flags for compatibility.
- **Dependencies:** AsciiDoc includes shared docs.
- **Integration role:** Documents intentional non-shell behavior for account lockout shells.
- **Risks:** Option list looks shell-like and can confuse readers if they expect real shell semantics.
- **Study notes:** Distinguishes per-account `nologin` from global PAM `pam_nologin` lockouts.

### FILE: `sources/base-system/util-linux/login-utils/nologin.c`
- **Purpose:** Minimal command that refuses login and prints configured/default message.
- **Important symbols/config:** Parses and ignores compatibility options (`-c`, `--norc`, etc.); `usage()` and `-V` intentionally exit failure; reads `_PATH_NOLOGIN_TXT`.
- **Dependencies:** util-linux file/path/nls helpers.
- **Integration role:** Intended shell target in passwd entries for disabled accounts.
- **Risks:** Nonstandard `--version` failure exit can surprise automation; behavior is intentionally rigid.
- **Study notes:** Uses `ul_copy_file()` for message output; always returns `EXIT_FAILURE`.

### FILE: `sources/base-system/util-linux/login-utils/runuser.1.adoc`
- **Purpose:** Manpage for `runuser`, emphasizing root/script usage without password prompts and PAM differences from `su`.
- **Important symbols/config:** `-u` mode vs su-compatible fallback, PTY controls (`-P/-T`), environment rules, config files (`/etc/default/runuser`, `login.defs`).
- **Dependencies:** AsciiDoc includes standard sections.
- **Integration role:** Documents wrapper behavior over shared `su` engine.
- **Risks:** Complex option interactions; misuse in scripts can still inherit PAM/environment surprises.
- **Study notes:** Explicitly recommends `setpriv` when PAM session is not needed.

### FILE: `sources/base-system/util-linux/login-utils/runuser.c`
- **Purpose:** Thin entrypoint invoking shared su engine in `RUNUSER_MODE`.
- **Important symbols/config:** `return su_main(argc, argv, RUNUSER_MODE);`
- **Dependencies:** `su-common.h`.
- **Integration role:** Mode selector only; all behavior lives in `su-common.c`.
- **Risks:** None local; all risk delegated to shared code.
- **Study notes:** Good anchor for tracing mode-specific branches in `su_main`.

### FILE: `sources/base-system/util-linux/login-utils/setpwnam.c`
- **Purpose:** Safely edits existing `/etc/passwd` entry by rewriting through a temp file with locking and backup.
- **Important symbols/config:** `setpwnam(struct passwd*, prefix)`, `pw_init()` resource/signal hardening, `lckpwdf()/ulckpwdf()`, backup suffix logic.
- **Dependencies:** passwd/shadow locking, filesystem ops, util-linux temp-file/path helpers.
- **Integration role:** Local-write backend for `chfn/chsh` (when not using libuser).
- **Risks:** Direct passwd rewrite is highly sensitive; signal/rlimit hardening is old-style and broad; race/permission assumptions around `/etc` must hold.
- **Study notes:** Replaces only matching username line, preserves rest verbatim, and sets resulting file mode `0644`.

### FILE: `sources/base-system/util-linux/login-utils/setpwnam.h`
- **Purpose:** Declaration for passwd-entry rewrite helper.
- **Important symbols/config:** `setpwnam(struct passwd *pwd, const char *prefix)`.
- **Dependencies:** Requires `struct passwd` from caller context.
- **Integration role:** Shared interface for account-modification tools.
- **Risks:** None by itself.
- **Study notes:** Prefix argument is used for temp-file naming (e.g., `.chsh`, `.chfn`).

### FILE: `sources/base-system/util-linux/login-utils/su-common.c`
- **Purpose:** Shared engine for `su` and `runuser`: argument parsing, PAM auth/session, group/uid switch, env setup, optional PTY proxy, signal and child lifecycle management.
- **Important symbols/config:** `struct su_context`, `su_main()`, mode-specific PAM service names (`su`, `su-l`, `runuser`, `runuser-l`), `supam_*` helpers, `modify_environment()`, `create_watching_parent()`.
- **Dependencies:** PAM, passwd/group/utmp/syslog, optional PTY subsystem (`pty-session`), util-linux login.defs/env/shell helpers.
- **Integration role:** Core privilege-escalation/session toolchain backend used by two front binaries.
- **Risks:** High-security codepath: authentication, signal forwarding, process/session boundaries, PTY proxying, and credential teardown must remain correct.
- **Study notes:** Enforces restricted-shell rules for non-root, resets key resource limits since v2.38 behavior.

### FILE: `sources/base-system/util-linux/login-utils/su-common.h`
- **Purpose:** Shared mode enum and API for `su`/`runuser` frontends.
- **Important symbols/config:** `SU_MODE`, `RUNUSER_MODE`, `su_main(...)`.
- **Dependencies:** None special.
- **Integration role:** Minimal interface boundary between wrappers and shared implementation.
- **Risks:** None standalone.
- **Study notes:** Useful for grep-based call graph entry.

### FILE: `sources/base-system/util-linux/login-utils/su.1.adoc`
- **Purpose:** Manpage for `su` command behavior, PAM/session/env model, security caveats.
- **Important symbols/config:** login/preserve-env/pty/session-command options; config keys in `/etc/default/su` + `login.defs`; signal behavior and exit codes.
- **Dependencies:** AsciiDoc includes common appendices.
- **Integration role:** User/admin contract for `su-common.c` in `SU_MODE`.
- **Risks:** Operational security depends on users understanding `--pty` vs shared-tty exposure.
- **Study notes:** Explicitly calls out btmp logging and pam_lastlog interaction.

### FILE: `sources/base-system/util-linux/login-utils/su.c`
- **Purpose:** Thin `su` entrypoint into shared engine.
- **Important symbols/config:** `return su_main(argc, argv, SU_MODE);`
- **Dependencies:** `su-common.h`.
- **Integration role:** Mode selector binary wrapper.
- **Risks:** None local.
- **Study notes:** Behavioral differences from `runuser` are entirely mode-branch logic in `su-common.c`.

