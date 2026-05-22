# Research: sources/arch-packaging/archinstall/archinstall/lib/pathnames.py

- Purpose: Central constant paths for pacman/mirror configuration and ArchISO mount context.
- Important symbols/config: `ARCHISO_MOUNTPOINT`, `MIRRORLIST`, `PACMAN_CONF`.
- Dependencies: `Path` and `LPath`.
- Integration role: Shared path contract used by installer mirror/pacman configuration logic to target either live environment or installed target root.
- Risks: Hard-coded canonical paths; if distro layout diverges, dependent code may fail.
- Study notes: Small but important for keeping path usage consistent across modules.
