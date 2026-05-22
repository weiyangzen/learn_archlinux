# Research: sources/arch-packaging/aurweb/doc/git-interface.txt

## Purpose
Primary architecture document for aurweb’s Git/SSH interface: namespaced Git storage model, SSH authentication path, command shell behavior, update-hook policy, and admin tuning.

## Important Symbols / Config
- Storage model:
- Single shared repository using Git namespaces (`GIT_NAMESPACE`), plus convenience branches per `pkgbase`.
- Auth path:
- `git-auth` as `AuthorizedKeysCommand` lookup against AUR user keys.
- Forced-command entry points users into `git-serve` only.
- Optional `AUR_OVERWRITE` pass-through for PM/Dev non-fast-forward capability.
- Shell (`git-serve`) exposed actions:
- `adopt/disown`, `flag/unflag`, `restore`, `set-comaintainers`, `set-keywords`, `vote/unvote`, `list-repos`, `help`, and git pack commands.
- Update hook (`git-update`) responsibilities:
- Restrict refs/tags, enforce fast-forward policy exceptions, apply blacklist policy, validate commits, sync package/packagebase data to DB, update namespace refs.
- HTTP git access:
- Requires URI rewrite and `GIT_NAMESPACE` setup before `git-http-backend` forwarding.
- Admin tuning:
- `transfer.hideRefs` pattern order: `^refs/`, `!refs/`, `!HEAD` (Git >= 2.7).
- Disable `receive.autogc`; run manual/periodic `git gc` with suggested `gc.pruneExpire=3.months.ago`.
- Poetry wrapper scripts:
- `examples/aurweb-git-auth.sh`, `aurweb-git-serve.sh`, `aurweb-git-update.sh`.
- Config options to point at wrappers:
- `[auth] git-serve-cmd`
- `[serve] git-update-cmd`

## Dependencies
- OpenSSH daemon features (`AuthorizedKeysCommand`, forced command, environment forwarding).
- Git namespace-capable server runtime and hooks.
- aurweb DB schema/tables (user keys, package metadata, blacklist interactions).
- Optional Poetry environment wrapper placement.

## Integration Role
- Defines the contract between package maintainers’ git clients and aurweb backend policy enforcement.
- Connects SSH auth, command dispatch, repository mutation, and DB synchronization into one control plane.

## Risks
- Misconfigured forced command or wrapper path can open auth failures or over-permissive shell access.
- Incorrect namespace rewrite logic in HTTP mode can leak/serve wrong repo state.
- Non-fast-forward override (`AUR_OVERWRITE`) is powerful and requires strict role control/audit.
- Disabling autogc without scheduled gc can cause repo growth and degraded performance.

## Study Notes
- This is the key operations/security doc for AUR package push flow; treat it as canonical when debugging git push behavior and permission anomalies.
