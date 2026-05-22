# Research: sources/arch-packaging/packages/systemd/systemd.install

## Purpose
Pacman install scriptlet implementing post-install, post-upgrade, and post-remove lifecycle actions.

## Important symbols/config
- `post_common()`: runs `systemd-sysusers`, `journalctl --update-catalog`, ensures `/usr/bin/systemd-home-fallback-shell` exists in `etc/shells`.
- `post_install()`: initializes machine-id, enables select units, prepares `var/log/journal/remote` ownership.
- `post_upgrade()`: reexecs system/user managers if booted, marks running `systemd-*.service` units for restart (`Markers=needs-restart`), prints feature-update notice on major-version changes.
- Upgrade migration hook pattern via versioned functions (`_260_1_changes`).
- `post_remove()`: removes fallback shell line from `etc/shells`.

## Dependencies
- Requires `systemctl`, `journalctl`, `systemd-machine-id-setup`, `vercmp`, writable target filesystem, and runtime systemd where applicable.

## Integration role
- Bridges package file deployment with live-system state transitions and compatibility fixes.

## Risks
- Scriptlet errors can leave partial live-state updates despite package extraction success.
- Service marker logic excludes some units by regex; unintended exclusions/inclusions can affect restart coverage.

## Study notes
- Works in tandem with `35-systemd-enqueue-marked.hook` to defer restarts safely.
