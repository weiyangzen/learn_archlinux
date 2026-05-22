# Research: sources/arch-packaging/mkinitcpio/install/filesystems

- Purpose: Adds filesystem kernel modules and mount helper binaries needed to mount root and optional `/usr`.
- Important symbols/config: Branches on `fs_autodetect_failed`; uses `add_checked_modules` vs `add_all_modules` for `/kernel/fs`; in targeted mode only adds `mount.<fstype>` helpers for detected `rootfstype`/`usrfstype`; fallback mode includes most `mount.*` commands except explicit skip list.
- Dependencies: `compgen`, `command -v`, prior `autodetect` globals, available filesystem helper binaries.
- Integration role: Works with `autodetect`, `block`, and `usr` to ensure mount stack completeness.
- Risks: Autodetect failure expands inclusion substantially; helper skip list may omit uncommon required helper in specialized setups.
- Study notes: Clear optimization path with graceful wide fallback.
