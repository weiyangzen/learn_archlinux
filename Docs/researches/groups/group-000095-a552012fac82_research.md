# Group Research Trace: group-000095-a552012fac82

## Scope Summary
This group contains one SSH daemon drop-in config in the ArchISO baseline `airootfs`. The file is a targeted policy override enabling password authentication and root SSH login for the live environment.

## Files Processed (Manifest Order)
1. `sources/arch-packaging/archiso/configs/baseline/airootfs/etc/ssh/sshd_config.d/10-archiso.conf`

## Per-File Research Docs Written
1. `Docs/researches/sources/arch-packaging/archiso/configs/baseline/airootfs/etc/ssh/sshd_config.d/10-archiso.conf_research.md`

## Notable Group-Level Risk Theme
- The group centers on SSH access leniency (`PasswordAuthentication yes` + `PermitRootLogin yes`), which is suitable for some installer/live workflows but unsafe as a carried-forward default in persistent systems.
