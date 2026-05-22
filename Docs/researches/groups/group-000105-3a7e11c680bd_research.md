# Group Research Trace: group-000105-3a7e11c680bd

## Scope Summary
This group covers six core identity/locale/login bootstrap files under the ArchISO releng live root at `airootfs/etc`. Together they define hostname, locale, timezone, login guidance text, and root account primitives used in the live installer environment.

## Cross-File Integration Notes
- Identity baseline: `hostname` sets `archiso`.
- Internationalization baseline: `locale.conf` sets `LANG=C.UTF-8`.
- Time baseline: `localtime` symlink targets UTC zoneinfo.
- Operator guidance: `motd` directs users to official install docs and network tools.
- Account model: `passwd` + `shadow` provide minimal root-only account metadata with `zsh` shell and shadow-backed auth fields.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/airootfs/etc/hostname_research.md`
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/airootfs/etc/locale.conf_research.md`
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/airootfs/etc/localtime_research.md`
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/airootfs/etc/motd_research.md`
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/airootfs/etc/passwd_research.md`
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/airootfs/etc/shadow_research.md`
