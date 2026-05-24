# Folder Research: sources/arch-packaging/packages/openssh

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 15
- Recursive files: 17
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/openssh/LICENSES`
- `sources/arch-packaging/packages/openssh/keys`

## Direct File Signals

### `sources/arch-packaging/packages/openssh/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata for Arch tooling (`makepkg`, repo automation). It mirrors `PKGBUILD` values for OpenSSH release `10.3p1-1`.
- - `pkgbase = openssh`, `pkgname = openssh`, `arch = x86_64`.

### `sources/arch-packaging/packages/openssh/.git`

- Status: `OK`
- Gitfile pointer indicating this package directory is managed as a Git submodule/worktree entry, not a standalone repo.
- - Single directive: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/openssh`.

### `sources/arch-packaging/packages/openssh/.nvchecker.toml`

- Status: `OK`
- Defines automated upstream version tracking rules for OpenSSH portable tags.
- - `source = "git"`, `git = "https://github.com/openssh/openssh-portable"`.

### `sources/arch-packaging/packages/openssh/70-openssh-restart-sshd.hook`

- Status: `OK`
- Pacman ALPM hook to restart `sshd.service` after OpenSSH package upgrades.
- - Trigger scope: `Operation = Upgrade`, `Type = Package`, `Target = openssh`.

### `sources/arch-packaging/packages/openssh/99-archlinux.conf`

- Status: `OK`
- Arch-specific default drop-in for `sshd_config.d`.
- - `KbdInteractiveAuthentication no`

### `sources/arch-packaging/packages/openssh/LICENSE`

- Status: `OK`
- License text for Arch packaging artifacts in this directory.
- - Copyright holder: `Arch Linux Contributors`.

### `sources/arch-packaging/packages/openssh/PKGBUILD`

- Status: `OK`
- Primary Arch build recipe for `openssh` (`10.3p1-1`): fetch, verify, patch config defaults, build, test, and package binaries/config/systemd units.
- - Core metadata: `pkgname=openssh`, `arch=(x86_64)`, split multi-license array.

### `sources/arch-packaging/packages/openssh/REUSE.toml`

- Status: `OK`
- REUSE compliance mapping for packaging files, establishing uniform copyright/license metadata.
- - `version = 1`.

### `sources/arch-packaging/packages/openssh/openssh.tmpfiles`

- Status: `OK`
- Systemd tmpfiles specification for restoring baseline OpenSSH config files/directories.
- - `C` entries for key config files:

### `sources/arch-packaging/packages/openssh/ssh-agent.service`

- Status: `OK`
- User-level systemd service unit for running `ssh-agent` in foreground mode.
- - Guard: `ConditionEnvironment=!SSH_AGENT_PID` avoids duplicate agent when already present.

### `sources/arch-packaging/packages/openssh/ssh-agent.socket`

- Status: `OK`
- User-level systemd socket unit exposing OpenSSH agent socket endpoint.
- - Guard: `ConditionEnvironment=!SSH_AGENT_PID`.

### `sources/arch-packaging/packages/openssh/sshd.pam`

- Status: `OK`
- PAM policy for `sshd`, delegating auth/account/password/session handling to Arch’s shared remote-login stack.
- - Uses `include system-remote-login` for all four PAM phases: `auth`, `account`, `password`, `session`.

### `sources/arch-packaging/packages/openssh/sshd.service`

- Status: `OK`
- Systemd system service unit for the long-running OpenSSH daemon.
- - Ordering: `After=network.target sshdgenkeys.service`, `Before=ssh-access.target`.

### `sources/arch-packaging/packages/openssh/sshd@.service`

- Status: `OK`
- Per-connection socket-activated `sshd` template service, customized for Arch/systemd generator behavior.
- - Header comment states file exists to prevent `systemd-ssh-generator` from auto-creating a default template.

### `sources/arch-packaging/packages/openssh/sshdgenkeys.service`

- Status: `OK`
- One-shot systemd unit to generate missing SSH host keys.
- - `ConditionPathExists=|!` checks for absence of each RSA/ECDSA/ED25519 private and public host key.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
