# Research: sources/base-system/openssh-portable/contrib/redhat/gnome-ssh-askpass.csh

Source group: `group-004280-6f47f2fd882a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/openssh-portable/contrib/redhat/gnome-ssh-askpass.csh`
- **Purpose:** C-shell profile snippet that sets `SSH_ASKPASS` to OpenSSH’s GNOME askpass helper.
- **Important symbols/config:** `setenv SSH_ASKPASS /usr/libexec/openssh/gnome-ssh-askpass`.
- **Dependencies:** Assumes the binary exists at that exact path (provided by `askpass-gnome` packaging).
- **Integration role:** Installed into `/etc/profile.d/` by the spec when GNOME askpass is built, so C-shell users inherit the variable.
- **Risks:** Hardcoded path; global session-level export may affect non-GUI workflows/scripts unexpectedly.
- **Study notes:** This file is purely environment wiring; behavior depends on `ssh`/`ssh-add` askpass invocation rules (e.g., no TTY + display context).

## FILE: `sources/base-system/openssh-portable/contrib/redhat/gnome-ssh-askpass.sh`
- **Purpose:** Bourne-compatible profile snippet doing the same askpass export for sh/bash users.
- **Important symbols/config:** `SSH_ASKPASS=/usr/libexec/openssh/gnome-ssh-askpass` then `export SSH_ASKPASS`.
- **Dependencies:** Same hard dependency on installed askpass binary path.
- **Integration role:** Pairs with the `.csh` variant to cover major shell families via `/etc/profile.d/`.
- **Risks:** Same as above; broad environment injection can have side effects in headless sessions.
- **Study notes:** Minimal wrapper; no logic, validation, or fallback path.

## FILE: `sources/base-system/openssh-portable/contrib/redhat/openssh.spec`
- **Purpose:** RPM spec for building/splitting OpenSSH portable into core/client/server/askpass subpackages for Red Hat-style systems.
- **Important symbols/config:**
- `%global` feature flags: `no_x11_askpass`, `no_gnome_askpass`, `static_libcrypto`, `scard`, `gtk2`, `kerberos5`, `rescue`, `without_openssl`.
- Conditional overrides via `--define` (e.g., `skip_x11_askpass`, `smartcard`, `no_gtk2`, `build_rescue`).
- Build config uses `--sysconfdir=/etc/ssh`, `--libexecdir=/usr/libexec/openssh`, PAM/kerberos/smartcard toggles.
- Subpackages: `clients`, `server`, `askpass`, `askpass-gnome`; installs profile.d snippets, PAM file, SysV init script.
- Scriptlets/triggers manage `sshd` user/group creation, chkconfig registration, restart behavior.
- **Dependencies:** `perl`, `glibc-devel`, `pam`, optional `openssl-devel`, `krb5-*`, X11/GTK toolchain, `pkgconfig`; runtime dependencies include `initscripts`, `chkconfig`, `/etc/pam.d/system-auth`.
- **Integration role:** Canonical distro packaging glue between upstream OpenSSH sources and Red Hat runtime conventions (SysV init, PAM stack, profile.d env, split RPMs).
- **Risks:**
- Legacy assumptions: SysV init/chkconfig, `pam_stack.so` era PAM config, fixed `sshd` UID/GID `74`.
- Large matrix of compile-time toggles can produce divergent behavior and hard-to-reproduce builds.
- Conditional OpenSSL disabling/static linking options increase compatibility complexity and crypto-surface risk if misused.
- **Study notes:** Changelog indicates long-lived downstream maintenance history; useful for distro-port archaeology, but many branches target old Fedora/RHEL generations.

## FILE: `sources/base-system/openssh-portable/contrib/redhat/sshd.init`
- **Purpose:** SysV init script for lifecycle control of `sshd` (`start/stop/restart/reload/condrestart/status`).
- **Important symbols/config:**
- `SSHD=/usr/sbin/sshd`, `PID_FILE=/var/run/sshd.pid` (declared, indirectly used via init functions).
- Sources `/etc/rc.d/init.d/functions` and optional `/etc/sysconfig/sshd` for `OPTIONS`.
- `start()` runs `ssh-keygen -A`, optional `restorecon`, then starts daemon and lockfile.
- `do_restart_sanity_check()` runs `sshd -t` before conditional restart.
- **Dependencies:** Red Hat init function library (`killproc`, `status`, `success/failure`), `ssh-keygen`, optional SELinux `restorecon`.
- **Integration role:** Installed/configured by the spec and hooked into chkconfig/service scriptlets for server package management.
- **Risks:**
- SysV-specific operational model; not native to systemd service management.
- `condrestart` lockfile-based behavior and fixed `sleep 3` race workaround are brittle.
- SELinux relabel covers specific public keys only; key/path drift can cause context issues.
- **Study notes:** Script prioritizes compatibility and safety checks (`sshd -t`) over modern service semantics.

## FILE: `sources/base-system/openssh-portable/contrib/redhat/sshd.pam`
- **Purpose:** PAM policy for SSH daemon authentication/account/session handling.
- **Important symbols/config:**
- Uses `pam_stack.so service=system-auth` for `auth/account/password/session`.
- Adds `pam_nologin.so` account gate.
- **Dependencies:** PAM stack file `system-auth`; availability of `pam_stack.so` module in target distro.
- **Integration role:** Installed as `/etc/pam.d/sshd` by spec; required by server package runtime.
- **Risks:**
- `pam_stack.so` is legacy/deprecated on newer PAM stacks; can break auth on modern systems.
- Policy is thin and fully delegated to `system-auth`, so behavior shifts with global PAM policy changes.
- **Study notes:** This is a historical Red Hat PAM style; modern distributions typically use `include`/`substack` directives instead.

