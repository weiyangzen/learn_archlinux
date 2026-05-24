# Research: sources/base-system/shadow/src/new_subid_range.c

Source group: `group-004547-8b801eb70970`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/src/login.c`
- **Purpose:** Main `login` program; establishes authenticated user sessions, sets terminal/env/session state, and execs user shell.
- **Important symbols/config:** `process_flags()` (`-f/-h/-p`), `setup_tty()`, `init_env()`, `get_failent_user()`, `check_nologin()`, `LOGIN_TIMEOUT`, `LOGIN_RETRIES`, `FAIL_DELAY`, `PREVENT_NO_AUTH`, `PORTTIME_CHECKS_ENAB`, `FAILLOG_ENAB`, `LASTLOG_ENAB`.
- **Dependencies:** Shadow account/group APIs, env helpers (`addenv`, `setup_env`), auth (`pw_auth` or PAM stack), utmp/logging/audit hooks, `login_access()` from `login_nopam.c`.
- **Integration role:** Central interactive entrypoint bridging low-level account files/PAM, policy in `login.defs`, auditing, session records, and final shell handoff.
- **Risks:** Large `#ifdef USE_PAM` split creates behavior divergence; complex retry/timeouts/subsystem re-entry (`goto top`) is fragile; many security-sensitive branches (root bypass, no-password handling, `-f` preauth).
- **Study notes:** Trace flows separately for PAM vs non-PAM; focus on when UID/GID drop happens, when logs/audit are emitted, and how `username` may be replaced by PAM.

## `sources/base-system/shadow/src/login_nopam.c`
- **Purpose:** Non-PAM access control evaluator for `/etc/login.access` rules (user/group vs host/tty).
- **Important symbols/config:** `TABLE` (`/etc/login.access`), `login_access()`, `list_match()` with `EXCEPT`, `user_match()`, `from_match()`, optional netgroup handling (`HAVE_INNETGR`).
- **Dependencies:** libc NSS/group lookups, DNS resolution (`getaddrinfo/getnameinfo`), syslog diagnostics.
- **Integration role:** Called from non-PAM login path to enforce host/terminal-based allow/deny rules.
- **Risks:** DNS/network-based matching can fail/slow and changes semantics; static hostname buffer and token parsing are sensitive to malformed policy lines.
- **Study notes:** Verify exact precedence: first matching rule wins; return expression maps `+` allow and `-` deny after first match.

## `sources/base-system/shadow/src/new_subid_range.c`
- **Purpose:** Small test utility to request subordinate UID/GID ranges for an owner.
- **Important symbols/config:** `-g`, `-n`, `subid_grant_uid_range()`, `subid_grant_gid_range()`, default `count=65536`.
- **Dependencies:** `subid` library initialization/allocation APIs, numeric parser `str2ul`.
- **Integration role:** Developer/admin helper to exercise subordinate-ID allocation logic.
- **Risks:** Minimal validation beyond parser; prints “Subuid range” even for `-g` path (message inconsistency).
- **Study notes:** Good quick harness to understand subordinate range grant behavior and “reuse existing vs force new” flag semantics.

## `sources/base-system/shadow/src/newgidmap.c`
- **Purpose:** Writes user-namespace `gid_map` for a target process after ownership/subgid authorization checks.
- **Important symbols/config:** `verify_range()`, `verify_ranges()`, `write_setgroups()`, `GRANT_AUX_GROUP_SUBIDS`, target syntax `[pid|fd:<pidfd>]`.
- **Dependencies:** idmapping helpers (`open_pidfd`, `get_map_ranges`, `write_mapping`), subordinate gid DB (`subordinateio`), `/proc/.../setgroups`.
- **Integration role:** Setuid-style boundary tool used by rootless/container workflows to safely install GID mappings.
- **Risks:** Security-critical ownership checks; subtle `setgroups` write-once behavior; kernel-version differences (`ENOENT` on old kernels).
- **Study notes:** Compare directly with `newuidmap.c` to isolate GID-specific hardening (`setgroups` policy).

## `sources/base-system/shadow/src/newgrp.c`
- **Purpose:** Implements `newgrp`/`sg`: switch effective group and execute shell/command under that group.
- **Important symbols/config:** `check_perms()`, `find_matching_group()`, `syslog_sg()`, flags `-`/`-l` (login env) and `-c` for `sg`, `SYSLOG_SG_ENAB`.
- **Dependencies:** group/shadow-group DB (`getgr*`, `getsgnam`), passwd/shadow checks, password crypt/validation, shell launcher.
- **Integration role:** Privilege/session transition tool at group granularity with optional auditing and session logging.
- **Risks:** Group-password path is legacy-sensitive; split-group/NIS edge cases; multiple execution modes (`newgrp` vs `sg`) increase parsing complexity.
- **Study notes:** Track membership decision order: supplementary groups, same-GID split groups, then password challenge.

## `sources/base-system/shadow/src/newuidmap.c`
- **Purpose:** Writes user-namespace `uid_map` for a target process after subuid and ownership checks.
- **Important symbols/config:** `verify_range()`, `verify_ranges()`, `GRANT_AUX_GROUP_SUBIDS`, target syntax `[pid|fd:<pidfd>]`.
- **Dependencies:** idmapping helper layer, subordinate uid DB APIs.
- **Integration role:** Companion to `newgidmap`, enabling unprivileged namespace UID mapping.
- **Risks:** Security depends on exact UID/GID/target ownership validation; incorrect range parsing would be high impact.
- **Study notes:** Simpler than `newgidmap` (no `setgroups` handling), useful baseline for understanding mapping pipeline.

## `sources/base-system/shadow/src/newusers.c`
- **Purpose:** Batch-create/update users from passwd-format input, including groups, passwords, homes, and optional subids.
- **Important symbols/config:** `process_flags()`, `open_files()/close_files()`, `fail_exit()`, `add_group()`, `add_user()`, `add_passwd()`, `--system`, `--badname`, `--crypt-method`, `--sha-rounds`, `-R`.
- **Dependencies:** passwd/group/shadow commonio layers with locking, optional gshadow/subuid/subgid backends, cache flush (`nscd`, `sssd`), PAM (optional deferred password set).
- **Integration role:** Transaction-like bulk account provisioning tool across multiple account databases.
- **Risks:** Partial failures require robust rollback via lock/unlock paths; many compile-time paths (`USE_PAM`, `SHADOWGRP`, `ENABLE_SUBIDS`) can diverge; input parsing trust boundary.
- **Study notes:** Core invariant: all DB updates staged in memory and committed via close; review error paths for lock leaks and mixed DB consistency.

## `sources/base-system/shadow/src/nologin.c`
- **Purpose:** Deny interactive shell access while logging attempted use.
- **Important symbols/config:** logs `user`, `uid`, `tty`, optional `SSH_ORIGINAL_COMMAND`; prints fixed denial message.
- **Dependencies:** syslog, basic libc user/tty lookup.
- **Integration role:** Common login shell for disabled/service accounts.
- **Risks:** Includes raw `SSH_ORIGINAL_COMMAND` in logs (potential log-noise/injection concerns depending on log handling).
- **Study notes:** Intentionally tiny; behavior is deterministic and easy to audit.

## `sources/base-system/shadow/src/passwd.c`
- **Purpose:** Implements `passwd` for password changes plus lock/unlock/aging/status operations.
- **Important symbols/config:** option matrix (`-d/-e/-l/-u/-n/-x/-w/-i/-S/-a/-k/-s`), `new_password()`, `check_password()`, `update_shadow()/update_noshadow()`, `use_pam` toggle, `-P` prefix disables PAM.
- **Dependencies:** passwd/shadow DB lock/update APIs, password quality/obscure checks, PAM helpers, cache flushers, audit hooks.
- **Integration role:** Primary account credential management CLI, coordinating policy (`login.defs`), interactive auth, and persistent DB updates.
- **Risks:** Complex flag compatibility and privilege rules; dual PAM/non-PAM codepaths; careful handling needed for lock/unlock prefixes (`!`) to avoid unintended passwordless states.
- **Study notes:** Map high-level modes first: status-only, PAM password change, non-PAM direct DB mutation, and attribute-only root operations.

## `sources/base-system/shadow/src/pwck.c`
- **Purpose:** Validates and optionally repairs passwd/shadow consistency (and optionally sorts by UID).
- **Important symbols/config:** `check_pw_file()`, `check_spw_file()`, `--read-only`, `--sort`, `--quiet`, `--badname`, optional alternate file args.
- **Dependencies:** commonio internal entry lists (`__pw_get_head`, `__spw_get_head`), interactive `yes_or_no()`, optional TCB handling.
- **Integration role:** Integrity checker/maintenance tool for account databases.
- **Risks:** Interactive repair can remove entries; behavior differs in read-only vs update mode; optional TCB path has separate lock/open lifecycle.
- **Study notes:** Understand return codes (`E_BADENTRY` etc.) for automation; review prompts carefully if using non-interactively.

## `sources/base-system/shadow/src/pwconv.c`
- **Purpose:** Converts/normalizes passwd+shadow state by ensuring shadow entries exist and passwd hashes are moved to `x`.
- **Important symbols/config:** locking both DBs, shadow entry add/update logic, defaults from `PASS_*` defs, `WITH_TCB` hard-block.
- **Dependencies:** passwd/shadow DB APIs, cache flush (`nscd`/`sssd`), filesystem mode fix for `passwd-`.
- **Integration role:** Migration/repair utility to enforce shadow-password model.
- **Risks:** Historical warning applies: non-`x` passwd fields overwrite shadow hashes; running on inconsistent systems can unintentionally replace credentials.
- **Study notes:** Safe usage requires pre-audit of passwd password fields; code assumes full-db rewrite semantics.

## `sources/base-system/shadow/src/pwunconv.c`
- **Purpose:** Reverses shadow conversion by copying hashes back to passwd and removing shadow file.
- **Important symbols/config:** updates passwd entries where field is `x`, then `unlink(SHADOW)`.
- **Dependencies:** passwd/shadow DB lock/open/update APIs, cache flush.
- **Integration role:** Legacy compatibility utility for non-shadow environments.
- **Risks:** Destructive operation (`unlink` shadow); failures between passwd updates and cleanup can leave mixed state.
- **Study notes:** Not compatible with TCB mode; operationally high impact, typically avoided on modern systems.

## `sources/base-system/shadow/src/su.c`
- **Purpose:** Implements `su` user switch with optional login-shell semantics, command execution, env management, and PAM/non-PAM auth.
- **Important symbols/config:** `process_flags()` (`-l/-m/-p/-s/-c`), `check_perms()` split by PAM, `set_environment()`, `restricted_shell()`, `SU_WHEEL_ONLY`, `SYSLOG_SU_ENAB`.
- **Dependencies:** passwd/shadow/group lookup, PAM session/cred APIs, sulog logging, audit, shell exec helpers.
- **Integration role:** Core privilege escalation/lateral-switch tool; ties policy, authentication, and session lifecycle.
- **Risks:** Highly security-sensitive; compile-time feature differences (`USE_PAM`, `SU_ACCESS`) materially alter auth and signal/session behavior; command mode drops controlling tty intentionally.
- **Study notes:** For auditability, trace lifecycle order: authenticate, setup groups/UID, open session, set env, exec shell/command, close session (PAM parent path).

## `sources/base-system/shadow/src/suauth.c`
- **Purpose:** Optional `/etc/suauth` rule engine used by `su` when `SU_ACCESS` is enabled.
- **Important symbols/config:** actions `DENY`, `NOPASS`, `OWNPASS`; tokens `ALL`, `EXCEPT`, `GROUP`; `check_su_auth()`.
- **Dependencies:** file parser, group membership lookup (`getgrnam`), syslog.
- **Integration role:** Policy overlay controlling whether `su` requires target password, own password, or is denied.
- **Risks:** Parsing/reporting is permissive with malformed lines (logs errors and continues); rule-order semantics are first-match in file scan.
- **Study notes:** Critical to test with real config examples; subtle token ordering rules in `applies()` decide access outcome.

## `sources/base-system/shadow/src/sulogin.c`
- **Purpose:** Single-user/emergency login gate; prompts for root password before maintenance shell.
- **Important symbols/config:** fixed alarm timeout (`ALARM`), `pw_entry()` reads passwd/shadow root entry, optional device argument to reopen stdio.
- **Dependencies:** terminal setup, password auth (`valid` via `pwauth`), env init, shell launcher.
- **Integration role:** Boot-time recovery/authentication path, often invoked by init/system recovery flows.
- **Risks:** Emergency path must remain minimal; terminal/session assumptions and init-parent checks are compile-time conditioned (`SULOGIN_ONLY_INIT`).
- **Study notes:** Control-D path intentionally continues normal startup; successful auth enters maintenance shell with inherited+sanitized env.

