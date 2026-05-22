# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/pacman.d/hooks/uncomment-mirrors.hook

## Purpose
This pacman hook enables HTTPS mirror lines in `/etc/pacman.d/mirrorlist` after `pacman-mirrorlist` is installed or upgraded. The top comment (`remove from airootfs!`) marks it as build-time customization intended to be removed from the final live environment.

## Important Symbols / Config
- `[Trigger]`
- `Operation = Install`, `Operation = Upgrade`
- `Type = Package`
- `Target = pacman-mirrorlist`
- `[Action]`
- `When = PostTransaction`
- `Depends = pacman-mirrorlist`, `Depends = sed`
- `Exec = /usr/bin/sed -E -i 's/#(Server = https:)/\1/g' /etc/pacman.d/mirrorlist`

## Dependencies
- Runtime tools: `sed`.
- Trigger package: `pacman-mirrorlist`.
- Hook execution context: pacman transaction hook engine.

## Integration Role
- Lives in `archiso` releng `airootfs` hook set.
- Runs during package transactions in the build root, ensuring HTTPS server entries are uncommented before image finalization.
- Participates in a paired lifecycle with cleanup hook(s) that remove `remove from airootfs`-marked hooks before end-user use.

## Risks
- Broad regex replacement may uncomment any line beginning `#Server = https:`; if mirrorlist format changes, behavior may become partial or incorrect.
- If cleanup does not run, this build-specific hook could execute in live/pacstrap contexts unintentionally.
- In-place edit has no validation/backup; malformed mirrorlist would not be detected here.

## Study Notes
- The marker comment is operationally significant: another hook searches for this text to remove build-only hooks.
- `PostTransaction` timing means edits apply after package files are in place, avoiding race conditions with package install content.
