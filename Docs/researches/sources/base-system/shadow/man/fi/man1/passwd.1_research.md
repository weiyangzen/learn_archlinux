# Research: sources/base-system/shadow/man/fi/man1/passwd.1

Source group: `group-004476-35d3dbdf1bca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/man/fi/man1/chfn.1`

**Purpose**
- Finnish man page for `chfn(1)`, documenting how users edit GECOS/finger fields stored in `/etc/passwd`.

**Important symbols / configuration**
- Options: `-f/--full-name`, `-o/--office`, `-p/--office-phone`, `-h/--home-phone`, `-u/--help`, `-v/--version`.
- Interactive behavior: empty input keeps existing value; literal `"none"` clears a field.
- Positional `[käyttäjänimi]` indicates admins may target another user.

**Dependencies**
- Data source: `/etc/passwd`.
- Consumer of updated data: `finger(1)`.

**Integration role**
- Part of shadow user-management docs; complements `chsh`, `passwd`, `su` by covering profile metadata rather than auth/shell.
- Localization asset (`fi`) for Finnish-speaking operators/users.

**Risks / caveats**
- PII exposure risk (phone/office/home info in account records).
- Semantic drift risk: behavior described (e.g., `"none"` clearing) must match the compiled binary/version.
- Translation age (1998-era text) may lag newer option sets.

**Study notes**
- Check current upstream `chfn` implementation for exact validation rules on GECOS fields.
- Verify whether `/etc/passwd` vs NSS/LDAP backends changes real-world behavior beyond this page’s scope.

---

## FILE: `sources/base-system/shadow/man/fi/man1/chsh.1`

**Purpose**
- Finnish man page for `chsh(1)`, changing a user’s login shell.

**Important symbols / configuration**
- Core option: `-s <sisäänkirjautumiskuori>`; otherwise interactive prompt.
- Policy controls:
- `/etc/shells` allowlist for non-root shell selection.
- Restricted-shell account limitations.
- Related config mentioned: `/etc/login.defs`.

**Dependencies**
- Account database: `/etc/passwd`.
- Shell allowlist: `/etc/shells`.
- Shadow policy context: `/etc/login.defs`.

**Integration role**
- Documents shell lifecycle management in the same account-admin toolchain as `chfn`/`passwd`.
- Important for interactive login path and command interpreter selection.

**Risks / caveats**
- Misconfiguration risk if unsafe entries are added to `/etc/shells` (explicitly warns about restricted shell lock-in scenarios).
- Doc generated from DocBook; direct edits may be overwritten by regeneration pipeline.
- Historical timestamp (2006) suggests possible mismatch with modern behavior/options.

**Study notes**
- Confirm current `chsh` enforcement logic for restricted shells in source, especially root bypass semantics.
- Trace how `/etc/login.defs` values are actually consumed by this binary in this codebase version.

---

## FILE: `sources/base-system/shadow/man/fi/man1/passwd.1`

**Purpose**
- Finnish man page for `passwd(1)` focused on updating authentication tokens (passwords) via PAM.

**Important symbols / configuration**
- Synopsis highlights `passwd [-u] [käyttäjänimi]`.
- `-u` described here as “update only expired passwords” behavior.
- PAM service name is `passwd`.
- Example PAM stack:
- `pam_cracklib.so retry=3`
- `pam_pwdb.so use_authtok`
- Return codes: `0` success, `1` error.

**Dependencies**
- Strong dependency on Linux-PAM framework.
- Config file reference: `/etc/pam.conf`.
- Related interfaces: `pam(8)`, `pam_chauthok(2)`.

**Integration role**
- Auth credential update entrypoint in shadow ecosystem.
- Bridges user CLI action to PAM policy modules and backend auth stores.

**Risks / caveats**
- This page is old (`SimplePAMApps 0.50`, 1998); PAM module examples (`pam_pwdb`) are legacy in many modern distros.
- Option semantics may differ from newer `passwd` implementations (notably `-u` meaning can vary by platform/version).
- Stale external reference URL likely obsolete.

**Study notes**
- Treat this as version-specific documentation; validate against actual binary `--help` and source option parsing.
- Compare with modern shadow `passwd(1)` to identify drift in flags and PAM examples.

---

## FILE: `sources/base-system/shadow/man/fi/man1/su.1`

**Purpose**
- Finnish man page for `su(1)`, switching user identity or escalating to root.

**Important symbols / configuration**
- Syntax: `su [options] [-] [user [args]]`.
- Key options:
- `-`, `-l`, `--login` for login-like environment.
- `-c`, `--command` for shell command execution.
- `-s`, `--shell` to choose shell.
- `-m`, `-p`, `--preserve-environment` to keep environment.
- Environment/path policy references:
- `ENV_PATH`, `ENV_SUPATH` in `/etc/login.defs`.
- Uses account shell from `/etc/passwd`; fallback `/bin/sh`.

**Dependencies**
- Account files: `/etc/passwd`, `/etc/shadow`.
- Shell policy linkage with `/etc/shells` logic (text contains a probable typo `/etc/shell`).

**Integration role**
- Central privilege/session transition command; interacts with auth, shell policy, env sanitization.
- Operationally tied to login policy and audit logging.

**Risks / caveats**
- Security-sensitive surface: env preservation and shell override behavior can affect hardening.
- Documentation contains translation/typo artifacts (“onka”, `/etc/shell`) that can mislead operators.
- Mentions compile-time options variability; behavior may differ by build.

**Study notes**
- Verify real env-reset defaults and restricted-shell handling in this repository’s `su` source/build flags.
- Cross-check PAM/logging behavior, since man text states attempt logging but does not detail facility/mechanism.

