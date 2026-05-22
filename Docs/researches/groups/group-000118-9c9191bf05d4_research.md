# Group Research Trace: `group-000118-9c9191bf05d4`

## Scope
Worker slot `103` processed 2 manifest entries under ArchISO releng systemd boot enablement links in `multi-user.target.wants`.

## Group Summary
- Both manifest paths are symlinks to sibling unit definitions under `etc/systemd/system`.
- `choose-mirror.service` provides conditional mirror selection driven by kernel command line.
- `pacman-init.service` bootstraps Pacman keyring trust with strict mount/order constraints.
- Together they shape early live-environment package source/trust readiness during multi-user boot.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/system/multi-user.target.wants/choose-mirror.service_research.md`
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/system/multi-user.target.wants/pacman-init.service_research.md`

## Manifest Coverage Check
- `sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/system/multi-user.target.wants/choose-mirror.service` -> documented
- `sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/system/multi-user.target.wants/pacman-init.service` -> documented
