# Research: sources/arch-packaging/aurweb/aurweb/git/serve.py

## Purpose
SSH command dispatcher for AUR Git interactions. It validates remote context, authorizes actions, updates package metadata state (adopt/disown/flag/vote/etc.), and delegates Git transport operations to `git-shell` plus the update hook.

## Important symbols/config
- Core config:
- `notifications.notify-cmd`
- `serve.repo-path`, `serve.repo-regex`, `serve.git-shell-cmd`, `serve.git-update-cmd`, `serve.ssh-cmdline`
- `options.enable-maintenance`, `options.maintenance-exceptions`
- Key helpers:
- Package base lookup/access: `pkgbase_from_name`, `pkgbase_exists`, `pkgbase_has_write_access`, `pkgbase_has_full_access`
- Mutations: `pkgbase_adopt`, `pkgbase_disown`, `pkgbase_flag`, `pkgbase_unflag`, `pkgbase_vote`, `pkgbase_unvote`, `pkgbase_set_keywords`, `pkgbase_set_comaintainers`
- Request handling: `pkgreq_by_pkgbase`, `pkgreq_close`
- Session gating/audit: `bans_match`, `log_ssh_login`
- Entry points: `serve(...)`, `main()`

## Dependencies
- Internal: `aurweb.config`, `aurweb.db`, `aurweb.exceptions`.
- External tools: configured `git-shell` and update hook executable.
- Python libs: `os`, `re`, `shlex`, `subprocess`, `sys`, `time`.

## Integration role
- Receives `AUR_USER` and `AUR_PRIVILEGED` from `auth.py` forced-command flow.
- For Git push/pull actions, sets `AUR_USER`, `AUR_PKGBASE`, and `GIT_NAMESPACE`, then `execl`s into `git-shell` command.
- For `restore`, `execl`s update hook directly (`git_update_cmd restore`).
- Emits notifications for social/workflow events (adopt/disown/flag/request-close/comaintainer changes).

## Risks
- Multiple DB operations and notification launches are not wrapped in broad transactions across action boundaries; partial side effects are possible.
- Co-maintainer ordering in `pkgbase_set_comaintainers` is based on set iteration, which can make priority assignment non-deterministic.
- Permission logic is distributed across helpers; future schema/role changes can create subtle authorization regressions.
- `remote_addr` may be `None`; maintenance and ban checks rely on this value being meaningful.

## Study notes
- `serve()` normalizes legacy `git upload-pack/receive-pack` command forms into internal actions.
- Pushes to anything except `refs/heads/master` are rejected downstream by update hooks; this layer primarily validates repo name/access and hook availability.
- Help output advertises public command surface expected by users over SSH.
