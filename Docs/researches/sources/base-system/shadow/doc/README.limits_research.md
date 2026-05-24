# Research: sources/base-system/shadow/doc/README.limits

Source group: `group-004424-c104cb5c294b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/doc/HOWTO`

- **Purpose**
  - Historical Linux Shadow Password HOWTO (1996) explaining why/how to migrate from `/etc/passwd` hashes to `/etc/shadow`, install shadow tools, and patch third-party daemons/programs for shadow-awareness.
  - Includes operational guidance (user/group management, aging, lockouts) and a C integration example (`pppd` auth path).

- **Important Symbols / Configuration**
  - Core files: `/etc/passwd`, `/etc/shadow`, `/etc/login.defs`, optional `/etc/gshadow`, `/etc/dialups`, `/etc/d_passwd`.
  - Build/config switches discussed: `SHADOWGRP`, `AUTOSHADOW` (explicitly warned against), libc `SHADOW_COMPAT` equivalent warning.
  - Tools emphasized: `pwconv`, `pwunconv`, `useradd/usermod/userdel`, `passwd`, `pwck`, `grpck`, `gpasswd`, `dpasswd`.
  - Programming hooks: `struct spwd`, `getspnam()`, `pwauth`/`pw_auth`, `-lshadow`, conditional compile flags like `USE_SHADOW`/`HAS_SHADOW`.

- **Dependencies**
  - Shadow suite programs and `libshadow.a`.
  - Legacy libc behavior differences (pre-4.6.27 note re `basename`).
  - External services historically needing rebuilds: `wu_ftpd`, `pop3d`, `xlock`, `xdm`, `sudo`, `pppd`.

- **Integration Role**
  - Serves as migration and compatibility playbook for adopting shadow passwords across base utilities and network-facing auth services.
  - Documents security posture intent: reduce offline password cracking by restricting hash readability.

- **Risks / Caveats**
  - Explicitly marked as somewhat out-of-date; many package names/paths/URLs and build steps are obsolete.
  - Contains historical vulnerable-version discussion; useful for provenance, not direct modern ops.
  - Recommends privileged/SUID patterns; these are high-risk if followed without modern hardening.
  - Some examples have typos/inconsistencies (e.g., macro names, legacy command paths), so copy-paste use is unsafe.

- **Study Notes**
  - Still useful for understanding shadow file semantics and historical threat model.
  - Key conceptual takeaway: keep identity metadata world-readable, isolate password verifiers in privileged storage/API paths.
  - Good source to trace why shadow-utils expose both admin tooling and library interfaces.

---

## `sources/base-system/shadow/doc/Makefile.am`

- **Purpose**
  - Minimal Automake stub for `doc/` so distribution builds include selected documentation.

- **Important Symbols / Configuration**
  - `EXTRA_DIST = HOWTO README.limits` controls files shipped by `make dist`.

- **Dependencies**
  - Automake distribution machinery; no compile targets or doc generation pipeline.

- **Integration Role**
  - Ensures key docs are packaged with release tarballs even though this directory has no build artifacts.

- **Risks / Caveats**
  - `README.skey` is not listed in `EXTRA_DIST`; may be omitted from generated dist tarballs unless included elsewhere.

- **Study Notes**
  - Confirms docs are maintained as static source files, not generated manuals in this subdir.

---

## `sources/base-system/shadow/doc/README.limits`

- **Purpose**
  - Describes per-user resource limits support merged into shadow `login` (from LShell), configured via limits file (default `/etc/limits` or `LIMITS_FILE` in `config.h`).

- **Important Symbols / Configuration**
  - Syntax: `username LIMITS_STRING`; default user is `*`; disable with `-`.
  - Limit keys: `A C D F M N R S T U L` (address space, core, data, filesize, mlock, open files, RSS, stack, CPU minutes, process count, concurrent logins).
  - Parsing notes: spaces/tabs allowed in limits string; comments not allowed after username because rest of line is parsed as limits.

- **Dependencies**
  - Shadow `login` implementation (`lmain.c`) and syslog for warnings (e.g., multiple defaults).
  - Compile-time config via `config.h` (`LIMITS_FILE`).

- **Integration Role**
  - Documents a policy layer applied at login time, complementing password/auth controls with per-session resource controls.

- **Risks / Caveats**
  - No limits enforced for UID 0 accounts by this mechanism.
  - Limits are per-login/session, not global/permanent.
  - TODO indicates missing group-based limits support (usernames only).

- **Study Notes**
  - Important for understanding legacy built-in resource governance before/alongside PAM limits workflows.
  - Last default `*` rule wins; ordering in file matters.

---

## `sources/base-system/shadow/doc/README.skey`

- **Purpose**
  - Short build note: shadow-utils can be compiled with S/Key one-time password support.

- **Important Symbols / Configuration**
  - No flags shown directly; points to source locations for obtaining S/Key implementation.

- **Dependencies**
  - External S/Key package/library (NetBSD `libskey` lineage or Gentoo distfile mirror).

- **Integration Role**
  - Signals optional OTP authentication extension path for shadow-utils builds.

- **Risks / Caveats**
  - References may be stale; dependency acquisition and compatibility likely require validation.
  - Minimal instructions; insufficient alone for reproducible enablement.

- **Study Notes**
  - Treat as pointer-level metadata; actual enablement details must be found in configure/build scripts and auth code paths.

