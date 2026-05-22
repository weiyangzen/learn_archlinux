# Research: sources/arch-packaging/aurweb/docker/git-entrypoint.sh

## Purpose
Bootstraps aurweb git+SSH service: environment variables, SSH authorized-keys command integration, aurweb serve config, host key provisioning, and bare repo initialization.

## Important Symbols / Config
- Key paths: `SSHD_CONFIG=/etc/ssh/sshd_config`, `AUTH_SCRIPT=/app/git-auth.sh`, `GIT_REPO=/aurweb/aur.git`.
- Environment persistence in `/etc/environment` for `PYTHONPATH` and `AUR_CONFIG`.
- Dynamic auth helper executes `/usr/bin/aurweb-git-auth` with exported `AUR_CONFIG`.
- SSHD block for user `aur`:
  - `PasswordAuthentication no`
  - `AuthorizedKeysCommand` with key lookup script
  - `AcceptEnv AUR_OVERWRITE`
- aurweb serve settings:
  - `serve.repo-path='/aurweb/aur.git/'`
  - `serve.ssh-cmdline="$SSH_CMDLINE"`
- Repo init behavior:
  - default branch `master`
  - `git init --bare`
  - hides refs then selectively unhides `refs/` and `HEAD`
  - update hook symlink to `/usr/bin/aurweb-git-update`

## Dependencies
- Binaries: `aurweb-config`, `aurweb-git-auth`, `aurweb-git-update`, `ssh-keygen`, `git`.
- Runtime user/group `aur` for repo ownership.
- Optional `/aurweb/data` bind mount for custom `ssh_host_*` keys.

## Integration Role
Implements authenticated git push/pull path for AUR package repositories and integrates with aurweb authorization logic.

## Risks
- Script appends to `sshd_config` each run; repeated starts can duplicate `Match User aur` blocks.
- `PYTHONPATH` replacement branch sets only `'/aurweb'`, potentially dropping `:/aurweb/app` path from first-run behavior.
- Hardcoded `master` branch may conflict with modern `main` expectations.

## Study Notes
- Idempotent repo init check uses existence of `$GIT_REPO/config`.
- Security posture depends on correctness of `aurweb-git-auth` and SSHD match scoping.
