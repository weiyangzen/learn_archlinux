# Research: sources/arch-packaging/mkinitcpio/install/fsck

- Purpose: Adds generic `fsck` plus filesystem-specific repair helpers so root can be checked before mount.
- Important symbols/config: `add_fsck()` special-cases ext* (`e2fsck` + symlinks + `/etc/e2fsck.conf`) and xfs (`fsck.xfs`, `xfs_repair`); otherwise probes `fsck.<type>`; autodetect-aware selection via `rootfstype`/`usrfstype`; warns if no helpers found.
- Dependencies: fsck toolchain binaries, `compgen`, filesystem detection globals.
- Integration role: Safety hook in early boot integrity path; complements `filesystems` and keyboard hooks.
- Risks: Missing helper silently downgrades to no fsck run; aggressive fsck modes controlled by kernel cmdline may increase boot latency.
- Study notes: Good example of selective helper packaging and compatibility symlink management.
