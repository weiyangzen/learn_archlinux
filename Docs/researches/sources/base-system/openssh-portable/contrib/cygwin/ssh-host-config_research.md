# Research: sources/base-system/openssh-portable/contrib/cygwin/ssh-host-config

Source group: `group-004278-4825a85dfe08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/openssh-portable/contrib/cygwin/Makefile`
- **Purpose:** Cygwin-specific post-install packaging logic for OpenSSH; not a normal build Makefile (`all` just prints guidance).
- **Important symbols/config:** `DESTDIR` staging root, `sysconfdir=/etc`, `defaultsdir=/etc/defaults/etc`, `inetdefdir=/etc/defaults/etc/inetd.d`, `PRIVSEP_PATH=/var/empty`.
- **Key targets:**  
  `move-config-files` relocates `/etc/ssh_config` and `/etc/sshd_config` into defaults;  
  `install-inetd-config` installs `sshd-inetd`;  
  `install-doc`, `install-scripts`, `install-copy-id`;  
  `gzip-man-pages` compresses manpages and recreates `slogin` symlink;  
  `cygwin-postinstall` orchestrates full Cygwin finalization.
- **Dependencies:** `install`, `mkinstalldirs`, `mv`, `rm`, `gzip`, `ln`, source docs/scripts from OpenSSH tree plus Cygwin contrib files.
- **Integration role:** Bridges upstream OpenSSH install output to Cygwin packaging conventions (`/etc/defaults`, inetd drop-in, helper scripts/docs).
- **Risks/study notes:** Assumes expected manpage files/dirs exist; `rm`/`mv` are destructive if `DESTDIR` is wrong; many doc installs are prefixed with `-` (fail-open), which can hide missing artifacts.

## `sources/base-system/openssh-portable/contrib/cygwin/README`
- **Purpose:** Operator/developer guide for Cygwin OpenSSH host/user setup and package build path.
- **Important configuration points:**  
  Host setup via `/usr/bin/ssh-host-config`;  
  User setup via `/usr/bin/ssh-user-config`;  
  unattended flags (`--yes`, `--no`, etc.);  
  warns OpenSSH uses `pw_dir` from `/etc/passwd`, not `$HOME`.
- **Dependencies called out:** Runtime dependency on recent Cygwin; build deps include `zlib`, `crypt`, `libssl-devel`, `libedit-devel`, `libkrb5-devel`; build flow via `cygport openssh.cygport all`.
- **Integration role:** Human-facing contract matching behavior implemented by `ssh-host-config` and `ssh-user-config`.
- **Risks/study notes:** Doc appears historical (copyright-era scripts), so compare with current Cygwin/OpenSSH behavior before automating based on it.

## `sources/base-system/openssh-portable/contrib/cygwin/ssh-host-config`
- **Purpose:** Main Cygwin host bootstrap script for sshd: config files, host keys, inetd/services integration, and Windows service installation.
- **Important symbols/config:**  
  Sources `CSIH_SCRIPT=/usr/share/csih/cygwin-service-installation-helper.sh`;  
  defaults: `port_number=22`, `service_name=cygsshd`, `strictmodes=yes`;  
  auto-noninteractive modes via `/etc/postinstall` path or `SSH_HOST_CONFIG_AUTO_ANSWER_NO`.
- **Core routines:**  
  `update_services_file` injects `ssh 22/tcp|udp` into Windows services file via temporary mount;  
  `sshd_config_tweak` updates `Port` and `StrictModes`;  
  `update_inetd_conf` reconciles classic `inetd.conf` and `inetd.d/sshd-inetd`;  
  `install_service` provisions `cygrunsrv` entry, optional privileged account, CYGWIN env;  
  `check_service_files_ownership` reassigns ownership of key config/log files.
- **Dependencies:** Cygwin userland (`mount`, `umount`, `mkpasswd`, `cygpath`, `ps`, `sed`, `awk`, `grep`), OpenSSH (`ssh-keygen`, `sshd`), Windows-service tools (`cygrunsrv`, `editrights`), CSIH helper functions.
- **Integration role:** Operational heart of Cygwin OpenSSH postinstall; coordinates filesystem defaults, Windows account model, and service manager.
- **Risks/study notes:**  
  Heavy reliance on CSIH APIs and legacy Windows-version branching;  
  broad text edits to system config files (`sed`/`grep`/append) can be fragile;  
  ownership/group assumptions (e.g., `.544`) are platform-specific;  
  interactive prompts complicate unattended flows unless explicit flags/env are used.

## `sources/base-system/openssh-portable/contrib/cygwin/ssh-user-config`
- **Purpose:** Per-user bootstrap script for SSH client identities and local authorization.
- **Important symbols/config:**  
  Uses CSIH helper; detects home via `getent passwd $UID` (`pwdhome`), not `$HOME`;  
  supports `--passphrase` automation; postinstall auto-`no` mode via path/env (`SSH_USER_CONFIG_AUTO_ANSWER_NO`).
- **Core routines:**  
  `check_user_homedir` validates home and tightens dir write perms (`chmod g-w,o-w`);  
  `check_user_dot_ssh_dir` ensures `~/.ssh` exists;  
  `create_identity` optionally generates `id_rsa`, `id_ed25519`, `id_ecdsa`, and appends pubkey to `authorized_keys`;  
  `fix_authorized_keys_perms` strips ACLs and normalizes perms.
- **Dependencies:** `getent`, `awk`, `chmod`, `mkdir`, `setfacl`, `ssh-keygen`, plus CSIH request/logging helpers.
- **Integration role:** Complements host setup by enabling user key-based auth quickly under Cygwin account semantics.
- **Risks/study notes:**  
  Mutates home/authorized_keys permissions and ACLs, which may conflict with custom security setups;  
  passphrase provided via CLI can leak via process inspection/history;  
  appending to `authorized_keys` is additive and may duplicate entries.

## `sources/base-system/openssh-portable/contrib/cygwin/sshd-inetd`
- **Purpose:** Template inetd drop-in entry for running `sshd -i`.
- **Important symbols/config:** `@COMMENT@` token is a placeholder toggled by `ssh-host-config` based on existing inetd state.
- **Dependencies:** Consumed by `install-inetd-config` (Makefile) and `update_inetd_conf` (script), plus inetd/inetutils presence.
- **Integration role:** Canonical single-line service definition used when sshd is managed by inetd instead of Windows service mode.
- **Risks/study notes:** If token replacement fails or file is manually edited inconsistently, inetd enablement can silently diverge from expected state.

