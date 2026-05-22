# Research: sources/arch-packaging/packages/systemd/0001-Use-Arch-Linux-device-access-groups.patch

## Purpose
Arch-specific downstream patch to align systemd default device-access groups with Arch conventions.

## Important symbols/config
- Renames group semantics: `cdrom -> optical`, `dialout -> uucp`, `tape -> storage`.
- Touches upstream files: `meson.build`, `meson_options.txt`, `rules.d/50-udev-default.rules.in`, `sysusers.d/basic.conf.in`.
- Updates Meson options (`optical-gid`, `storage-gid`, `uucp-gid`) and udev/sysusers templates.

## Dependencies
- Applied in `PKGBUILD::prepare()` via `patch -Np1`.
- Affects generated default groups and device node ownership behavior in packaged systemd.

## Integration role
- Ensures Arch users/groups and udev defaults are internally consistent with distribution policy.

## Risks
- Patch can fail on upstream churn in touched hunks.
- Any mismatch between patched defaults and existing local group setup could alter device permissions unexpectedly.

## Study notes
- This is a policy patch, not a feature patch; review first whenever rebasing to new systemd major versions.
